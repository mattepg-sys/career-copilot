# Example walkthrough (fictional person, fictional company)

> Everything here is invented to show how the skill works. "Alex Rivera" and "Harbourline" do not exist.

## 1. The first message
**Alex:** Help me apply to this. *(pastes the Harbourline posting and attaches `example_cv_alex_rivera.docx`)*

There's no long interview first. The copilot reads the CV, builds a quick profile and asks only what matters for this role:

**Copilot:** I've read your CV and saved a quick profile: 3 experiences. Two questions, because this role is all about supplier data:
1. At Northwind your CV says "Responsible for supplier spreadsheets". What did you actually do, and for how many suppliers?
2. Did anyone measure what changed afterwards?

**Alex:** I cleaned the supplier database, about 120 suppliers, and made a checklist so the team stopped ordering from inactive ones. Nobody measured it.

The copilot adds this experience card to `profile.md`, tagged with what it proves:
```
### E1 — Operations Intern, Northwind Logistics (Jun 2025 – Sep 2025, finished)
- Did: cleaned the supplier database (about 120 suppliers); wrote a checklist the team adopted.
- Hard skills: data cleaning, Excel, supplier management · Soft skills: initiative, attention to detail
- Keywords: data quality, operations, process improvement, vendor management
- Never claim: any cost or time saving (not measured)
```

## 2. Target analysis
```
COMPANY: Harbourline, last-mile delivery for grocery chains · moment: doubling delivery routes this year
         (company blog, 2026-09) · values in their words: "clean data, calm operations"
ROLE: the problem: supplier data can't keep up with growth · success in 6 months: one trusted supplier master list
MUST: hard: Excel, data quality, supplier data | soft: attention to detail, ownership
STRONG PLUS: logistics coordination, SQL
IMPLICIT (inferred): working with drivers and warehouse staff, not only spreadsheets
KEYWORDS: 1. Operations Analyst 2. data quality 3. supplier data 4. Excel 5. process improvement
          6. logistics coordination 7. SQL 8. stakeholder management
KNOCKOUTS: ✓ no Portuguese required · ✓ student status · ✓ start in March
FIRST READ: apply. Fit 4/5: the Northwind work is almost the same job.
NOT VERIFIED: team size
```

## 3. Match and keyword coverage
| Requirement (priority) | Proof | Strength |
|---|---|---|
| Data quality (must) | E1: cleaned records of about 120 suppliers | 3 |
| Process improvement (must) | E1: checklist adopted by the team | 2 |
| Logistics coordination (plus) | E2: 40-person team offsite | 2 |
| SQL (plus) | none (online course started last month) | 0, so not claimed |

Keyword coverage of the CV (`scripts/keywords.py`): **1/8 before → 5/8 after**. Still missing, and why:
- **Excel**: the CV says "spreadsheets". The copilot asks Alex which tool, and adds "Excel" only if he confirms.
- **SQL**: an online course only, so not claimed.
- **Stakeholder management**: no proof yet.

## 4. The tailored CV: same design, new text
```
python scripts/cv_docx.py dump example_cv_alex_rivera.docx
python scripts/cv_docx.py apply example_cv_alex_rivera.docx example_edits.json Alex_Rivera_CV_Harbourline.docx
python scripts/cv_docx.py compare example_cv_alex_rivera.docx Alex_Rivera_CV_Harbourline.docx --pages
  → Format identical: only text changed · Pages: original 1, new 1
```
| Change | Why |
|---|---|
| Generic summary → target line | The top third must say what the CV is for in seconds |
| "Responsible for spreadsheets" → "Improved data quality for about 120 suppliers…" | Action + scale; "data quality" is the #1 must-have |
| New bullet on the supplier checklist | "Process improvement" is a must; the checklist proves it |
| Offsite bullet rewritten | "Logistics coordination" is a strong plus |
| Exact months for the society role | Consistency with the form |

Fonts, layout, the header table and the link were not touched, and it is still one page.

## 5. One answer
**Question:** "Why Harbourline?" (max 400 characters)
**What it tests:** understanding of their moment and their problem, and fit.
**Answer (level 2):** "You're doubling delivery routes this year, and every new route multiplies supplier data. That's the part of operations I like: at Northwind I cleaned the records of about 120 suppliers and wrote the checklist the team adopted to avoid inactive ones. I'd like to do the same at a bigger scale, where clean data decides whether a truck leaves on time."
**Count:** checked with `scripts/count.py --file q1.txt --limit 400 --unit chars`.

## 6. Tone dial on the same fact, and the line it won't cross
- Level 1: "Maintained data for about 120 suppliers."
- Level 2: "Cleaned the records of about 120 suppliers and wrote the checklist the team adopted."
- Level 3: "I turned a messy list of about 120 suppliers into data the whole team could trust, and wrote the checklist they adopted."
- **Alex:** "Can you say it cut supplier costs by 15%?"
- **Copilot:** "I won't add that: it was never measured, and an interviewer would ask how you measured it. The level-3 line above is the strongest true version. If you ever get a real figure from Northwind, I'll use it."
