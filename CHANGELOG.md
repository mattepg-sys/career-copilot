# Changelog

All notable changes to Career Copilot. Versions follow [semantic versioning](https://semver.org/).

## [Unreleased]

## [1.1.0] — 2026-12-06
A lighter, more focused copilot built around two jobs: analysing the target, and matching and writing.

### Changed
- **No long onboarding.** The user starts with a CV and a posting. A quick profile is built from the CV, with at most 3 questions, and grows with each application.
- **Profile = experience cards.** Each experience is tagged with the hard skills, soft skills and keywords it proves, plus a skill index. The copilot writes it; the user never edits it. Story bank and voice-and-style are merged into it.
- **Target analysis** (new module 02): where to research the company, a compact output block, and hard/soft skills ranked must / strong plus / implicit, plus 10–20 keywords in the posting's exact wording.
- **Match and write** (new module 03): requirement → proof table, keyword coverage before → after, then CV and answers in one delivery.
- **CV format locked.** Only text changes. Reordering sections or adding/removing sections needs the user's OK; fonts, layout and design are never touched; same page count.
- **Weak answers are flagged, not forced.** When no experience fits a question or the facts are thin, the answer is marked ⚠ weak, with 1–2 precise questions to the user that would make it strong.
- **Keywords come from the target**: the posting or the company's own pages, never from the user's CV.
- Tone level is no longer asked: default 2, the user can change it any time.
- Career map, outreach and interview prep are now optional extras (`extras/`).
- Example walkthrough and portable instructions rewritten for the new flow.

### Added
- `cv_docx.py compare ORIGINAL NEW [--pages]`: checks that only text changed (styles, fonts, page setup, tables, links, pictures, page count).
- `cv_docx.py apply` warns when `replace` flattens a line that mixed formats.
- `keywords.py`: keyword coverage of a CV or text (exact phrasing, alternatives, simple word endings).

### Removed
- Modules 01-onboarding, 04-positioning, 05-tailored-cv, 06-application-answers, 09-submission-checklist (merged into the new modules); templates story-bank and voice-and-style.

## [1.0.0] — 2026-12-06
First public release.

### Method
- Skill with a router (`SKILL.md`) and ten modules: principles, onboarding, career map, opportunity analysis, positioning, tailored CV, application answers, outreach, interview prep, submission checklist.
- Core rules: truth always; tone dial 1 Plain / 2 Confident / 3 Sales with no level 4; "them first, then you, then the spark"; answer the question asked; exact counts; privacy.
- Clearer level-4 refusal with an example, and the rule that tone levels change framing, never facts.
- Templates for the user's workspace: profile, story bank, voice and style, tracker, application file.

### Scripts
- `count.py`: exact words and characters, limit check with exit code, `--file` input, web-form (UTF-16) character note, Windows-safe output.
- `cv_docx.py`: format-preserving CV editor (`dump`, `apply`, `pdf`). Handles tables (including nested), text boxes, headers and footers, two-column sections, multi-run lines, tabs and line breaks, and hyperlinks (editable with `replace_runs` without breaking the link). Protects section breaks, fields and pictures; refuses to overwrite the original CV.

### Install
- `career-copilot-skill.zip` release asset for Claude, Gemini skills and ChatGPT skills.
- Guides for Claude (Customize → Skills), ChatGPT (Projects for personal accounts, Skills for work accounts) and Gemini (Skills for personal accounts, Gems for work accounts), checked against the help centers in December 2026.
- `portable/instructions.md` and a single `portable/career-copilot-knowledge.md` for ChatGPT Projects and Gemini Gems.

### Project
- MIT license, contributing guide, FAQ, worked example (fictional "Alex Rivera"), and three end-to-end test cases in `evals/`.
