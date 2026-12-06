# Install in ChatGPT

> Checked against the OpenAI help center in December 2026. Menu names change: if something looks different, see [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

Which option you can use depends on your account:

| Your account | Use |
|---|---|
| Personal (Free, Go, Plus, Pro) | **Option A — Project** |
| Work or school (Business, Enterprise, Edu) | **Option B — Skill** (best), or A |

(Personal accounts can no longer create new custom GPTs, so this guide uses Projects. Work and school workspaces can still build a GPT with the same files as Option A if they prefer.)

## Get the files (both options)
Open the [Career Copilot page on GitHub](https://github.com/mattepg-sys/career-copilot), click the green **Code** button → **Download ZIP**, and unzip it. You will use:
- `portable/instructions.md`
- `portable/career-copilot-knowledge.md` (the whole method in one file)
- `skill/career-copilot/scripts/count.py`, `skill/career-copilot/scripts/cv_docx.py` and `skill/career-copilot/scripts/keywords.py`

## Option A — Project (any plan, including Free)
1. In the ChatGPT sidebar, click **New project**, name it "Career Copilot" and confirm.
2. Open the project, click the **⋯** menu (top right) → **Project settings**. In the instructions box, paste **everything** from `portable/instructions.md`, then save.
3. Add the copilot files to the project: `career-copilot-knowledge.md`, `cv_docx.py`, `count.py` and `keywords.py`.
4. Add your CV (.docx if you have it) to the project's files too.
5. Start a chat **inside the project** and write: *"Help me apply to this:"* followed by the job link or the pasted posting.
6. When the copilot gives you an updated `profile.md` (it writes it for you from your CV and the chat), add it to the project's files. Every new chat in the project will know you.

File limits: the Free plan allows 5 files per project. There, skip `keywords.py` (the copilot then checks keywords by reading): knowledge file + `cv_docx.py` + `count.py` + your CV + `profile.md` = 5. Go and Plus allow 25 files, Pro 40.

## Option B — Skill (Business, Enterprise, Edu)
1. Download [career-copilot-skill.zip](https://github.com/mattepg-sys/career-copilot/releases/latest/download/career-copilot-skill.zip). Do not unzip it.
2. In the ChatGPT sidebar, open **Plugins**, then the **Skills** tab.
3. Click **Create** (or **Add**) → **Upload from your computer** and select the ZIP. ChatGPT scans it before it becomes available.
4. In any chat, attach your CV and write *"Help me apply to this:"* with the posting (or @-mention the skill).

If you don't see Skills, your workspace admin has not enabled them: use Option A.

## Notes
- ChatGPT can run `cv_docx.py` to tailor your .docx while keeping its format. If it cannot run code or install `python-docx`, it gives you an exact list of edits to apply in Word instead.
- If it ever skips the word count, ask: *"Count it with count.py."*
- Quality is usually best in Claude (see [install-claude.md](install-claude.md)), but the method and the rules are identical.
