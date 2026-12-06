# Changelog

All notable changes to Career Copilot. Versions follow [semantic versioning](https://semver.org/).

## [Unreleased]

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
