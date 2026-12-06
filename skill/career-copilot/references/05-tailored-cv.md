# 05 — Tailored CV (keeping the user's own format)

Goal: a one-page CV tailored to one opportunity, delivered as `.docx` (and PDF if possible), that looks exactly like the user's original CV and reads well both for an ATS and for a human in 4 seconds.

## 1. The top third is the positioning statement
Recruiters and ATS previews decide in ~4 seconds whether the CV matches the role. Right under the header put the **target line** (< 15 words) from `04-positioning.md`.
- ✗ "Motivated graduate seeking opportunities."
- ✓ "Investment Banking Analyst candidate: valuation and deal support."
If the CV has a generic summary, replace it with the target line. If it has a good, specific summary, keep it (max 2 lines) under the target line.

## 2. Content rules
- Mirror the posting's words (hard and soft skills, the exact job title) **only where true**. No keyword stuffing.
- Bullets: action verb + what + result. Never "responsible for".
- Reorder experiences and bullets by relevance to this role, not only by date. Cut what doesn't serve this application: four strong bullets beat eight average ones.
- Rewrite weak bullets with **IMPACT** (Issue, Mission, Process, Action, Consequence, Transferability) or **CAR+E** (Context, Action, Result + Evidence: "how do I know?").
- No number? Use scale, stakeholders, quality, efficiency, decision or complexity.
- Total consistency with the form answers: same titles, dates, numbers.
- Finished roles in the past tense, current roles in the present tense. Nothing that isn't in `profile.md`.
- Grades: include only if strong or explicitly requested; never alter them. If a form requires a grade, the true one goes in.

## 3. Keeping the format (use the script)
Always prefer editing the user's original `.docx`. Do not rebuild the CV from scratch unless they only have a PDF/image (then ask whether they have the Word or Google Docs version first; Google Docs → File → Download → .docx).

Paths below are relative to this skill's folder; first copy the user's CV to your working folder.
```
python scripts/cv_docx.py dump CV.docx > cv_map.txt
```
Prints every paragraph with an ID (`p0`, `p1`…), where it is (`body`, `t1 r0c1` = table 1, row 0, column 1, `textbox1`, `header`, `footer`), its style, its text and its number of formatted runs. Body paragraphs come first, then headers and footers. Tabs appear as `\t` and line breaks as `\n`: keep them in your new text where the layout needs them (e.g. right-aligned dates after a `\t`). Lines with more than one run also show a `runs:` line — that is the exact list `replace_runs` expects.

Then write an `edits.json`:
```json
[
  {"op": "replace", "id": "p3", "text": "Partnerships Associate candidate: stakeholder relationships and ecosystem building."},
  {"op": "replace_runs", "id": "p12", "runs": ["Acme Corp", " — Business Developer"]},
  {"op": "insert_after", "id": "p15", "text": "Selected and onboarded two interns as the team grew to nine."},
  {"op": "move_before", "id": "p20", "target": "p14"},
  {"op": "delete", "id": "p18"}
]
```
```
python scripts/cv_docx.py apply CV.docx edits.json CV_Company.docx
python scripts/cv_docx.py pdf CV_Company.docx     # optional, needs LibreOffice
```
- `replace` keeps the paragraph's style and the formatting of its first run (bold/italic/size/colour). Use `replace_runs` when a line mixes formats (e.g. bold company name + normal text + grey dates): give one string per run, same count as the `runs:` line. An empty string empties a run.
- `insert_after` clones the paragraph (same bullet style) and sets new text — the way to add a bullet. To add the target line where there is no summary, clone the paragraph whose look is closest (usually a short body line), not the name line.
- `move_before` reorders paragraphs; `delete` removes one.
- `[link]` lines (email, LinkedIn) contain hyperlinks: edit them with `replace_runs`, which keeps the links working. `[field]` lines (page numbers, dates) are usually best left alone.
- Text boxes, tables, two-column layouts, headers and footers are all editable by ID.
- Every edit refers to the IDs of the **original** dump. Fix any `!` error the script prints, then run `apply` again on the original file.
- After applying, dump the new file and check: nothing cut, no leftover old text, dates and titles identical to the form answers. Then run `pdf` and check the page count.
- If the original file already has a layout problem (text cut off, a stray line, dates overflowing), point it out and fix it only if the user agrees.
- ATS note: if the CV keeps important content (experience, skills) inside text boxes or a two-column table, some applicant tracking systems read it badly. Tell the user once, in one line; keep their format unless they ask for an ATS-safe version.

If you cannot run code: give the user a numbered list "Line X: replace «…» with «…»", keeping their structure.

## 4. Explain every change
Give the user a short table: change → why (e.g. "Moved the hiring bullet to the top: 'selection' is the first requirement in the posting"). This is what makes them trust and learn the method.

## 5. File naming
`Firstname_Lastname_CV_Organisation.docx/.pdf`. Never overwrite the original CV.
