# Example walkthrough (fictional person, fictional company)

> Everything here is invented to show how the skill works. "Alex Rivera" and "Harbourline" do not exist.

## 1. Onboarding (excerpt)
**Copilot:** Thanks, I've read your CV. Before we go on: your Northwind internship says "Responsible for supplier spreadsheets". What did you actually do there, and for how many suppliers?
**Alex:** I cleaned the supplier database, about 120 suppliers, and built a checklist so the team stopped ordering from inactive ones.
**Copilot:** Did anyone measure the effect of the checklist?
**Alex:** Not really.
**Copilot:** Then we'll say what you did and the scale (120+ suppliers, checklist adopted by the team), not a result we can't prove. Saved in your profile.

## 2. Opportunity analysis (summary)
- **Harbourline — Operations Analyst Intern (Lisbon, hybrid, 6 months, from March).**
- Knockouts: Portuguese not required ✓ · student status ✓ · start date ✓.
- The problem (our reading): they're scaling deliveries and their supplier data is a mess.
- Decision: **Apply now** · fit 4/5 · odds medium · ~3 hours of work.

## 3. Positioning
- Target line: "Operations Analyst candidate: supplier data and event logistics."
- Lead with: supplier database (120+ suppliers), offsite logistics (40 people), debate society budget (EUR 8,000).
- Gap: no SQL → mention the online course started last month (true, in the profile).
- Tone: level 2 (Confident).

## 4. CV tailoring (same format as the original)
```
python scripts/cv_docx.py dump example_cv_alex_rivera.docx
python scripts/cv_docx.py apply example_cv_alex_rivera.docx example_edits.json Alex_Rivera_CV_Harbourline.docx
```
| Change | Why |
|---|---|
| Generic summary → target line | The top third must say what the CV is for in 4 seconds |
| "Responsible for spreadsheets" → "Cleaned and maintained data for 120+ suppliers" | Action + scale; matches "data quality" in the posting |
| Offsite bullet rewritten | "Logistics coordination" is the second must-have |
| Exact dates for the society role | Consistency with the form |

## 5. One answer
**Question:** "Why Harbourline?" (max 400 characters)
**What it tests:** understanding of their stage and problem, and fit.
**Answer (level 2):** "You're doubling delivery routes this year, and every new route multiplies supplier data. That's the part of operations I like: at Northwind I cleaned the records of 120+ suppliers and wrote the checklist the team still uses to avoid inactive ones. I'd like to do the same at a bigger scale, where clean data decides whether a truck leaves on time."
**Count:** checked with `scripts/count.py --limit 400 --unit chars`.

## 6. Tone dial on the same fact
- Level 1: "Maintained supplier data for 120+ suppliers."
- Level 2: "Cleaned the records of 120+ suppliers and wrote the checklist the team still uses."
- Level 3: "I turned a messy list of 120+ suppliers into data the whole team could trust, and wrote the checklist they still use."
- Not allowed: "Cut supplier costs by 15%" (never measured).
