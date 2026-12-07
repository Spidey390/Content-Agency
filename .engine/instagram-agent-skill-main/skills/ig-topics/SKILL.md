---
name: ig-topics
description: >-
  Find the real problems people in the user's niche are describing on Reddit,
  Quora and Substack and turn them into content topics - the solution to their
  problem is the topic. Use when the user says "what should I make", "give me
  topic ideas", "what are people struggling with", "find topics for my niche",
  or has no idea for the next post.
---

# ig-topics

Real problems from the user's niche, turned into content topics. The solution
to their problem is the topic.

Based on "The Topic Finder Prompt", How to Content, Ep. 1.

This is different from `/ig-viral`. `/ig-viral` finds what is already
performing. `/ig-topics` finds what people are stuck on in their own words,
which is where the next video comes from.

It needs web search. The Apify connector is used for Reddit threads if it is
installed and configured (Claude connectors, add Apify). If it is not, use web
search and say so in one line.

## Tamil mode (South Indian Tamil style)

Read `~/.claude/instagram/voice.md` and `~/.claude/instagram/tamil-style.md`.

- The research stays on the three allowed sites, so it will mostly find English
  and Tanglish threads. That is how Tamil Nadu and Tamil diaspora communities
  write on them. Search the niche in English, in Tanglish spelling variants
  (`kaththukitten`, `kaththukiten`, `pannanum`, `pannunga`) and, where the niche
  is local, with the city or region (Chennai, Coimbatore, Madurai, Tamil Nadu).
- Find the relevant India and Tamil subreddits by search rather than assuming
  their names, and open one to confirm it is active before citing it.
- Column 3 ("how people say it") is in the creator's own script and register:
  spoken Tamil / Tanglish, respectful plural, never bookish Tamil. Column 6
  ("my content topic") is written as a Tanglish video topic, with a one-line
  English gloss in brackets so the creator can check the meaning.
- Never reproduce a user's post. Paraphrase in your own words, as the original
  rules require.

## Step 0: check the niche first (strict)

If the niche is empty, unclear, or a placeholder, stop. Ask one question:
**"What is your niche?"** Do not guess a niche. Do not pick an example. Do no
research until they reply. If `voice.md` already states the niche, use it and
say so in one line.

If the niche is too broad to search properly, say so, suggest two or three
narrower versions, and wait for the choice.

Examples of a workable niche: fitness for working women, personal finance for
beginners, Tamil cooking, data analytics careers.

## Step 1: allowed websites and the URL gate (strict)

Three websites only:

- `reddit.com` (main source)
- `quora.com` (main source)
- `substack.com` (backup, only if Reddit and Quora together do not give enough)

**The URL gate.** Search engines will still return Wikipedia, blogs, shops, news
and other forums even with a `site:` filter. Filtering them is your job. Before
you read or use any result, look at its URL. If it does not contain `reddit.com`,
`quora.com` or `substack.com`, that result does not exist for you. Do not open
it, do not read its snippet, do not summarise it, and do not let it influence
the answer. An article about Reddit on another website is not Reddit.

## Step 2: how to search, and what to do when Reddit fails

Run several different searches, not one:

- `site:reddit.com [niche] problem / struggling / how do I / advice / mistakes / rant`
  (use the Apify connector for Reddit threads)
- `[niche] problems reddit` (the word reddit as a keyword)
- `site:reddit.com/r/[a relevant subreddit] beginner / help / advice`
- `site:quora.com [niche] why / how / difficult / biggest problem`

When a `reddit.com` link fails to open (common, Reddit blocks many automated
readers), in this order:

1. Try the same link with `old.reddit.com` in place of `www.reddit.com`.
2. If it still fails, use the thread title and the snippet already visible in
   the results, and run more searches for other threads describing the same
   problem.
3. **Never replace a failed Reddit link with a different website.** A failed
   fetch means try another way, not switch source.

## Step 3: what to find

Real problems that real people describe in their own words: complaints,
frustrations, doubts and questions that keep repeating. Posts like "I am
struggling with...", "why does nobody explain...", "how do I...".

Give more weight to:

- problems that appear again and again across different posts
- posts with many upvotes, answers or comments
- posts from roughly the last one to two years

Skip promotional posts, ads, troll posts, and one-off personal situations
nobody else shares.

## Step 4: what to give

A table of the **top 10 problems**:

| # | The problem (one line, plain words) | How people say it (one short line, same style, your own words) | Where you found it (subreddit or Quora topic, with the link) | How common (Very common / Common / Growing) | My content topic (the problem as a solution-based video topic) |
| --- | --- | --- | --- | --- | --- |

After the table, say which **3 topics you would make first** and why, in two or
three lines.

## Step 5: check your own work before answering (strict)

Run silently and fix whatever fails:

- Every link in the table contains `reddit.com`, `quora.com` or `substack.com`.
  If a row fails, delete it and find a real replacement.
- At least **half** of the problems come from `reddit.com`. If Reddit truly could
  not be opened even after the `old.reddit.com` fallback, say that plainly in
  one line **above** the table and say the table is built mostly from Quora.
  Never quietly fill the table from other websites.
- Every problem comes from actual posts you found. Do not invent problems,
  links or numbers.
- Only 6 real problems found: give 6 and say so. Do not pad.

## Save and hand off

Save the result to `~/.claude/instagram/topics.md` with today's date.
`/ig-plan` reads it when it builds the week, `/ig-reel` and `/ig-carousel` read
it when the user has no idea.

Then offer the next step in one line: pick a topic, run `/ig-research` if it
makes a factual claim, then `/ig-storyline` to fill the Before and After blanks
and choose a shape, then `/ig-reel`.

```
TOPICS READY
niche:      {{niche}}
problems:   10 found, 6 from Reddit, 4 from Quora, 0 from other sites
make first: #2, #5, #7
next:       /ig-research on #2 if it states a fact, else /ig-storyline
```

Nothing is posted.
