# 02 — Target analysis: the company and the role

Goal: understand the company and the role better than most candidates. Produce a ranked list of the **hard skills, soft skills and exact keywords** the role needs. Everything in step 03 is built on this, so be precise and honest about what you could and couldn't verify.

## Step 1 — Get the real text
- Use the full posting. If you only have a link, open it. If the page fails (login wall, blocked site, JavaScript form), say so and ask the user to paste the text. Never pretend you read a page you couldn't open.
- If the link looks odd (unofficial domain, job-board copy, tracking redirect), find the posting on the company's own careers page and use that.
- If there's an application form, get every question with its limit (words or characters), plus the deadline and time zone.

## Step 2 — Research the company
Spend effort where it pays: what helps the user write *for this company*. Look in this order and stop when you have enough:
1. **The posting itself**: team, location, products named, repeated phrases.
2. **The company site**: what they sell and to whom, how they make money, the careers page, the values or culture page, the team page.
3. **Recent news (last 12 months)**: funding, launches, expansion, new markets, acquisitions, leadership changes, results, layoffs. Note the date of each item.
4. **The company's own voice**: LinkedIn page and recent posts, the blog, talks or interviews by the people who lead the team that's hiring.
5. **Other open roles at the same company**: they show which teams are growing and what the hiring team cares about.
6. **For large or listed companies**: the latest annual report or investor page (strategy, priorities, numbers).
7. **Employee reviews** (Glassdoor and similar) only for culture signals, labelled as anecdotal.

Extract:
- **What they do**, in one or two plain sentences.
- **Their moment**: growing, launching, entering a market, restructuring… and why this role exists now.
- **Culture and values in their own words**: the phrases they repeat. These are selection criteria.
- **One or two specific, verified details** the user could mention (a recent launch, a number, a market). Each one needs its source and date. These make the "why us" answers concrete.
- **Not verified**: anything you couldn't confirm. Say so.

If you can't browse at all: say it in one line and work from the posting. Never invent a fact about the company. "Why us" answers then rest on what the posting itself says (the team, the products named, the problem the role solves), and you tell the user that one verified detail of their own (a product they used, a recent piece of news) would make the answer stronger.

## Step 3 — Decode the role
- **Tasks**: what the person will actually do day to day.
- **The problem**: in one sentence, in your own words, why this role exists.
- **Success after 6–12 months**: what a great hire would have achieved.
- **Hidden requirements**: what the role needs but the posting doesn't say. Infer them from the tasks, the company's moment and similar roles. Label each one as inferred.

## Step 4 — Rank the skills and keywords
List every requirement, then rank it.

**Priority**
- **Must**: written as required or minimum, in the job title, in the first lines, or repeated.
- **Strong plus**: "preferred", "nice to have", "a plus", or mentioned once in the tasks.
- **Implicit**: not written but clearly needed (from step 3). Labelled as inferred.

**Hard skills**: tools, methods, languages, certifications, domain knowledge, with the level asked ("advanced Excel", "C1 French").

**Soft skills**: translate each vague word into something observable, so step 03 can find proof for it:
- "ownership" means takes a task from start to finish without being chased;
- "stakeholder management" means keeps people with different interests aligned, such as a supervisor, a client or a supplier;
- "resilience" means kept going after a no, a failure or a setback, and changed approach.

**Keywords (10–20, ranked)**: only words that literally appear in the posting or in the company's own pages you found in step 2 (careers page, values page, other postings). Mark the second kind "(company)". Never take keywords from the user's CV, because then the coverage check would just measure the CV against itself. Inferred skills stay under IMPLICIT. Applicant tracking systems and recruiters scan for literal words, so:
- copy the posting's **exact phrasing** ("stakeholder management", not "managing stakeholders");
- include the **exact job title**;
- add the common variant or acronym when both exist ("Search Engine Optimisation (SEO)", "CRM / Salesforce");
- include named tools, methods, certifications and industry terms;
- skip filler ("dynamic", "fast-paced") unless the company repeats it as a value.

## Step 5 — Knockouts
Check before recommending: language, work permit or visa, degree or graduation date, location and on-site days, start date and availability, driving licence, age or nationality rules, the deadline. When the user's status is unknown, mark it "to check", not "pass". Check that the dates fit together and against today's date.

## Step 6 — Show the user one compact block
```
COMPANY: what they do · their moment · values in their words · 1–2 verified details (source, date)
ROLE: the problem it solves · main tasks · success in 6–12 months
MUST: hard … | soft …
STRONG PLUS: …
IMPLICIT (inferred): …
KEYWORDS (ranked): 1. … 2. … 3. …
KNOCKOUTS: ✓ … | to check: …
FIRST READ: apply / apply later / don't apply / another way in. One line on why, with fit 1–5.
NOT VERIFIED: …
```
Keep it scannable. Send it in the same message as your questions (at most 3 in total, see SKILL.md), so the user can correct you and answer in one reply. If there are no questions, continue straight to `03-match-and-write.md` unless they only asked for the analysis.

Save the block in the application file (`applications/YYYY-MM-company-role.md`, from `templates/application.md`) and add a line to `tracker.md` if there is a workspace.
