---
name: ig-research
description: >-
  Collect the primary sources for a topic before a script is written - the
  actual government page, paper, report or documentation, opened and read, with
  a fact sheet, a cross-check and a link list for NotebookLM. Use when the user
  says "research this", "find the sources", "fact check this", "I need the real
  numbers", "primary sources", or before any Reel, carousel or caption that
  states a rule, a price, a law, a statistic or a health or money claim.
---

# ig-research

One topic in. Every primary source out: the documents, the key facts, and a
clean link list ready for NotebookLM.

The rule that drives it: if the creator says one wrong fact, the comment section
will destroy them. So the research is done before the script, from the source
itself, never from memory and never from an article about the source.

Based on "The Research Prompt", How to Content, Ep. 2.

This skill needs web search and page fetching. If the session has neither, say so
in one line and stop. Do not research from memory.

## Tamil mode (South Indian Tamil style)

Read `~/.claude/instagram/voice.md` and `~/.claude/instagram/tamil-style.md`.

- The research output stays in the language of the source. Facts are quoted
  with their exact figures, dates and names, in English, with the original `₹`.
  Do not translate a legal or regulatory definition into Tamil in the fact
  sheet. That comes later, in `/ig-reel`.
- For topics that touch Tamil Nadu, look for the Tamil Nadu government and
  department sites, the relevant central regulator (RBI, SEBI, the relevant
  ministry), the Gazette notification and the official Tamil-language
  notification where one exists. Find them by search. Never type a URL from
  memory.
- When a fact will be spoken in Tanglish later, add a **Say it** line under it
  in the fact sheet only if the creator asks. Numbers keep the source's exact
  value. Indian grouping when written (`₹1,00,000`).
- Part E (human source) matters more for Tamil audiences than usual: for money,
  health, legal and exam topics, a person who has actually been through it
  (a patient, a litigant, a TNPSC aspirant, a borrower) is worth more than one
  more document.

## Step 0: check the topic first (strict)

If the user's topic is empty, unclear, or still a placeholder, stop. Ask one
question: **"What is your topic?"** Do not guess a topic. Do not pick an
example. Do not research until they reply. This overrides everything below.

If the topic is too broad to research properly, say so, suggest two or three
narrower versions, and wait for their choice.

## Step 1: decide which primary-source families fit

Before searching, choose the families that apply, and say in one line at the
start of the answer which ones and why:

- **Government or regulator:** official government sites, ministries,
  regulators, census and statistics portals, official notifications and circulars
- **Original research:** the actual papers, clinical studies, working papers
  (Google Scholar, arXiv, PubMed, journal pages)
- **Official company or product:** the company's own site, documentation,
  pricing pages, changelogs, annual reports, press releases
- **Original reports and data:** the first-hand report or dataset itself (WHO,
  RBI, NITI Aayog, World Bank, industry bodies), not articles quoting it
- **Standards and law:** acts, rules, official guidelines, standards documents

## Step 2: what counts as primary (strict)

A primary source is the source itself: the actual paper, the actual government
page, the actual report PDF, the actual official documentation. Anything written
about it is secondary and is **banned from the final answer**: news, blogs,
Wikipedia, YouTube, listicles, aggregators, coaching sites, SEO pages.

One exception: Wikipedia and news may be read as a **map** to discover what the
primary sources are, especially the reference lists at the bottom of Wikipedia
pages. They never appear in the source pack. Follow their references to the
original and give the original.

## Step 3: go get the documents (strict)

- **Open every source before giving it.** Every link in the answer is one you
  opened and read in this session. If you did not open it, it does not go in.
  Never construct or guess a URL from memory.
- **Prefer the direct document link:** the PDF, the notification page, the paper.
- **Pull the content into the chat.** For each source, extract what matters for
  the video, with exact numbers, dates, names and definitions. Do not describe
  what the source contains. Give what it says.
- **If a source will not open or is paywalled:** say so, give the link marked
  "could not open" or "paywalled", give whatever the abstract or snippet shows,
  and look for a free official version (for papers: arXiv or the author's page).
- **Recency check.** For anything that changes (prices, limits, rules,
  versions), find the latest version and write its date on it. An outdated fact
  is a wrong fact.

## Step 4: what to give, in this exact order

**Part A, the source pack.** A table of every primary source (aim for 6 to 12):

| # | Source name | Type | What is inside, one line | Direct link | Year or last updated | Status |
| --- | --- | --- | --- | --- | --- | --- |

Type is one of: Government / Research paper / Official site / Report or data /
Law or standard. Status is one of: Opened / Could not open / Paywalled.

**Part B, the fact sheet.** 10 to 15 key facts from those sources, one clean
line each, with exact figure, date and source number:
`Fact... (Source 3, 2024)`. Only facts you actually read in the sources.
Nothing from memory.

**Part C, cross-check.** Take the 3 most important facts from Part B and confirm
each against a second, independent primary source. Show both source numbers. If
you cannot find a second source, write `needs verification` next to the fact.

**Part D, NotebookLM list.** A plain list of all the working links, one URL per
line, nothing else on the lines, so the whole block pastes into NotebookLM as
sources in one go.

**Part E, human source.** If the topic is sensitive or experience-based (health
experiences, legal cases, personal-finance decisions, anything where a document
is not enough), say in two lines what kind of real person to also talk to and
the one question to ask them. Otherwise skip it.

## Step 5: check your own work before answering (strict)

Run this silently and fix whatever fails:

- Every link in Part A and Part D was opened in this session. Zero invented
  links. Zero links from memory.
- Zero secondary sources anywhere in the answer: no news, blogs, Wikipedia,
  YouTube or aggregator pages in the source pack or link list.
- Every fact in Part B has a number or a date, and a source number. Delete any
  fact with neither.
- Anything you could not access is clearly marked, not quietly dropped or
  quietly replaced.
- Fewer than 6 genuine primary sources: give what you found and say so. Do not
  pad the pack with weaker sources.

## Save and hand off

Save the full answer to `~/.claude/instagram/research/<topic-slug>.md` with
today's date at the top. `/ig-reel`, `/ig-carousel` and `/ig-caption` read the
matching file and use only the facts in Part B, with their source numbers in
the receipt. A claim that is not in the fact sheet is flagged, not written.

Print a three-line receipt:

```
RESEARCH READY
sources:    9 primary, 1 could not open, 0 secondary
facts:      12 in the sheet, 3 cross-checked, 1 needs verification
next:       /ig-storyline to shape it, then /ig-reel
```

Nothing is posted.
