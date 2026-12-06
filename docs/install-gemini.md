# Install in Gemini

> Checked against the Gemini help center in December 2026. In late 2026 Google replaced **Gems** with **skills** for personal accounts; work and school accounts keep Gems until 2027. Menu names change: if something looks different, see [Create and manage skills for Gemini Apps](https://support.google.com/gemini/answer/17094296).

| Your account | Use |
|---|---|
| Personal Google account, 18 or over | **Option A — Skill** |
| Work or school account, or no "Skills" page yet | **Option B — Gem** |

## Option A — Skill (personal accounts)
1. Download [career-copilot-skill.zip](https://github.com/mattepg-sys/career-copilot/releases/latest/download/career-copilot-skill.zip) and unzip it. You get a folder called `career-copilot` with `SKILL.md` inside.
2. Go to [gemini.google.com](https://gemini.google.com). In the sidebar click **Customize** (if you don't see it, click **More** first), then **Skills** at the top.
3. Click **Create** → **Upload**. Select the `career-copilot` folder (the one that contains `SKILL.md`). If your browser only lets you pick a file, select the ZIP instead.
4. Review what Gemini shows and click **Create**. Make sure the skill is active.
5. In a new chat, type **/** (or **@**) and choose **career-copilot**, attach your CV and write: *"Help me apply to this:"* with the posting.
6. The copilot writes your `profile.md` for you. Save it to Google Drive and attach it at the start of a new chat, so it remembers you.

## Option B — Gem (work or school accounts)
1. Open the [Career Copilot page on GitHub](https://github.com/mattepg-sys/career-copilot), click **Code** → **Download ZIP** and unzip it.
2. In Gemini open **Gems** (in the sidebar, or **Settings → Gems**) and click **New Gem**.
3. **Name:** Career Copilot. **Instructions:** paste everything from `portable/instructions.md`.
4. **Knowledge → Add files:** upload `portable/career-copilot-knowledge.md` (the whole method in one file; Gems accept at most 10 knowledge files).
5. Click **Save**, open the Gem, attach your CV and write: *"Help me apply to this:"* with the posting.

## What's different in Gemini
- Gemini may not run the Python scripts. Then CV tailoring comes as a numbered list of exact edits ("replace this line with…") to apply in Word or Google Docs, so your format stays identical.
- Word counts may be approximate: paste the final text in Google Docs (**Tools → Word count**) before submitting.
