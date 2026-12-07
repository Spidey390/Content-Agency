---
name: ig-repurpose
description: >-
  Turn one long asset - a YouTube video, podcast, livestream, newsletter, blog
  post or client call - into a week of reels and carousels. Use when the user
  says "repurpose this", "turn this into reels", "I have a video/podcast/
  transcript", "cut this up", or pastes something long and wants it on
  Instagram.
---

# ig-repurpose

One good long asset contains four to six posts. Most people extract one and
throw the rest away.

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

- Repurposing across languages is not translating. A Tanglish reel becomes a
  Tamil-script carousel by rewriting, not converting. Change the register to
  suit the surface: spoken for reels and stories, tighter for carousels.
- An English source becomes Tamil by re-saying it, with `₹`, Indian examples and
  local references swapped in, not by word-for-word translation.
- Say which language each output is in.

## Input

A transcript, an article, a newsletter, a script, a call summary, a livestream.
If the user gives a URL and this session has a transcript tool, use it;
otherwise ask them to paste. Read the whole thing before extracting anything.

If the source is a video the user owns, ask for the file too. A Reel built on
their own footage beats one built on their own words read again.

When the source is a story, extract its Before and After and its shape first
(`/ig-storyline`), and let each output format carry a different part of the same
spine. When the source states facts, check them against `/ig-research` output
if it exists.

## Extract, do not summarise

A summary of a video is not a Reel. Nobody wants the summary. Go through the
asset and pull out the things that stand alone:

| pull | what it is |
| --- | --- |
| **Claims** | every sentence that would start an argument |
| **Numbers** | every figure, cost, duration, percentage |
| **Stories** | every moment with a person, a scene and a cost |
| **Mechanisms** | every "the way this actually works is..." |
| **Mistakes** | every admission of something that went wrong |
| **Lines** | every sentence already quotable as-is |

List what you found, with counts, before writing anything. If the asset yields
fewer than four items, it is thin, and four posts squeezed out of it will be
thin too. Say that.

## Then pick the format per extract

Not everything is a Reel.

- **Claim, mistake, story** to a Reel. They need a voice and a face.
- **Mechanism, numbered list** to a carousel. They need to be re-read.
- **A quotable line** to a story frame, not a post.

## Then build the week

Each extract becomes one post and each post stands completely on its own. The
viewer has not seen the source and never will. Never write "as I said in my
latest video". The post is the thing.

Assign a hook formula from `ig-reel/hooks.json` to each and vary them. Five
posts from one source with the same hook shape reads as a content mill, because
it is one.

If the source is the user's own video, **use the actual footage**. The clip
where they said the thing, with the real reaction in it, beats a re-record
every time. Cut on the sentence, not on the breath.

Order across the week so the strongest claim goes first, the story lands
midweek, and the mechanism goes last, when the people who liked the earlier
ones are watching for it.

## Output

```
SOURCE: "Why we killed discovery calls" (42 min podcast, 8,900 words)

FOUND  5 claims, 9 numbers, 3 stories, 4 mechanisms, 2 mistakes, 7 quotable lines

WEEK
TUE  REEL      #2  Negative Command  Stop running discovery calls
                                     use the 14:20 clip, he laughs at the end
WED  CAROUSEL  Job B caption         The 4-question form that replaced the call
FRI  REEL      #21 Mid-Sentence      "...and he asked for a refund nine days later"
SUN  REEL      #5  Time Collapse     Six hours a week back, one deleted link

Say "write Tuesday" and I will draft it.
```

Then draft on request, one at a time, each through `/ig-reel` and `/ig-human`.
Do not dump four finished scripts at once. They will all sound the same and the
user will shoot none of them.
