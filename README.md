# Career Copilot

**An AI application coach you install in Claude, ChatGPT or Gemini.** It interviews you once, builds your career profile, and then helps you with every application: analysing the opportunity, deciding whether to apply, tailoring your CV *in your own CV's format*, writing form answers and outreach messages, and preparing you for interviews.

> **As assertive as you want. Never false.** Career Copilot will make your real experience sound as strong as it honestly can — and will refuse to invent numbers, titles or results.

**[⬇ Download the skill (career-copilot-skill.zip)](https://github.com/mattepg-sys/career-copilot/releases/latest/download/career-copilot-skill.zip)** · then follow the guide for your AI below.

## What it does

1. **Onboarding interview (20–30 min, once; a 10-minute quick version exists).** Upload your CV and LinkedIn; the copilot asks the questions a great career coach would ask and builds your profile, story bank and writing style.
2. **Career map.** 3–5 realistic career paths, with what to emphasise for each.
3. **Every application, step by step.** Paste a link or a posting:
   - research of the organisation and what they *really* look for;
   - knockout checks and an honest go / no-go;
   - your positioning (a target line, proofs, gaps, tone);
   - answers to every question, counted against the limits;
   - a tailored CV `.docx` that keeps your original layout, with a short explanation of every change;
   - outreach messages, referrals, interview and test prep.
4. **Tone dial.** Choose 1 · Plain, 2 · Confident or 3 · Sales. All three are true; there is no level 4.

## Install (pick your AI)

| | Quality | Guide |
|---|---|---|
| **Claude** (claude.ai, desktop app, Claude Code) | Best: native skill, edits your CV file, exact word counts | [docs/install-claude.md](docs/install-claude.md) |
| **ChatGPT** (Project on any plan, or Skill on work accounts) | Very good when it can run code; otherwise CV edits come as a list | [docs/install-chatgpt.md](docs/install-chatgpt.md) |
| **Gemini** (Skill on personal accounts, Gem on work accounts) | Good: same method; CV edits usually come as a list to apply by hand | [docs/install-gemini.md](docs/install-gemini.md) |

New to all this? Start with the Claude guide: every step is explained, no technical knowledge needed.

## First conversation
After installing, open a new chat and write:
> Set up my career profile.

Then, for every opportunity:
> Help me apply to this: [link or pasted posting]

## What's inside
```
skill/career-copilot/        ← the skill (this folder is what the ZIP contains)
  SKILL.md                   ← entry point and router
  references/                ← the method, one module per step (00-principles first)
  templates/                 ← your profile, story bank, style, tracker, application file
  scripts/                   ← count.py (word/character counter), cv_docx.py (format-preserving CV editor)
portable/instructions.md     ← single-file instructions for ChatGPT Projects and Gemini Gems
portable/career-copilot-knowledge.md ← the whole method in one file (generated)
docs/                        ← install guides, how it works, FAQ
examples/                    ← a full worked example with a fictional person
evals/                       ← end-to-end test cases with fictional profiles
tools/build_release.py       ← builds the ZIP and the knowledge file
```

## Privacy
Your data stays in your own chats and files. The copilot is instructed never to ask for or store ID numbers, home address, health or bank data, or confidential employer information. Remember that whatever you paste into an AI service is processed under that service's terms. More in the [FAQ](docs/faq.md).

## Contributing
Improvements are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). The core principles (truth always, no level 4, privacy) are not negotiable. Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License
MIT — free to use, share and improve. See [LICENSE](LICENSE).
