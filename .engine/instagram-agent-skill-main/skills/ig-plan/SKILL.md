---
name: ig-plan
description: >-
  Build the week on Instagram - what to post, which format, when, and who to
  engage with. Use when the user says "plan my week", "what should I post",
  "content calendar", "I have nothing to post about", or wants a posting
  schedule and an engagement list.
---

# ig-plan

The control room. Everything else in this pack executes; this decides what gets
executed. Run it once a week, on the same day.

## Tamil mode (South Indian Tamil style)

This is the default output style for the pack. Read `~/.claude/instagram/voice.md`
for `Language`, `Script` and `Dialect`. Only `Language: English` switches it off.
If `~/.claude/instagram/tamil-style.md` exists, read it too: it is the full
guide. If it does not, these rules are enough:

- **Spoken Tamil, not bookish Tamil.** `aana`, `appuram`, `irukku`, `romba`,
  never `aanaal`, `mattrum`, `irukkirathu`, `migavum`. A written-Tamil line in a
  spoken script is the first thing a Tamil viewer hears as fake.
- **Tanglish by default** (Tamil in English letters, English nouns kept as
  they are: `Client-ku invoice anuppunga`, `save pannunga`). Use Tamil script
  for on-screen cards and covers when `Script` says `tamil` or `both`.
- **Respectful plural** (`neenga`, `unga`, `pannunga`) unless voice.md says the
  creator uses `nee`, `da`, `di`, `machan`. Never guess a gendered form.
- **Dialect is opt-in** from voice.md (Chennai, Kongu, Madurai, other). With no
  setting, write neutral spoken Tamil. Do not invent slang you are unsure of.
- **Money is `₹`**, Indian grouping, `lakh` and `crore`. Time is IST. Never
  invent a number: `{{your number}}` stays `{{your number}}`.
- **Off limits:** caste, religion, politics, Hindi-imposition jokes, regional
  or accent stereotypes, machine-translated Tamil, song lyrics and film
  dialogue reproduced as content.
- **Say it in the receipt:** which script and register you wrote in, and one
  line on anything you were not sure of (a slang term, a dialect marker, a
  festival date). Tell the creator to read the line out loud before using it.

**For this skill:**

- Times are IST. Do not claim a universal best time. Use the creator's own
  Insights, and mark the plan as a guess if there are none.
- Build the week around the Tamil year where it fits the niche: Pongal (mid
  January), Puthandu (14 April), Aadi Perukku, Ayudha Pooja and Navaratri,
  Deepavali, Karthigai Deepam, Margazhi, wedding and temple-festival season,
  board-exam and result season. Check the dates for the current year with a
  search before putting one in a plan.
- The 10 accounts to engage with are Tamil accounts in the same niche and the
  same city or region where possible. Mix Tamil, Tanglish and English creators
  to match who the creator is actually trying to reach.

## Input

If `~/.claude/instagram/voice.md`, `swipe.md` and `log.md` exist, read them.
The swipe file is the user's own evidence from `/ig-viral` about which formulas
are landing in their niche right now, and it outranks anything in this file.
The log stops the plan repeating a theme from the last fortnight.

If they do not exist, ask for four things and write them down:

1. What the user sells, and to whom.
2. The three or four themes they want to be known for.
3. What actually happened this week: a client call, a number, a mistake, a
   thing they built, an argument they had. This is where posts come from.
4. Ten accounts worth being visible to.

## Where the topics come from

If `~/.claude/instagram/topics.md` exists (written by `/ig-topics`), build the
week from its top problems, not from invention: the creator's content topic is
the solution to a problem people actually described. If it does not exist and
the week has no clear topics, run `/ig-topics` first. Rotate story shapes across
the week (`/ig-storyline`): never the same shape three posts in a row.

## What to post

Four to five posts a week, and at least three of them Reels. Reels are the only
format on Instagram that reliably reaches people who do not follow the account.
Carousels go deep with the people who already do. Stories are daily and are
planned separately.

Mix across the week, never two of the same type back to back:

| type | share | job |
| --- | --- | --- |
| **Proof** | 1 per week | something that happened, with a number. Reel. |
| **Teach** | 1 to 2 per week | one thing the viewer can do today. Reel or carousel. |
| **Opinion** | 1 per week | a position that could lose you followers. Reel. |
| **Story** | 1 per fortnight | a scene with a cost. Reel. |
| **Offer** | 1 per fortnight | what you sell, said plainly, no apology. Carousel or stories. |

For each slot give: the theme, the specific angle from what actually happened
this week, the format, and the hook formula number from `ig-reel/hooks.json`.
Not a topic, an angle. "AI" is not a plan. "The proposal we lost because the
draft had an em dash in it" is a Reel.

## When to post

Post when the user's audience is awake and not at work. For most consumer
audiences that is early evening local time; for a business audience, early
morning.

But say this plainly: **the hour matters far less than the first two seconds.**
Instagram will keep showing a Reel for days if it performs, and will bury a
well-timed one that does not. If the user is optimising posting times before
their hooks work, they are polishing the wrong thing, and you should say so.

Anchor times to the audience's timezone, not the user's, if those differ.

## The engagement round, which is not optional

20 minutes a day, before posting, not after. Build a list of 10:

- **5 reach** - accounts with an audience the user wants, where a good comment
  gets seen. Comment early, before the thread is 200 deep.
- **3 peers** - same size, same field. This is the group that reciprocates.
- **2 buyers** - people who could actually buy. Comment for weeks before any
  DM, and never pitch in a comment.

Hand the list to `/ig-comment`.

## Output

```
WEEK OF SEP 15

MON  engage only  (20 min, list below)
TUE  7:30pm  REEL      PROOF    #5  Time Collapse   - 5hr proposal to 20 min
WED  stories only + engage
THU  7:00pm  CAROUSEL  TEACH    Job B caption       - the 4-slide clause breakdown
FRI  7:30pm  REEL      OPINION  #2  Negative Command - stop doing discovery calls
SAT  -
SUN  6:00pm  REEL      STORY    #21 Mid-Sentence    - the refund email

STORIES  every day, 3 to 5 frames, question box on Thursday.

ENGAGE  (5 reach / 3 peers / 2 buyers)
  ...

Say "write Tuesday" and I will draft it.
```

Write the plan to `~/.claude/instagram/plan.md` so the other skills can read
it. Nothing is scheduled or posted anywhere. This is a plan and the user runs
it.
