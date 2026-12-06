# Install in Claude (recommended)

> Checked against the Claude help center in December 2026. Menu names change over time: if something looks different, see [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Works on the Free, Pro, Max and Ultra plans. On a Team or Enterprise plan, an owner must first allow skills and code execution for the organisation.

## Option A — Claude app (claude.ai or desktop), no technical knowledge needed

1. **Download the skill:** [career-copilot-skill.zip](https://github.com/mattepg-sys/career-copilot/releases/latest/download/career-copilot-skill.zip). Do **not** unzip it.
2. **Turn on code execution.** In Claude, open **Settings → Capabilities** and switch on **Code execution and file creation** (in the newer layout it's called **Create and edit files**). The copilot needs it to edit your CV and count words.
3. **Upload the skill.** Go to **Customize → Skills**, click **+**, then **+ Create skill**, then **Upload a skill**, and choose the ZIP from step 1.
4. Check that **career-copilot** appears in your skills list with its switch **on**.
5. Open a new chat, attach your CV (the Word .docx if you have it) and write: *"Help me apply to this:"* followed by the job link or the pasted posting.

**How it remembers you between chats.** The copilot writes your profile (`profile.md`) itself, from your CV and what you tell it. You never fill it in. Where it's kept:
- **Best: Claude desktop with a folder.** In the desktop app, connect a folder on your computer (for example `Career`). The copilot saves and updates `career-workspace/` there by itself. Nothing to do.
- **claude.ai or the app without a folder:** create a **Project** (for example "My applications") and chat inside it. When the copilot gives you an updated `profile.md`, add it to the project's files with one click. Every new chat in the project will know you.

**Updating to a new version:** download the new ZIP, open **Customize → Skills**, open career-copilot, click **…** next to its switch, **Delete**, then upload the new ZIP. Your profile files are not affected.

## Option B — Claude Code

```bash
git clone https://github.com/mattepg-sys/career-copilot.git
mkdir -p ~/.claude/skills
cp -r career-copilot/skill/career-copilot ~/.claude/skills/
pip install python-docx
```
Then, in any folder where you want to keep your applications, run `claude` and write: *"Help me apply to this:"* followed by the posting. Your profile is saved in `career-workspace/` in that folder.

## Check it works
Ask: *"Count the words in: hello world"*. It should run `count.py` and answer **2 words, 11 characters**.

## If the upload fails
- Upload the ZIP exactly as downloaded. If you built your own ZIP, it must contain a folder named `career-copilot` with `SKILL.md` inside it (not `SKILL.md` on its own).
- Make sure code execution is on (step 2) and, on a work account, that your organisation allows skills.
