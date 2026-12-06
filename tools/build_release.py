#!/usr/bin/env python3
"""Build the files people download, from skill/career-copilot/.

  python tools/build_release.py

Creates:
  portable/career-copilot-knowledge.md   all references + templates in one file
                                          (for ChatGPT Projects and Gemini Gems, which cap file counts)
  dist/career-copilot-skill.zip          the skill folder only, ready to upload to Claude / Gemini / ChatGPT

Run it after every change to the skill, and commit portable/career-copilot-knowledge.md.
"""
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skill", "career-copilot")
SKIP_DIRS = {"__pycache__", ".git"}
SKIP_FILES = {".DS_Store", "Thumbs.db", "desktop.ini"}


def build_knowledge():
    parts = ["# Career Copilot — knowledge file\n",
             "> Generated from `skill/career-copilot/` by `tools/build_release.py`. Do not edit by hand.\n",
             "> Modules 00–04 are the method; optional extras and the templates follow.\n"]
    for folder in ("references", "extras", "templates"):
        for name in sorted(os.listdir(os.path.join(SKILL, folder))):
            if not name.endswith(".md"):
                continue
            with open(os.path.join(SKILL, folder, name), encoding="utf-8") as f:
                body = f.read().strip()
            label = {"references": name, "extras": f"extra {name}", "templates": f"template {name}"}[folder]
            parts.append(f"\n\n---\n\n<!-- FILE: {label} -->\n\n{body}\n")
    out = os.path.join(ROOT, "portable", "career-copilot-knowledge.md")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(parts))
    print("wrote", os.path.relpath(out, ROOT))


def build_zip():
    os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
    out = os.path.join(ROOT, "dist", "career-copilot-skill.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for base, dirs, files in os.walk(SKILL):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for name in sorted(files):
                if name in SKIP_FILES or name.endswith(".pyc"):
                    continue
                full = os.path.join(base, name)
                arc = os.path.join("career-copilot", os.path.relpath(full, SKILL)).replace(os.sep, "/")
                z.write(full, arc)
    print("wrote", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    build_knowledge()
    build_zip()
