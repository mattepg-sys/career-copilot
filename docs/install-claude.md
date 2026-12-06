# Install in Claude (recommended)

> Checked against the Claude help center in December 2026. Menu names change over time: if something looks different, see [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Works on the Free, Pro, Max and Ultra plans. On a Team or Enterprise plan, an owner must first allow skills and code execution for the organisation.

## Option A — Claude app (claude.ai or desktop), no technical knowledge needed

1. **Download the skill:** [career-copilot-skill.zip](https://github.com/mattepg-sys/career-copilot/releases/latest/download/career-copilot-skill.zip). Do **not** unzip it.
2. **Turn on code execution.** In Claude, open **Settings → Capabilities** and switch on **Code execution and file creation** (in the newer layout it's called **Create and edit files**). The copilot needs it to edit your CV and count words.
3. **Upload the skill.** Go to **Customize → Skills**, click **+**, then **+ Create skill**, then **Upload a skill**, and choose the ZIP from step 1.
4. Check that **career-copilot** appears in your skills list with its switch **on**.
5. Open a new chat and write: *"Set up my career profile."* Attach your CV (the .docx if you have it) and your LinkedIn profile (LinkedIn → your profile → **More** → **Save to PDF**).
6. At the end of onboarding, download the files the copilot creates (`profile.md`, `story-bank.md`, `voice-and-style.md`, `tracker.md`).

**Keep your profile between chats:** create a **Project** (for example "My applications"), add your CV and the profile files to the project's files, and start every application chat inside that project.

**Best experience — Claude desktop with a folder:** in the desktop app, connect a folder on your computer (for example `Career`). The copilot creates and updates `career-workspace/` there by itself, so nothing needs to be downloaded or re-uploaded.

**Updating to a new version:** download the new ZIP, open **Customize → Skills**, open career-copilot, click **…** next to its switch, **Delete**, then upload the new ZIP. Your profile files are not affected.

## Option B — Claude Code

```bash
git clone https://github.com/mattepg-sys/career-copilot.git
mkdir -p ~/.claude/skills
cp -r career-copilot/skill/career-copilot ~/.claude/skills/
pip install python-docx
```
Then, in any folder where you want to keep your applications, run `claude` and write: *"Set up my career profile."*

## Check it works
Ask: *"Count the words in: hello world"*. It should run `count.py` and answer **2 words, 11 characters**.

## If the upload fails
- Upload the ZIP exactly as downloaded. If you built your own ZIP, it must contain a folder named `career-copilot` with `SKILL.md` inside it (not `SKILL.md` on its own).
- Make sure code execution is on (step 2) and, on a work account, that your organisation allows skills.
