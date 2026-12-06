#!/usr/bin/env python3
"""Keyword coverage: which of the role's keywords appear in a CV or a text, and which are missing.

Usage:
  python keywords.py CV.docx --keywords keywords.txt
  python keywords.py answer.txt --keywords keywords.txt
  python keywords.py CV.docx --kw "stakeholder management; SQL | Structured Query Language; Excel"

keywords.txt: one keyword per line, most important first. Alternatives on the same line,
separated by "|" (e.g. "SEO | Search Engine Optimisation"). Lines starting with # are ignored.
Matching ignores case, hyphens, dashes and extra spaces, and accepts simple endings
(-s, -es, -ed, -ing: "dashboard" also matches "dashboards", "lead" matches "leading"). It finds words, not meaning: a missing keyword may
still be covered by a synonym, and a found one may be used in the wrong sense.
"""
import argparse
import os
import re
import sys

for _s in (sys.stdout,):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


def read_text(path):
    if path.lower().endswith(".docx"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        try:
            import docx  # noqa: F401
        except ImportError:
            sys.exit("python-docx is missing. Install it with:  pip install python-docx")
        import cv_docx
        d = cv_docx.docx.Document(path)
        return "\n".join(cv_docx.para_text(p) for p, _ in cv_docx.iter_paragraphs(d))
    with open(path, encoding="utf-8-sig") as f:
        return f.read()


def norm(s):
    s = s.lower()
    s = re.sub(r"[‐-―\-_/]", " ", s)      # hyphens, dashes, slashes
    s = re.sub(r"[^\w+#.&\s]", " ", s)               # keep C++, C#, .NET, R&D
    return re.sub(r"\s+", " ", s).strip()


def pattern(term):
    words = norm(term).split()
    if not words:
        return None
    body = r"\s+".join(re.escape(w) for w in words)
    return re.compile(r"(?<![\w])" + body + r"(?:s|es|d|ed|ing)?(?![\w])")


def parse_keywords(a):
    lines = []
    if a.keywords:
        with open(a.keywords, encoding="utf-8-sig") as f:
            lines = f.read().splitlines()
    if a.kw:
        lines += a.kw.split(";")
    out = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        alts = [x.strip() for x in line.split("|") if x.strip()]
        out.append(alts)
    return out


def main():
    ap = argparse.ArgumentParser(description="Keyword coverage of a CV or text.")
    ap.add_argument("file", help=".docx, .txt or .md")
    ap.add_argument("--keywords", help="file with one keyword per line (alternatives separated by |)")
    ap.add_argument("--kw", help='keywords inline, separated by ";" (alternatives by "|")')
    a = ap.parse_args()
    kws = parse_keywords(a)
    if not kws:
        sys.exit("Give keywords with --keywords FILE or --kw \"a; b | c\".")
    text = norm(read_text(a.file))
    found, missing = [], []
    for rank, alts in enumerate(kws, 1):
        hits = [(alt, len(pattern(alt).findall(text))) for alt in alts if pattern(alt)]
        hits = [h for h in hits if h[1]]
        label = " | ".join(alts)
        if hits:
            found.append((rank, label, max(n for _, n in hits)))
        else:
            missing.append((rank, label))
    total = len(kws)
    print(f"Coverage: {len(found)}/{total} keywords")
    if found:
        print("Found:")
        for rank, label, n in found:
            print(f"  {rank:>2}. {label}  (x{n})")
    if missing:
        print("Missing:")
        for rank, label in missing:
            print(f"  {rank:>2}. {label}")
    print("Add a missing keyword only where the user's real experience proves it.")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.stderr.close()
