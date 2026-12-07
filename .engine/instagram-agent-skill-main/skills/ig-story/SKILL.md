---
name: ig-story
description: >-
  Write the day's Instagram Stories - the frame-by-frame sequence, which
  stickers to use where, and the one that moves people into the DMs. Use when
  the user says "stories", "what do I post on my story", "story sequence",
  "poll idea", "I have nothing to story about", or wants to sell something
  without making a post about it.
---

# ig-story

Stories are not a smaller feed. The feed is how strangers find you. Stories are
how the people who already follow you decide whether you are a person worth
buying from, and they are the only surface on Instagram where a tap turns into
a conversation in one move.

Nobody outside your followers sees these, so the job is completely different:
depth, not reach.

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

- Stories are the most casual surface: Tanglish, short, warm. Polls and
  question stickers are asked in the language the audience answers in
  (`Idhu pudhusa? Aama / Illa`).
- Use festivals and the Tamil calendar for story ideas where they fit the niche
  (Pongal, Puthandu, Deepavali, Margazhi, exam season). Do not invent dates.
- The DM funnel opens with `Vanakkam`, because a DM is a person. The first line
  after it is the reason you are writing.

**For a story sequence that tells a story** (not a poll or a behind-the-scenes),
run `/ig-storyline` first. Three to seven frames map well onto the Pixar blanks:
every frame causes the next, and the last frame lands the change. A sequence of
unrelated frames is a list.

## The daily shape

Three to seven frames a day. Beyond about seven, the tap-forward rate climbs
and the last frames play to nobody, which is exactly where people put the ask.

```
1       THE OPEN     something happening today, with a face or a hand in it.
2-3     THE MIDDLE   the actual content: the process, the result, the mistake.
4       THE ASK      one sticker. Poll, question box, quiz or link.
5       THE CLOSE    the answer, the outcome, or tomorrow's setup.
```

Put the ask at frame 4, not frame 7. Completion drops with every tap and the
ask should be seen by the people who are still there.

## The stickers, and what each is actually for

| sticker | job | use when |
| --- | --- | --- |
| **Poll** | the cheapest tap there is | you want volume of response, not information |
| **Question box** | harvesting the exact words people use | you need content ideas or objections, verbatim |
| **Quiz** | teaching by letting them be wrong | there is a common misconception in the niche |
| **Slider** | vibe check | nothing important. Fun, low value |
| **Link** | the only clickable surface besides the bio | there is somewhere real to go |
| **Countdown** | a deadline people can subscribe to | a launch, a live, a close date |
| **Add yours** | reach beyond your followers, occasionally | the prompt is one anyone in the niche can answer |

The question box is the most undervalued one in the list. Every answer is a
caption, a Reel hook or a DM opener written in the audience's own words. Feed
them to `/ig-reel` as formula #16.

## Rules

- **A face or a hand in the first frame.** Text on a coloured background gets
  tapped through, and the first frame decides whether the rest get watched.
- **One idea per frame.** Reading a paragraph on a story is not a thing anyone
  does.
- **Keep text inside the middle.** On 1080x1920, nothing above y=250 or below
  y=1600. The profile row sits on top and the reply bar sits underneath.
- **Talk to one person.** "You" singular. Stories are the closest thing to a
  DM that is not one.
- **Do not repost your own feed post to stories with no comment.** It is the
  single most ignored frame on the platform. If you are pointing at a post, say
  what happened in the comments and why it is worth going back for.
- **Sell on stories, not in posts.** Three frames of context, one frame of
  offer, one frame of proof. That sequence sells more than a feed post about
  the same thing and costs you no reach.

## The DM funnel, done honestly

The sequence that works: a story that names a problem, a question box or a poll
that lets people say "that's me", and then a reply to each person who answered.
The conversation starts because they spoke first.

Automated keyword DM replies are a real, supported feature for professional
accounts, through Instagram's own tools and approved partners. Bulk DMing
people who did not interact is not, and it is what gets accounts restricted.
The rule is simple: **they act first, then you reply.**

## Output

The frames in order, each with what is on screen, what is said, and which
sticker, plus what to do with the answers:

```
STORIES  ·  Tuesday  ·  5 frames

1  [selfie, walking]      "Third refund request this year. Same reason."
2  [screen recording]     the clause, highlighted
3  [talking]              "Approval is a feeling. Delivery is a date."
4  [poll]                 "Have you been burned by a late approval?"  Yes / Not yet
5  [text on photo]        "Reply and I will send you the clause."

After: everyone who votes Yes gets a reply. That is the whole funnel.
```

Nothing is posted. The user posts it.
