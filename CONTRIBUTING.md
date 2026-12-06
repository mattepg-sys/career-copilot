# Contributing to Career Copilot

Thanks for helping. Career Copilot is used by students and career changers, many of them non-technical, so clarity matters as much as cleverness.

## The principles are not negotiable
`skill/career-copilot/references/00-principles.md` is the heart of the product. Contributions that weaken it will not be merged, however useful they look:
- **Truth always.** Every claim comes from the user's profile or from what they said. No invented or inflated numbers, titles, results, skills or languages.
- **Tone dial 1 Plain / 2 Confident / 3 Sales, and no level 4.** Levels change framing, never facts.
- **Them first, then you, then the spark.**
- **Answer the question actually asked.**
- **The user's CV design is locked:** only text changes, unless the user asks otherwise.
- **Exact counts** against every limit.
- **Privacy:** no ID numbers, addresses, health or bank data, confidential employer information.

Improvements that make these rules *work better* (clearer wording, better examples, better refusals) are very welcome.

## What helps most
- A conversation where the copilot behaved badly: open an issue with the (anonymised!) exchange, what you expected, and which AI and plan you used.
- A CV `.docx` layout that `cv_docx.py` handles badly. Please share a **fictional** CV that reproduces the problem, never a real one.
- Updated install steps when Claude, ChatGPT or Gemini rename their menus. Link the help-center page you checked.
- Translations of the docs (the skill itself stays in English; it already answers in the user's language).

## How to propose a change
1. Fork the repository and create a branch.
2. Make your change. Keep `SKILL.md` short (it routes to the references; details live in `references/`). Keep `portable/instructions.md` under 8,000 characters.
3. If you changed anything in `skill/career-copilot/`, run:
   ```bash
   python tools/build_release.py
   ```
   and commit the regenerated `portable/career-copilot-knowledge.md`.
4. If you changed a script, run the example cycle:
   ```bash
   pip install python-docx
   cd examples
   python ../skill/career-copilot/scripts/cv_docx.py dump example_cv_alex_rivera.docx
   python ../skill/career-copilot/scripts/cv_docx.py apply example_cv_alex_rivera.docx example_edits.json /tmp/out.docx
   python ../skill/career-copilot/scripts/cv_docx.py compare example_cv_alex_rivera.docx /tmp/out.docx
   python ../skill/career-copilot/scripts/keywords.py /tmp/out.docx --kw "data quality; Excel; SQL"
   python ../skill/career-copilot/scripts/count.py "hello world"
   ```
   Keep the command-line interface backwards compatible.
5. For behaviour changes, run the test cases in `evals/` (see `evals/README.md`) and say in the pull request what changed.
6. Open a pull request explaining the problem and the fix. Add a line to `CHANGELOG.md` under "Unreleased".

## Rules for examples and test data
- Fictional people and organisations only ("Alex Rivera", "Harbourline" and the profiles in `evals/`). No real names, schools or employers of real people.
- No personal data in issues, commits or files.

## License
By contributing you agree that your contribution is released under the MIT License, copyright "Career Copilot contributors".
