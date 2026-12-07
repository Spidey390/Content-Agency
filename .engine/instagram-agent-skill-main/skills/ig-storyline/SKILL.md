---
name: ig-storyline
description: >-
  Turn a topic into a story before it becomes a script - Change, Shape, Spine,
  Show - using the Before/After blanks, the eight story shapes, the Pixar
  seven-blank spine and "one person, one detail". Use when the user says "make
  this a story", "my reel feels like a list", "which story shape", "storytelling",
  "why did this video not work", or before writing any Reel, carousel or story
  that is more than a single tip.
---

# ig-storyline

Most posts that fail are lists, not stories. A list starts nowhere and ends
nowhere. This skill puts the user's raw information into a shape before
`/ig-reel`, `/ig-carousel` or `/ig-story` writes a word.

Method: "Storytelling for Content Creators" by @sreevignesh05. The stories
used as examples are the ones in that guide.

One tool lives in this folder and it runs:

```bash
python3 spine.py script.txt --before "..." --after "..." --shape "Man in Hole"
python3 spine.py script.txt --pixar          # script written in the 7 blanks
```

It reads English, Tanglish and Tamil script.

## Tamil mode (South Indian Tamil style)

Read `~/.claude/instagram/voice.md` for `Language`, `Script` and `Dialect`, and
`~/.claude/instagram/tamil-style.md` if it exists. Write the story in spoken
Tamil, Tanglish by default: respectful plural, `₹`, English nouns kept, no
bookish Tamil. The shapes below are language-free. The Tamil films used as
examples are the ones in the source guide, so a Tamil creator can see the
shape in a film they have already watched. Never reproduce film dialogue or
lyrics; the shape is the point, not the script.

## The master formula

```
CHANGE  ->  SHAPE  ->  SPINE  ->  SHOW
```

Steps 1 to 3 build the story. Step 4 decides whether it lands. Run every script
through all four, in order.

### 1. CHANGE: Before and After

A story is when something starts in one place and ends in a different place.
Information is raw clay; a story is the mould.

1. Write the BEFORE in one line. Exact.
2. Write the AFTER in one line. Exact.
3. Check they are different. If both say the same thing, stop. There is no story.
4. Write the ONE thing that caused the change. One, not five.
5. Say it in that order: Before, the one thing, After.

Weak against strong:

| weak | strong |
| --- | --- |
| "I was struggling a lot." / `Romba kashtapattein.` | "I had 40 followers after 6 months." / `6 maasam aachu, 40 followers dhan.` |
| "Things got better." | "I crossed 10,000 in 9 weeks." |
| "I changed many things." | "I stopped using intros." |

If the user cannot fill both blanks in three minutes, the topic is not ready.
Say so. Do not write around the hole, and never invent the number.

### 2. SHAPE: pick one of eight, never two

A story shape is a line on a graph: time left to right, good things at the top,
bad at the bottom. Kurt Vonnegut proposed that stories have a few simple
shapes. The source guide cites a 2016 University of Vermont analysis of 1,327
books that found a small set of shapes by three different methods. Treat it as
a useful tool, not a law.

| # | shape | the line | use it to | film in the guide |
| --- | --- | --- | --- | --- |
| 1 | Man in Hole | fine, big problem, climb out, better than before | teach a fix. The safest one to start with | Papanasam |
| 2 | Boy Meets Girl | find it, lose it, fight, get it back | something good you lost and got back (a job, a habit, a client) | Alaipayuthey |
| 3 | From Bad to Worse | bad, worse, worse again, no rescue | warn people away from a mistake. Ends low: rare, and the lesson goes after the story | Visaranai |
| 4 | Which Way Is Up? | good news, bad news, good news, bad news | a messy topic where the honest answer is "it depends". Hardest to land | Vikram Vedha |
| 5 | Creation Story | zero, add one piece, add one, add one, built | how I built it, step by step. Each step adds exactly one new thing | Baahubali: The Beginning |
| 6 | Old Testament | climb, peak, one big fall, stays down | how a win got destroyed. Ends low. No happy ending, or it becomes shape 7 | Nayakan |
| 7 | New Testament | climb, crash, rise higher than the old peak | the comeback. Be honest about the crash | Sarpatta Parambarai |
| 8 | Cinderella | start at the very bottom, small wins, crash, huge win | the full journey from zero. Save it for the story people keep asking for | Soorarai Pottru |

Picking by goal:

| if you want to | shape |
| --- | --- |
| teach a fix | 1 Man in Hole |
| tell about something lost and got back | 2 Boy Meets Girl |
| warn people away from a mistake | 3 From Bad to Worse |
| talk about a messy topic honestly | 4 Which Way Is Up? |
| show how you built something | 5 Creation Story |
| show how a win got destroyed | 6 Old Testament |
| tell your comeback | 7 New Testament |
| tell your full journey from zero | 8 Cinderella |

Rules that matter:

- **One shape per video.** Mixing two is the most common mistake and the viewer
  feels lost without knowing why.
- **Do not skip the fall.** No fall, no climb.
- **Do not rush the bad part.** The deeper the fall, the bigger the climb feels.
- **7 versus 8:** New Testament starts from normal life. Cinderella starts from
  rock bottom. If the starting point is already low, it is a Cinderella.
- **Unless it is a warning, end above where you began.** Six of the eight
  shapes do.
- **Newcomers:** Man in Hole first. Ten videos with it. Then 7 and 8. Leave
  3, 4 and 6 for later.
- **Do not spend a big shape on a small topic.** Small stories build the skill.

Write the shape's name at the top of the script. `spine.py --shape` checks it.

### 3. SPINE: every line causes the next

The Pixar story spine (Kenn Adams, 1991, later used in Pixar story workshops):
seven blanks, filled in order.

```
1. Once upon a time...        who, and where
2. Every day...               the normal routine
3. Until one day...           what broke the routine
4. Because of that...         what happened next
5. Because of that...         and what that caused
6. Until finally...           the result
7. And ever since then...     the new normal, or the lesson
```

The magic is "because of that":

- "And then" is a diary. *I posted a reel. And then I made tea. And then I slept.*
- "Because of that" is a story. *I posted a reel. Because of that nobody watched.
  Because of that I checked the numbers.*

The test, on any script: put "because of that" between every two lines. Where
only "and then" fits, that line is weak. Cut it, or connect it to the line above.

Tanglish spine words: `adhunaala`, `adhaan`, `ana` / `aana`, `kadaisila`,
`ippo`. Tanglish "and then" words that mean you are writing a diary: `appuram`,
`aprom`, `adhukku appuram`.

`spine.py` counts the lines that carry a cause or a turn and flags lines that
open with "and then" / `appuram`. It cannot tell if a cause is real. You can.

### 4. SHOW: one person, one detail

Do not announce the feeling. Give the thing that makes people feel it. People
believe what they work out; they argue with what you announce. The source guide
cites Green and Brock (2000): the more absorbed someone is in a story, the
fewer holes they poke in it.

| telling | showing |
| --- | --- |
| He was nervous. | He checked three times if his phone was still in his pocket. |
| She was poor. | She counted the coins twice before buying one bun. |
| Freelancers charge too little. | My friend Ravi quoted 8,000 for a logo, then did revisions for six weeks. |
| The app is really fast. | It opened before my thumb left the screen. |

**One person. One detail.** A name (even if the name is you) and a number, an
object or a time. Nobody can picture "many people". Everybody can picture Ravi
and ₹8,000.

Open the script, circle every feeling word (`kashtam`, `santhosham`,
`semma`, `nervous`, `amazing`, `difficult`), replace each with a thing you can
see, read it again. `spine.py` lists them with line numbers.

## If a video did not work, check in this order

| check | if this is the problem |
| --- | --- |
| 1. Was there a change? | You made a list, not a story. By far the most common failure |
| 2. Was the shape clear? | You mixed two shapes and the viewer got lost |
| 3. Did each line cause the next? | "And then" beats. It felt flat |
| 4. Could they picture it? | Too many feeling words, not enough real things |

Always start at 1. Nine times out of ten the problem is not the editing, the
camera or the voice.

## The loop

1. Ask for the topic. If the user has no number for either blank, ask for it
   in one batched question. Do not invent it.
2. Fill both blanks. Run the one-line test: `Starts at ____. Ends at ____.`
3. Pick the shape by goal. If they have used the same shape in their last three
   posts (read `~/.claude/instagram/log.md`), suggest a different one. Most
   creators use one shape again and again and the page starts feeling the same.
4. Fill the seven Pixar blanks.
5. Write the script, with one named person and one concrete detail in it.
6. Run `python3 spine.py script.txt --before ... --after ... --shape ...`.
   Fix in order, CHANGE first. A failed CHANGE makes every later score
   meaningless.
7. Hand the script to `/ig-reel` (hook and timing), `/ig-carousel` or
   `/ig-story`, then `/ig-human`.
8. Print the receipt:

```
STORYLINE READY
change:     40 followers after 6 months  ->  10,000 in 9 weeks
shape:      1 Man in Hole (teach a fix). Last 3 posts: 7, 7, 3
spine:      7 blanks filled, 1 "and then" line cut
show:       1 person (Ravi), 3 numbers, 0 feeling words
checker:    READY

Next: /ig-reel to write the hook on this.
```

Nothing is posted.

## Seven days, if the user wants a practice routine

| day | do | you have |
| --- | --- | --- |
| 1 | Write 10 Before/After lines | 20 raw blanks, no scripts yet |
| 2 | Write one topic in 3 different shapes | a feel for which shape fits |
| 3 | Fill the 7 Pixar blanks for the best one | a full skeleton |
| 4 | Put "because of that" between every line | weak lines found and deleted |
| 5 | Replace every feeling word with a real thing | a script people can picture |
| 6 | Read it aloud once, cut what you stumble on | a script that sounds like you |
| 7 | Post it, then go back to day 1 with a new topic | one story published, and a system |

Do not skip day 1. The blanks are the skill. The script is the output.

## Rules

- **Never invent** the numbers, the person or the outcome. `{{your number}}`.
- **One shape per video.**
- **State the limit:** `spine.py` is four heuristics. It cannot tell you the
  story is good.
