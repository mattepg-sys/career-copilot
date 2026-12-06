#!/usr/bin/env python3
"""Exact word and character counts for application answers.

Usage:
  python count.py --file answer.txt                       (safest: no shell quoting problems)
  python count.py --file answer.txt --limit 500 --unit chars
  python count.py "Your answer text"
  echo "text" | python count.py

--unit: words | chars (with spaces, the usual form limit) | chars_no_spaces
Exit code 1 when the text is over the limit.
"""
import argparse
import sys

for _s in (sys.stdin, sys.stdout):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")   # Windows consoles
    except (AttributeError, ValueError):
        pass


def count(text):
    text = text.replace("\r\n", "\n").strip()
    return {
        "words": len(text.split()),
        "chars": len(text),
        "chars_no_spaces": len("".join(text.split())),
        # web forms (JavaScript) count some characters, such as emoji, as two
        "chars_web": len(text.encode("utf-16-le")) // 2,
    }


def main():
    ap = argparse.ArgumentParser(description="Count words and characters.")
    ap.add_argument("text", nargs="*", help="text to count (or use --file / stdin)")
    ap.add_argument("--file", help="read text from a file (UTF-8)")
    ap.add_argument("--limit", type=int, help="limit to check against")
    ap.add_argument("--unit", choices=["words", "chars", "chars_no_spaces"], default="words")
    a = ap.parse_args()

    if a.file:
        with open(a.file, encoding="utf-8-sig") as f:
            text = f.read()
    elif a.text:
        text = " ".join(a.text)
    else:
        text = sys.stdin.read()

    c = count(text)
    print(f"words: {c['words']}")
    print(f"characters (with spaces): {c['chars']}")
    print(f"characters (without spaces): {c['chars_no_spaces']}")
    if c["chars_web"] != c["chars"]:
        print(f"note: some web forms will count {c['chars_web']} characters (emoji or rare symbols count double)")
    if "\n" in text.strip():
        print("note: line breaks count as 1 character here; some forms count them as 2")
    if a.limit is not None:
        used = c[a.unit]
        if a.unit == "chars":
            used = max(used, c["chars_web"])
        if used <= a.limit:
            print(f"limit: {used}/{a.limit} {a.unit} -> OK ({a.limit - used} left)")
        else:
            print(f"limit: {used}/{a.limit} {a.unit} -> OVER LIMIT by {used - a.limit}")
        sys.exit(0 if used <= a.limit else 1)


if __name__ == "__main__":
    main()
