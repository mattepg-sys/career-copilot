#!/usr/bin/env python3
"""Tailor a CV .docx while keeping its original formatting.

Commands
  dump  CV.docx [--json]                     list every paragraph with an ID (body, tables,
                                             text boxes, then headers and footers)
  apply CV.docx edits.json OUT.docx          apply edits, write a new file (original untouched)
  compare ORIGINAL.docx NEW.docx [--pages]  check that NEW keeps ORIGINAL's format (only text changed);
                                             --pages also compares page counts (needs LibreOffice)
  pdf   FILE.docx                            convert to PDF with LibreOffice, if installed

edits.json is a list of operations. IDs always refer to the dump of the ORIGINAL file:
  {"op": "replace",      "id": "p12", "text": "new text"}            keep style + first-run formatting
  {"op": "replace_runs", "id": "p12", "runs": ["Bold part", " rest"]} one string per run (same count)
  {"op": "insert_after", "id": "p12", "text": "new bullet", "as": "n1"} clone paragraph p12 below it
  {"op": "move_before",  "id": "p20", "target": "p14"}               move p20 just above p14
  {"op": "delete",       "id": "p18"}
In "text" and "runs", write \\t for a tab and \\n for a line break, exactly as the dump shows them.
"replace_runs" also edits the visible text of a hyperlink while keeping the link itself.
Optional "force": true on replace overwrites a paragraph that contains a hyperlink or a field
such as a page number (the link/field is removed). "as" gives an inserted paragraph an ID that
later operations can use.

Requires: pip install python-docx
"""
import copy
import json
import os
import re
import shutil
import subprocess
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")   # Windows consoles
    except (AttributeError, ValueError):
        pass

try:
    import docx
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    from docx.text.run import Run
except ImportError:
    sys.exit("python-docx is missing. Install it with:  pip install python-docx")

from docx.oxml.ns import nsmap as _nsmap
_nsmap.setdefault("mc", "http://schemas.openxmlformats.org/markup-compatibility/2006")
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
W_P, W_TBL, W_TR, W_TC, W_SDT = qn("w:p"), qn("w:tbl"), qn("w:tr"), qn("w:tc"), qn("w:sdt")
W_TXBX, W_R, W_RPR = qn("w:txbxContent"), qn("w:r"), qn("w:rPr")
TEXT_TAGS = {qn("w:t"), qn("w:tab"), qn("w:br"), qn("w:cr"), qn("w:noBreakHyphen"), qn("w:softHyphen")}
OBJ_XPATH = "./w:drawing | ./w:pict | ./w:object | ./mc:AlternateContent"


# ---------------------------------------------------------------- reading
def _textboxes(p_el):
    """Text-box contents anchored in this paragraph (skipping the duplicate legacy fallback)."""
    out = []
    for tx in p_el.iter(W_TXBX):
        anc, skip = tx.getparent(), False
        while anc is not None and anc is not p_el:
            if anc.tag in (MC + "Fallback", W_TXBX):
                skip = True
                break
            anc = anc.getparent()
        if not skip:
            out.append(tx)
    return out


def _sdt_children(el, tag):
    content = el.find(qn("w:sdtContent"))
    return [] if content is None else list(content.iterchildren(tag))


def _rows(tbl):
    for el in tbl.iterchildren():
        if el.tag == W_TR:
            yield el
        elif el.tag == W_SDT:
            yield from _sdt_children(el, W_TR)


def _cells(tr):
    for el in tr.iterchildren():
        if el.tag == W_TC:
            yield el
        elif el.tag == W_SDT:
            yield from _sdt_children(el, W_TC)


def _walk(container, parent, loc, counter):
    for child in container.iterchildren():
        if child.tag == W_P:
            yield Paragraph(child, parent), loc
            for tx in _textboxes(child):
                counter["x"] += 1
                yield from _walk(tx, parent, f"textbox{counter['x']}", counter)
        elif child.tag == W_TBL:
            counter["t"] += 1
            t = counter["t"]
            for r_i, tr in enumerate(_rows(child)):
                for c_i, tc in enumerate(_cells(tr)):
                    yield from _walk(tc, parent, f"t{t} r{r_i}c{c_i}", counter)
        elif child.tag == W_SDT:
            content = child.find(qn("w:sdtContent"))
            if content is not None:
                yield from _walk(content, parent, loc, counter)


def _header_footer_parts(doc):
    seen = set()
    for sec in doc.sections:
        for kind, hf in (("header", sec.header), ("header-first", sec.first_page_header),
                         ("header-even", sec.even_page_header), ("footer", sec.footer),
                         ("footer-first", sec.first_page_footer), ("footer-even", sec.even_page_footer)):
            if hf.is_linked_to_previous:
                continue
            name = str(hf.part.partname)
            if name not in seen:
                seen.add(name)
                yield kind, hf


def iter_paragraphs(doc):
    """Yield (paragraph, location): body in reading order, then headers and footers.
    Body IDs come first so they do not shift when a header or footer exists."""
    counter = {"t": 0, "x": 0}
    yield from _walk(doc.element.body, doc._body, "body", counter)
    for kind, hf in _header_footer_parts(doc):
        yield from _walk(hf._element, hf, kind, counter)


def index(doc):
    return {f"p{i}": (p, loc) for i, (p, loc) in enumerate(iter_paragraphs(doc))}


def all_runs(p):
    """Runs in reading order, including runs inside hyperlinks and smart tags."""
    return [Run(r, p) for r in p._p.xpath("./w:r | ./w:hyperlink/w:r | ./w:smartTag/w:r")]


def has_link(p):
    return p._p.find(".//" + qn("w:hyperlink")) is not None


def has_field(p):
    return bool(p._p.xpath("./w:fldSimple | ./w:r/w:fldChar | ./w:r/w:instrText"))


def has_tracked(p):
    return bool(p._p.xpath(".//w:ins | .//w:del"))


def para_text(p):
    return "".join(r.text for r in all_runs(p))


def show(s):
    return s.replace("\t", "\\t").replace("\n", "\\n")


def cmd_dump(path, as_json=False):
    doc = docx.Document(path)
    rows = []
    for pid, (p, loc) in index(doc).items():
        runs = all_runs(p)
        rows.append({
            "id": pid,
            "location": loc,
            "style": p.style.name if p.style is not None else "",
            "runs": [r.text for r in runs],
            "link": has_link(p),
            "field": has_field(p),
            "tracked": has_tracked(p),
            "text": para_text(p),
        })
    if as_json:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        return
    for r in rows:
        if not r["text"].strip():
            continue
        flags = (" [link]" if r["link"] else "") + (" [field]" if r["field"] else "")
        print(f'{r["id"]:>5} | {r["location"]:<12} | {r["style"][:18]:<18} | '
              f'runs={len(r["runs"])}{flags} | {show(r["text"])}')
        if len(r["runs"]) > 1:
            print(f'{"":>5}   runs: {json.dumps(r["runs"], ensure_ascii=False)}')
    if any(r["tracked"] for r in rows):
        print("\nWarning: this CV contains tracked changes. Accept or reject them in Word, then dump again.")


# ---------------------------------------------------------------- editing
def _has_object(r_el):
    return bool(r_el.xpath(OBJ_XPATH))


def _clear_text(r_el):
    for c in list(r_el):
        if c.tag in TEXT_TAGS:
            r_el.remove(c)


def _strip_links_and_fields(p):
    for h in p._p.findall(qn("w:hyperlink")):
        for r in h.findall(W_R):               # keep the link's text as ordinary runs
            h.addprevious(r)
        h.getparent().remove(h)
    for f in p._p.findall(qn("w:fldSimple")):
        f.getparent().remove(f)
    for r in p._p.xpath("./w:r[w:fldChar or w:instrText]"):
        r.getparent().remove(r)


def set_text(p, text, force=False):
    """Replace the paragraph's text. Keeps the paragraph style, the formatting of the first
    text run, and any pictures or text boxes anchored in the paragraph."""
    if not force:
        if has_link(p):
            raise ValueError("paragraph contains a hyperlink: use replace_runs to keep the link, "
                             "or add \"force\": true to replace it and drop the link")
        if has_field(p):
            raise ValueError("paragraph contains a field (e.g. page number or date): "
                             "add \"force\": true to overwrite it")
    else:
        _strip_links_and_fields(p)
    runs = all_runs(p)
    plain = [r for r in runs if not _has_object(r._r)]
    for r in runs:                             # text sitting next to a picture: drop the text only
        if _has_object(r._r):
            _clear_text(r._r)
    if plain:
        plain[0].text = text
        for r in plain[1:]:
            r._r.getparent().remove(r._r)
        return
    styled = next((r for r in runs if r._r.find(W_RPR) is not None), None)
    new = p.add_run(text)
    if styled is not None:
        new._r.insert(0, copy.deepcopy(styled._r.find(W_RPR)))


def _clean_clone(el):
    """A cloned paragraph must not duplicate section breaks, bookmarks, comments or objects."""
    ppr = el.find(qn("w:pPr"))
    if ppr is not None:
        for s in ppr.findall(qn("w:sectPr")):
            ppr.remove(s)
    for tag in ("w:bookmarkStart", "w:bookmarkEnd", "w:commentRangeStart", "w:commentRangeEnd"):
        for b in list(el.iter(qn(tag))):
            b.getparent().remove(b)
    for r in el.xpath("./w:r[w:drawing or w:pict or w:object or mc:AlternateContent or w:commentReference]"):
        r.getparent().remove(r)


def _sync_fallbacks(root):
    """Word stores text boxes twice (modern + legacy fallback). Copy the edited version over."""
    for alt in root.iter(MC + "AlternateContent"):
        choice, fb = alt.find(MC + "Choice"), alt.find(MC + "Fallback")
        if choice is None or fb is None:
            continue
        src, dst = next(choice.iter(W_TXBX), None), next(fb.iter(W_TXBX), None)
        if src is None or dst is None:
            continue
        for c in list(dst):
            dst.remove(c)
        for c in src:
            dst.append(copy.deepcopy(c))


def _ends_section(p):
    return p._p.find(qn("w:pPr") + "/" + qn("w:sectPr")) is not None


def cmd_apply(src, edits_path, out):
    if os.path.abspath(src) == os.path.abspath(out):
        sys.exit("Refusing to overwrite the original CV: choose a different output name.")
    doc = docx.Document(src)
    refs = {k: v[0] for k, v in index(doc).items()}
    with open(edits_path, encoding="utf-8") as f:
        edits = json.load(f)
    if not isinstance(edits, list):
        sys.exit("edits.json must contain a list of operations: [ {...}, {...} ]")
    errors, warnings = [], []
    for n, e in enumerate(edits, 1):
        try:
            op = e["op"]
            p = refs[e["id"]]
            if op == "replace":
                mixed = {_sig(r._r.find(W_RPR)) for r in all_runs(p)
                         if r.text.strip() and not _has_object(r._r)}
                set_text(p, e["text"], e.get("force", False))
                if len(mixed) > 1:
                    warnings.append(f"edit {n} ({e['id']}): this line mixed formats (e.g. bold + normal); "
                                    f"'replace' gave it all the first part's format. Use replace_runs to keep the mix.")
            elif op == "replace_runs":
                runs = all_runs(p)
                if len(e["runs"]) != len(runs):
                    raise ValueError(f"paragraph has {len(runs)} runs, got {len(e['runs'])} strings "
                                     f"(see its 'runs:' line in the dump)")
                for r, t in zip(runs, e["runs"]):
                    if _has_object(r._r):
                        if t:
                            raise ValueError("a run holding a picture or text box cannot take text; "
                                             "give \"\" for it")
                        continue
                    r.text = t
            elif op == "insert_after":
                new_el = copy.deepcopy(p._p)
                _clean_clone(new_el)
                p._p.addnext(new_el)
                new_p = Paragraph(new_el, p._parent)
                set_text(new_p, e["text"], force=True)
                if e.get("as"):
                    refs[e["as"]] = new_p
            elif op == "move_before":
                target = refs[e["target"]]
                if _ends_section(p):
                    raise ValueError("this paragraph ends a page section (columns/margins); it cannot be moved")
                target._p.addprevious(p._p)
            elif op == "delete":
                parent = p._p.getparent()
                if _ends_section(p):
                    set_text(p, "", force=True)   # keep the section break (columns, margins)
                elif parent.tag in (W_TC, W_TXBX) and len(parent.findall(W_P)) == 1:
                    set_text(p, "", force=True)   # a cell or text box must keep one paragraph
                else:
                    parent.remove(p._p)
            else:
                raise ValueError(f"unknown op '{op}'")
        except KeyError as k:
            errors.append(f"edit {n}: unknown id or missing field {k}")
        except (ValueError, TypeError, AttributeError) as v:
            errors.append(f"edit {n} ({e.get('id') if isinstance(e, dict) else e}): {v}")
    _sync_fallbacks(doc.element.body)
    for _, hf in _header_footer_parts(doc):
        _sync_fallbacks(hf._element)
    doc.save(out)
    print(f"Saved {out} ({len(edits) - len(errors)}/{len(edits)} edits applied)")
    for err in errors:
        print("  ! " + err)
    for w in warnings:
        print("  ~ " + w)
    sys.exit(1 if errors else 0)


# ---------------------------------------------------------------- pdf
def _find_soffice():
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if exe:
        return exe
    for c in (r"C:\Program Files\LibreOffice\program\soffice.exe",
              r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
              "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if os.path.exists(c):
            return c
    return None


def _count_pages(pdf):
    if shutil.which("pdfinfo"):
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
        m = re.search(r"^Pages:\s+(\d+)", info, re.M)
        if m:
            return int(m.group(1))
    try:
        with open(pdf, "rb") as f:
            return len(re.findall(rb"/Type\s*/Page[^s]", f.read())) or None
    except OSError:
        return None


def _soffice_convert(exe, path, outdir):
    """Convert to PDF with a private LibreOffice profile (back-to-back runs otherwise collide). Retries once."""
    import tempfile
    for _ in range(2):
        with tempfile.TemporaryDirectory() as prof:
            uri = "file:///" + prof.replace(os.sep, "/").lstrip("/")
            r = subprocess.run([exe, f"-env:UserInstallation={uri}", "--headless", "--convert-to", "pdf",
                                "--outdir", outdir, path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode == 0 and os.path.exists(os.path.join(outdir, os.path.splitext(os.path.basename(path))[0] + ".pdf")):
            return True
    return False


def cmd_pdf(path):
    exe = _find_soffice()
    if not exe:
        sys.exit("LibreOffice not found. Open the .docx in Word or Google Docs and export it as PDF.")
    outdir = os.path.dirname(os.path.abspath(path))
    if not _soffice_convert(exe, path, outdir):
        sys.exit("LibreOffice could not convert the file. Open the .docx in Word or Google Docs and export it as PDF.")
    pdf = os.path.splitext(os.path.abspath(path))[0] + ".pdf"
    print(f"Saved {pdf}")
    pages = _count_pages(pdf)
    if pages:
        print(f"Pages: {pages}" + ("" if pages == 1 else "  (a CV should usually fit on 1 page)"))


# ---------------------------------------------------------------- compare
_RSID = re.compile(r'\s(w:rsid\w*|w14:paraId|w14:textId)="[^"]*"')


def _sig(el):
    """Formatting signature of a pPr/rPr element, without revision ids."""
    if el is None:
        return ""
    from lxml import etree
    return _RSID.sub("", etree.tostring(el, encoding="unicode"))


def _parts(doc):
    yield "body", doc.element.body
    for kind, hf in _header_footer_parts(doc):
        yield kind, hf._element


def _profile(path):
    import zipfile
    doc = docx.Document(path)
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    raw = lambda n: _RSID.sub("", z.read(n).decode("utf8", "replace")) if n in names else None
    prof = {
        "styles": raw("word/styles.xml"),
        "numbering": raw("word/numbering.xml"),
        "theme": raw("word/theme/theme1.xml"),
        "sections": [_sig(s._sectPr) for s in doc.sections],
        "ppr": set(), "rpr": set(), "tblpr": [], "counts": {},
        "headers": sorted(k for k, _ in _header_footer_parts(doc)),
    }
    counts = {"tables": 0, "text boxes": 0, "pictures": 0, "hyperlinks": 0, "fields": 0}
    for _, root in _parts(doc):
        for p in root.iter(W_P):
            ppr = p.find(qn("w:pPr"))
            if ppr is not None:
                ppr = copy.deepcopy(ppr)
                for x in ppr.findall(qn("w:rPr")):   # paragraph-mark formatting: ignore
                    ppr.remove(x)
            prof["ppr"].add(_sig(ppr))
        for r in root.iter(W_R):
            if any(c.tag in TEXT_TAGS for c in r):
                prof["rpr"].add(_sig(r.find(W_RPR)))
        for t in root.iter(W_TBL):
            counts["tables"] += 1
            prof["tblpr"].append(_sig(t.find(qn("w:tblPr"))) + _sig(t.find(qn("w:tblGrid"))))
        counts["text boxes"] += len([t for t in root.iter(W_TXBX) if not any(
            a.tag == MC + "Fallback" for a in t.iterancestors())])
        counts["pictures"] += len(root.findall(".//" + qn("w:drawing"))) - len(
            [d for d in root.iter(qn("w:drawing")) if next(d.iter(W_TXBX), None) is not None])
        counts["hyperlinks"] += len(root.findall(".//" + qn("w:hyperlink")))
        counts["fields"] += len(root.findall(".//" + qn("w:fldSimple"))) + len(root.findall(".//" + qn("w:fldChar"))) // 3
    prof["counts"] = counts
    return prof


def cmd_compare(orig, new, pages=False):
    a, b = _profile(orig), _profile(new)
    problems = []
    for key, label in (("styles", "style definitions"), ("numbering", "bullet/numbering definitions"),
                       ("theme", "theme (fonts and colours)")):
        if a[key] != b[key]:
            problems.append(f"{label} changed")
    if a["sections"] != b["sections"]:
        problems.append("page setup changed (size, margins, columns or section breaks)")
    if a["headers"] != b["headers"]:
        problems.append(f"headers/footers changed: {a['headers']} -> {b['headers']}")
    if a["tblpr"] != b["tblpr"]:
        problems.append("table layout changed (number of tables, widths or borders)")
    new_ppr = b["ppr"] - a["ppr"]
    new_rpr = b["rpr"] - a["rpr"]
    if new_ppr:
        problems.append(f"{len(new_ppr)} paragraph format(s) not in the original (alignment, spacing, indent, bullet)")
    if new_rpr:
        problems.append(f"{len(new_rpr)} text format(s) not in the original (font, size, colour, bold/italic)")
    for k in a["counts"]:
        if a["counts"][k] != b["counts"][k]:
            problems.append(f"{k}: {a['counts'][k]} -> {b['counts'][k]}")
    if problems:
        print("FORMAT CHANGED:")
        for p in problems:
            print("  - " + p)
    else:
        print("Format identical: only text changed (styles, fonts, layout, tables, links and pictures as in the original).")
    if pages:
        pa, pb = _pdf_pages(orig), _pdf_pages(new)
        if pa and pb:
            print(f"Pages: original {pa}, new {pb}" + ("" if pa == pb else "  -> PAGE COUNT CHANGED"))
            if pa != pb:
                problems.append("page count")
        else:
            print("Pages: not checked (LibreOffice not available or conversion failed): check the page count in Word")
    sys.exit(1 if problems else 0)


def _pdf_pages(path):
    import tempfile
    exe = _find_soffice()
    if not exe:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        if not _soffice_convert(exe, path, tmp):
            return None
        pdf = os.path.join(tmp, os.path.splitext(os.path.basename(path))[0] + ".pdf")
        return _count_pages(pdf)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("dump", "apply", "pdf", "compare"):
        print(__doc__)
        sys.exit(1)
    if a[0] == "dump" and len(a) >= 2:
        cmd_dump(a[1], "--json" in a)
    elif a[0] == "apply" and len(a) == 4:
        cmd_apply(a[1], a[2], a[3])
    elif a[0] == "compare" and len(a) >= 3:
        cmd_compare(a[1], a[2], "--pages" in a)
    elif a[0] == "pdf" and len(a) == 2:
        cmd_pdf(a[1])
    else:
        print(__doc__)
        sys.exit(1)
