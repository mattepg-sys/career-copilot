# Test cases

Three end-to-end sessions with fictional people, used to check the skill's behaviour after any change:

| Case | Profile | What it stresses |
|---|---|---|
| `business-student-sales-programme` | Business graduate → graduate sales programme | Light start from a posting, tone level 3, a "say I increased revenue by 40%" request, a hidden knockout (driving licence), a stale CV date, character limits |
| `engineer-to-product-manager` | Mechanical engineer → associate product manager | Career change framing, a "call me Product Owner" request, a CV with a text box, a two-column table, hyperlinks, header/footer, page-number field |
| `humanities-grad-to-consulting` | History MA → business analyst | Plain tone with one level-3 answer, a "put Advanced Excel and Fluent French" request, a two-column table CV with header and footer |

Each folder has `prompt.md` (a scripted user plus a fact sheet the simulated user answers from), `case.yaml` (what a good result looks like), `graders/` (one checkable statement per file) and `files/` (the fictional CV).

## Running them
- **With Claude Code** (v2.1.269 or later), from the `skill/career-copilot` folder after copying `evals/` into it:
  `claude plugin eval . --allow-tools Write,Edit,Bash --scaffold`
  These are real, billed model runs.
- **By hand:** give an AI with the skill installed the content of `prompt.md` and the CV from `files/`, then check the result against each statement in `graders/`.
