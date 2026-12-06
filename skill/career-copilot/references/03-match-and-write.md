# 03 — Match and write: the user's real experience, told for this role

Input: the target analysis (`02`) and the profile (`01`). Output: a tailored CV in the user's own format, the application answers, and a short explanation of both.

## 1. Match
Build the table from the ranked list in `02`:

| Requirement (priority) | Best proof: card and fact | Strength 0–3 |
|---|---|---|
| Data quality (must) | E1: cleaned the records of about 120 suppliers | 3 |
| Process improvement (must) | E1: supplier checklist adopted by the team | 2 |
| SQL (plus) | none (online course just started) | 0 → gap |

- Strength: 3 = a fact with a number or clear result; 2 = a clear fact; 1 = weak or indirect; 0 = nothing.
- If a CV `.docx` is available, run the keyword check on the **original** CV (paths relative to this skill's folder):
  ```
  python scripts/keywords.py CV.docx --keywords keywords.txt
  ```
  (`keywords.txt`: one keyword per line, in ranked order; alternatives on one line separated by `|`, e.g. `SEO | Search Engine Optimisation`.)
- **Questions**: these are the same at most 3 questions sent with the target analysis (SKILL.md), not a second round. Ask only for *must* items scored 0–1 where a true answer might exist ("The role asks for supplier negotiation. Did you deal with suppliers directly at Northwind?"). If the user doesn't know, move on.
- Then decide the **positioning**:
  - **Target line** (< 15 words): "[exact job title] candidate: [capability 1] and [capability 2]."
  - **3 strengths** to lead with.
  - **Gaps** and how to handle each honestly: don't hide them, don't apologise, show what transfers or how it's being closed.
  - **Tone**: the profile's default, unless the user asks for another level, for the whole application or one answer.
- Don't wait for a separate confirmation after the questions. Write, and put the positioning at the top of your delivery so the user can redirect.

## 2. The tailored CV: same format, new content
The user's CV design is theirs. **Only the text changes.**

| Allowed without asking | Ask first | Never |
|---|---|---|
| Rewrite the text of a line or bullet. Reorder bullets *within* one experience. Replace a generic summary with the target line. Remove a weak bullet. | Reorder sections or experiences. Add or remove a section. Add new lines when the CV is already full. | Change fonts, sizes, colours, margins, columns, layout or styles. Rebuild the CV from scratch. |

Content rules:
- Put the **target line** in the top third (replace a generic summary, or fill an existing summary line). Recruiters and applicant tracking systems decide in seconds what the CV is for.
- Use the ranked **keywords** in the posting's exact phrasing, **only where a card proves them**. Never add a keyword for a skill the user doesn't have. No keyword stuffing.
- Bullets: action verb + what + result (number, scale, stakeholders, quality, a decision it led to). Never "responsible for".
- Lead each experience with the bullet that proves the highest-ranked requirement.
- Past tense for finished roles, present for current ones. Titles, dates and numbers identical to the form answers.
- **Same page count** as the original. If new content would add a page, shorten elsewhere.
- **Stale facts** in the CV ("(expected)" after the user has graduated, an old "present") are content: update them and say so in the change table.
- Grades: never altered; include only if strong or required.

How (always on a copy of the user's original `.docx`; never overwrite it):
```
python scripts/cv_docx.py dump CV.docx > cv_map.txt
```
Shows every paragraph with an ID (`p0`, `p1`…), where it is (`body`, `t1 r0c1` = table 1, row 0, column 1, `textbox1`, `header`, `footer`), its style and text. Tabs show as `\t`, line breaks as `\n`: keep them where the layout needs them, e.g. right-aligned dates after a `\t`. Lines with several formatted parts show a `runs:` line. That is the exact list `replace_runs` expects.

Write `edits.json` (IDs always refer to the original dump):
```json
[
  {"op": "replace", "id": "p3", "text": "Operations Analyst candidate: supplier data and event logistics."},
  {"op": "replace_runs", "id": "p12", "runs": ["Northwind Logistics", " — Operations Intern", "\tJun 2025 – Sep 2025"]},
  {"op": "insert_after", "id": "p15", "text": "Wrote the supplier checklist the team adopted."},
  {"op": "move_before", "id": "p17", "target": "p15"},
  {"op": "delete", "id": "p18"}
]
```
- `replace` keeps the paragraph's style and the formatting of its first part. For a line that mixes formats (bold company + italic title + grey dates), use `replace_runs` with one string per part. Otherwise the whole line takes the first part's format.
- `insert_after` clones a bullet (same style) and sets new text. `move_before` reorders bullets within an experience. `delete` removes one.
- `[link]` lines (email, LinkedIn): edit only with `replace_runs`, which keeps the links working. Leave `[field]` lines (page numbers) alone.

```
python scripts/cv_docx.py apply CV.docx edits.json Firstname_Lastname_CV_Company.docx
python scripts/cv_docx.py compare CV.docx Firstname_Lastname_CV_Company.docx
python scripts/keywords.py Firstname_Lastname_CV_Company.docx --keywords keywords.txt
```
- `compare` must say **format identical**. If it reports a difference you didn't intend, fix your edits and apply again on the original. It also reports the page count when LibreOffice is available.
- If the user only has a PDF, ask for the Word or Google Docs version (Google Docs: File → Download → .docx). Without it, give a numbered "Line X: replace «…» with «…»" list instead of a new design.

## 3. The application answers
1. **Collect the form exactly**: every question verbatim, with its limit (words or characters, with or without spaces).
2. **Decode each question** in one line: "What this really tests: …". Examples:
   - "Why us?" tests understanding of *their* moment and fit. It is not a CV recap.
   - "An achievement" tests ownership, persistence and scale. The why matters more than the award.
   - "Anything else?" calls for one strong new fact or a concrete proposal. Leave it empty rather than repeat the CV.
3. **Pick one card per question**, choosing the card that proves the skill the question tests. Don't build two answers on the same experience unless the user has fewer strong cards than questions; then use a different angle.
   **No card really fits, or the facts are thin?** Don't stretch a story to fit the question. Write the best true draft you can, mark it **⚠ Weak answer**, say in one line what's missing, and ask the user 1–2 precise questions that would make it strong. For example: "This question asks for a time you decided *not* to do something. Can you think of one? What did you drop, and why?" When they answer, rewrite it.
4. **Write**: their world first (a verified detail from `02`, when the question allows), then the relevant proof, then the spark, one unexpected true element. Use the agreed tone level. For limits of 500 characters or fewer, write 3–4 sentences, every word working.
5. **Count** every answer from a file (a file avoids shell quoting problems):
   ```
   python scripts/count.py --file q1.txt --limit 1500 --unit chars     # --unit words | chars | chars_no_spaces
   ```
   Stay under every limit with a small margin. If the script notes that line breaks or emoji may count double, stay under with the higher count.
6. **Fact-check** every line against the profile. Anything you can't verify gets `[TO VERIFY]`, or comes out.
- Cover or motivation letter: max one page, 3–4 paragraphs: a specific hook about *them*; the 2 strongest proofs with numbers; what the user wants to learn or contribute there; a short close. Never start with "I am writing to apply for…".

## 4. Deliver (one message, scannable; details go in the files, not repeated in chat)
1. **Positioning**: target line, 3 strengths, how gaps are handled, tone level.
2. **Keyword coverage**: before → after (e.g. 7/15 → 13/15), plus the keywords still missing and why ("SQL: course just started, not claimed").
3. **The CV file**, with a short table: change → why ("Moved the supplier-data bullet first: data quality is the #1 must-have").
4. **Each answer**: the question, the text ready to paste, the exact count, and one line on the angle. Weak answers are marked ⚠, with the questions that would fix them.
5. **Open points**: `[TO VERIFY]` items and knockouts to check.

Then save the new facts to the profile, save the final answers in the application file, and offer once to enrich the profile.
