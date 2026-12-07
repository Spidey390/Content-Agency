---
name: ig-caption
description: >-
  Write the Instagram caption - the line that survives the "... more" cut, the
  body, the single ask, the search terms and the three hashtags - and lint it
  before it goes out. Use when the user says "write the caption", "caption this",
  "what do I put in the description", has a reel or a carousel ready and needs
  the text, or asks about hashtags.
---

# ig-caption

One tool lives in this folder and it runs:

```bash
python3 caption.py caption.txt
python3 caption.py caption.txt --keywords "client proposals,agency pricing"
```

It prints the caption the way the feed prints it: the first 125 characters in a
box, everything else behind the tap. Read that box before you read anything
else you wrote.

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

- Search is bilingual. Put the search phrase once in Tanglish and once in Tamil
  script inside normal sentences (`business tips`, `பிசினஸ் டிப்ஸ்`), then pass
  both to `caption.py --keywords`.
- Tamil script runs long. Aim for a first line of 90 to 100 characters, not 125,
  and read the box before the cut.
- Keyword CTA in Latin capitals, one word, no switching keyboards:
  `PLAN nu comment pannunga, DM-la anuppuren.` Say it in the video too.
- Hashtags: up to five. One Tamil topic tag, one English niche tag, one city or
  region tag at most. They are labels, not reach.
- `caption.py` counts Tanglish and Tamil-script asks (`save pannunga`,
  `DM pannunga`, `GUIDE ன்னு கமெண்ட் பண்ணுங்க`), so the one-ask check works.

## First, decide which job this caption has

This is the decision that ruins captions when it is skipped.

**Job A: the video already hooked them.** A Reel carries its own hook in the
first two seconds, spoken and on screen. The caption is not a second hook and
competing with the video is how you lose both. Its job is the ask, the context
that makes the ask make sense, and the words people search.

**Job B: the caption is the content.** A photo, a single image, a carousel
cover that opens a loop. Here line one is the hook and it works exactly like a
Reel hook: concrete, short, and cut off at a cliff rather than mid-clause.

Ask which one you are writing. If the user has a Reel with a strong hook,
write A and say why.

**Job B captions are stories in miniature.** If the caption is the content, shape
it: one named person, one detail, one change (`/ig-storyline`). "My friend Ravi
quoted 8,000 for a logo, then did six weeks of revisions" is a caption. "Freelancers
charge too little" is a slogan. Feelings get replaced with things you can see.
Facts in the caption come from `/ig-research`, never from memory.

## The shape

```
Line 1      125 characters of visible space. Job A: the ask, plainly.
            Job B: the hook.
            Never a greeting, never a hashtag, never an emoji as the first
            character.
Body        short paragraphs, one line of white space between each. Two to six
            of them. This is where the search terms live.
The ask     one. Comment a keyword, save it, or DM. One.
Hashtags    up to five, on their own line at the bottom, or none.
```

Limit is 2,200 characters and almost nothing needs 2,200. A caption that earns
the tap and then delivers 600 characters beats one that delivers 1,800.

## Hashtags, honestly

Hashtags are not a reach lever any more, and the platform has now said so with
a product change. **Instagram capped hashtags at five per post on 18 December
2025**, down from thirty, telling creators that "using fewer (up to 5) more
targeted hashtags, rather than many generic ones" performs better. Adam Mosseri
had already said in February 2025 that hashtags do not work to increase reach
and are a label, not a distribution lever.

So: up to five, specific, as topic labels. If the user has a block of twenty
saved in their notes app, that block is now dead weight and the linter will
fail it.

`#viral`, `#fyp`, `#explorepage`, `#foryou` describe nothing. Cut them.

## Search terms matter more than hashtags now

Instagram search reads the caption text. So the phrase the user wants to be
found for goes in the caption as a phrase a human would type, in a sentence
that reads normally. "Client proposals" as words in line three, not
"#clientproposals" in a block at the bottom.

Ask for two or three of those terms, then pass them to the linter:

```bash
python3 caption.py draft.txt --keywords "client proposals,agency pricing"
```

## Rules

- **No link in the caption.** Captions are not clickable. A URL in the body is
  dead text that says "I do not use this platform". Bio or DM.
- **One ask.** Two asks is the same as none. `caption.py` counts them.
- **The keyword ask needs a keyword people can type.** One word, no spaces, no
  emoji, and say it out loud in the video too. `Comment CONTRACT` works.
  `Comment "the contract guide"` does not.
- **Write the first comment separately** if there is a link. Say so in the
  receipt.
- **Emoji as punctuation, not decoration.** The linter flags anything over
  4 per 100 characters.
- **Alt text is worth 20 seconds.** For carousels and photos, write it. It is
  read by screen readers and by Instagram.

## The loop

1. Decide Job A or Job B and say which.
2. Draft it.
3. Run `/ig-human` on it. Captions are short, so slop is louder here than
   anywhere else in the pack.
4. Run `caption.py` with the user's search terms. Fix every FAIL. Decide on
   every WARN out loud rather than silently.
5. Print the copy-ready block, then the receipt:

```
CAPTION READY
job:        A - the reel carries the hook
visible:    118 of 125 characters used before the cut
ask:        one, comment CONTRACT
hashtags:   3
search:     "client proposals" in line 3, "agency pricing" in line 5
linter:     READY
```

Nothing is posted. The user pastes it.
