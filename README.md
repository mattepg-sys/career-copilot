# Career Copilot

**An AI application coach you install in Claude, ChatGPT or Gemini.** Paste a job posting and your CV. It analyses the company and the role, then tells your real experience in the way that role needs: in your CV (same design, new content) and in the application questions.

> **As assertive as you want. Never false.** Career Copilot will make your real experience sound as strong as it honestly can — and will refuse to invent numbers, titles or results.

**[⬇ Download the skill (career-copilot-skill.zip)](https://github.com/mattepg-sys/career-copilot/releases/latest/download/career-copilot-skill.zip)** · then follow the guide for your AI below.

## What it does

It does two things, and does them well:

1. **Analyses the target.** The company: what it does, its current moment, its values in its own words, verified recent facts. The role: the problem it solves, and a **ranked list of hard skills, soft skills and the exact keywords** your CV needs.
2. **Matches and writes.** It finds the experiences of yours that prove each requirement, then:
   - tailors your CV `.docx`, changing **only the text**: fonts, layout and design stay exactly as you made them, and a built-in check proves it;
   - shows your **keyword coverage** before and after, and what's still missing and why;
   - writes the application answers within their exact word or character limits.

It remembers you: your experiences are saved in a profile, organised by the skills each one proves. It builds the profile from your CV and your chats; you never fill in a form. Every application makes it stronger.

**Tone dial.** 1 · Plain, 2 · Confident, 3 · Sales. All three are true; there is no level 4.

Optional extras when you ask: which careers fit you, messages to recruiters or alumni, interview preparation.

## Install (pick your AI)

| | Quality | Guide |
|---|---|---|
| **Claude** (claude.ai, desktop app, Claude Code) | Best: native skill, edits your CV file, exact word counts | [docs/install-claude.md](docs/install-claude.md) |
| **ChatGPT** (Project on any plan, or Skill on work accounts) | Very good when it can run code; otherwise CV edits come as a list | [docs/install-chatgpt.md](docs/install-chatgpt.md) |
| **Gemini** (Skill on personal accounts, Gem on work accounts) | Good: same method; CV edits usually come as a list to apply by hand | [docs/install-gemini.md](docs/install-gemini.md) |

New to all this? Start with the Claude guide: every step is explained, no technical knowledge needed.

## First conversation
After installing, open a new chat, attach your CV (the Word .docx if you have it) and write:
> Help me apply to this: [link or pasted posting]

That's it. It asks at most a few questions, only when the answer changes the result.

## What's inside
```
skill/career-copilot/        ← the skill (this folder is what the ZIP contains)
  SKILL.md                   ← entry point and router
  references/                ← the method: principles, profile, target analysis, match and write, final check
  extras/                    ← optional: career map, outreach, interview prep
  templates/                 ← your profile, application file, tracker
  scripts/                   ← cv_docx.py (format-locked CV editor + check), keywords.py (keyword coverage), count.py (word/character counter)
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
