# 06 — Application answers, motivation and cover letters

## 1. Collect the form exactly
Every question verbatim, with its limit (words or characters, with or without spaces), required/optional, dropdowns, and the order. Also: steps of the selection, deadline and time zone.

## 2. Decode each question
For each question write one line: "What this question really tests: …". Examples:
- "Why do you want to join / participate?" → understanding of what *they* are and do, why the user fits what *they* look for, what the user wants to discover. Not a CV recap.
- "Tell us about an achievement" → ownership, persistence, scale, self-awareness. The "why" matters more than the award.
- "Top 3 skills with examples" → relevance to the role + proof; three different settings.
- "Something you became determined to make happen" → choices, how their thinking changed; outcome in one line at the end.
- "Anything else?" → a concrete proposal or one strong new fact; leave empty rather than repeat the CV.
- "Share a deal / an example company" (VC programs) → judgement: who, why the founders, why now, signals, **main risk and what you'd diligence**, why at this stage. Check the example fits the fund's thesis and stage.
- "Dinner with 3 people" / creative questions → a designed idea with a thread, not three idols; personality with taste.

## 3. Assign stories to questions
One story per question, from `story-bank.md`. A story is one experience: don't build two answers on the same experience unless the user has fewer strong stories than questions; then use a different angle and tell the user. When the user doesn't know a fact, use only what is known and say what is missing. Record the usage in the story bank's log. Ask the user for missing facts before drafting.

## 4. Draft
- Structure: their cause (when relevant) → the relevant proof → the spark. See `00-principles.md`.
- Use the tone level agreed in positioning.
- Concrete details, numbers, choices. One idea per paragraph.
- For short limits (≤ 500 characters): 3–4 sentences max, every word working.

## 5. Count and verify (mandatory)
Save each answer to a text file, then count it (a file avoids problems with quotes and apostrophes on the command line):
```
python scripts/count.py --file q1.txt --limit 1500 --unit chars     # --unit words | chars | chars_no_spaces
```
Reports words, characters with spaces, characters without spaces, and OK / OVER LIMIT. Use the unit the form uses ("characters" usually means with spaces). Stay under every limit with a small margin, and report the exact count to the user. If the script notes that line breaks or emoji may count double, keep under the limit with the higher count.
Then fact-check line by line against `profile.md`; mark anything unverifiable `[TO VERIFY]`.

## 6. Deliver
For each answer: the question, the final text ready to paste, the count, and one line on the strategic angle. Offer a variant only when it adds a real choice (e.g. bolder vs safer). Save final versions in the application file (`applications/…md`) — the user will need them for interviews.

## Cover and motivation letters
- Max one page, 3–4 paragraphs: (1) a specific hook about *them* (insider detail or sharp observation) and the role; (2) the 2 most relevant proofs with numbers; (3) what the user wants to learn/contribute there specifically; (4) a short close.
- Never start with "I am writing to apply for…".
