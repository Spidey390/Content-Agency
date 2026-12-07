# hook-frameworks.md

The four channels of a hook, from "The 4 Hooks" by @sreevignesh05. Read this
next to `hooks.json`. The 26 formulas are the sentence shapes. These are the
reasons they stop a thumb, plus what to do with the picture, the sound and the
music in the same two seconds.

A hook wins the moment on four channels at once: what people **hear**, **see**,
**read** and **feel**.

| part | channel | what it is |
| --- | --- | --- |
| 1 | Verbal | 5 psychology frameworks, what you say in the first 3 to 5 seconds |
| 2 | Visual | the first frame and the edit |
| 3 | Sound | SFX for the hook moment only |
| 4 | Music | scored by emotion |

**On the number.** The guide says viewers decide in about 1.3 seconds whether to
keep watching. It also says that figure comes from industry and creator
retention reports, not academic studies. Use it as a reason to be fast, not as a
measured constant. The research behind the five frameworks themselves is real
and cited below.

## Part 1: five verbal frameworks

Pick **one** per Reel. Each formula in `hooks.json` has a `psychology` field
saying which of these it sits on. `hookscore.py` prints which one a hook leans
on, so you can see when you keep using the same lever.

### 1. Curiosity Gap
*Information gap theory, Loewenstein, 1994.*
Open a gap between what they know and what they want to know. Tease the answer,
do not give it yet. The brain feels the gap like an itch.

```
Daily gym ponalum weight kuraiyalaya? Adhuku real reason un workout illa, vera onnu dhan.
Salary vandha udaney gaali aayidudhaa? Adhuku oru main reason iruku, adhu un spending illave illa.
Costly cream pottum face la tan polaya? Neenga miss panra oru step dhan real problem, cream illa.
```

### 2. Open Loop
*Zeigarnik effect, Bluma Zeigarnik, 1920s.*
Start a story or a promise at the front, close it only at the end. Unfinished
things pull the mind back until they close. This is why cliffhangers work.

```
Naan ore product ah rendu vidhama promote panninen. Onnu flop aachu, innonu 1 lakh sales pannichu. Difference enna nu kadaisila sollren.
Naan rendu vaati exam la fail aanen. Moonavadhu time oru chinna habit dhan na pass panna help pannuchu, kelunga.
Stock market la naan oru lesson kaththukiten, adhu enaku 50,000 save pannichu. Enna lesson nu video kadaisila sollren.
```

An open loop is a promise. Pay it off before the end or the retention you
bought is handed back, and say the payoff out loud in the last beat.

### 3. Loss Aversion
*Prospect theory, Kahneman and Tversky, 1979.*
Frame it around a mistake to avoid or something they might lose. The pain of
losing is commonly put at about twice the pleasure of gaining, so "don't do
this" hits harder than "do this".

```
Veedu vaangardhuku munnadi indha oru thappu pannina, lakhs kanakku loss aagidum.
Client kitta indha onna sollama irundheenga na, deserve panra panatha vida romba kammi ah dhan vaanguveenga.
Car la indha chinna sound ah ignore pannina, aprom engine repair ku lakhs kanakku selavu aagidum.
```

Do not use a loss you cannot back up. A fake cost is heard at once. If the claim
is about money, health or law, run `/ig-research` first.

### 4. Direct Callout
*Self-reference effect, Rogers, Kuiper and Kirker, 1977.*
Speak straight to "you" and name the exact person who should be watching. People
give first claim on their attention to anything linked to themselves.

```
English pesanum nu asa patta, ana innum confident a pesa mudiyalaya? Indha video unna kaagaveye dhan.
Coding kaththukiteenga, ana interview coding round la stuck aagureengala? IT beginners, idha kelunga.
Solo trip poganum nu aasai, ana bayamum budget um thadukkudhaa? First time solo travellers, idha paarunga.
```

### 5. Pattern Interrupt and Surprise
*Orienting response, Sokolov, 1963; expectancy violation, Schultz.*
Open with something unexpected, contrarian, or a bit shocking that breaks the
scrolling habit. The brain turns toward the novel even when we did not plan to
pay attention.

```
Kaalaila 5 manikku ezhundhradhu ellame waste. Naan apdi panni time ah dhan waste panninen. Edhu real a work aagum nu sollren.
Daily post pannradha niruthunga. Adhu dhan un account ah valara vidaama pannudhu.
Daily thanni oothuradhu un sediya kolludhu. Jaasti thanni venaam.
```

### How the guide's hooks relate to `hookscore.py`

The guide's verbal hooks run 3 to 5 seconds, two sentences: **a line that opens
the gap, then a line that teases the answer.** `hookscore.py` scores the first
line, which is the part that has to land in about two seconds. So split them:

```
line 1 (scored):   Daily gym ponalum weight kuraiyalaya?
line 2 (tease):    Adhuku real reason un workout illa, vera onnu dhan.
```

Score line 1. Put line 2 in beat 2 of the beat sheet. A long two-sentence hook
scored as one line will read "too long" and that is the right feedback: the
thumb has moved by the second sentence.

## Part 2: nine visual hook techniques

The first frame and the edit. Use **one or two**, not all.

1. **Motion in the first frame.** Fast zoom, quick pan, camera shake, you
   walking into frame. Small sudden movement cuts through the feed.
2. **Snap transition.** An instant change of outfit, location or on-screen text
   in the first second.
3. **Zoom punch-in and reveal.** Zoom fast into a face or a point, cut out to
   reveal something.
4. **Split screen.** Problem versus solution, before versus after, two things
   at once.
5. **Flash or light transition.** A burst of brightness or fade to white between
   the first shots resets attention.
6. **Animated text pop.** Big words appearing one by one, bouncing or scaling,
   a small sound on each.
7. **Bold on-screen text in frame one.** Large, high contrast, **4 to 7 words**,
   for muted viewers. (The pack's on-screen rule is six words or fewer: keep it
   at six.)
8. **"Ugly" or unexpected first frame.** A raw, odd or unpolished frame can beat
   a clean one: a close-up of a weird object, a bold expression, someone
   running at the camera.
9. **"Wait for it" overlay.** A small text or progress bar that promises a
   payoff. A visual open loop.

**One caution.** Do not overdo effects. If viewers notice the transition instead
of the message, you have gone too far.

For Tamil on-screen text, set the hook card in Tamil script when the audience
reads Tamil first, and check the font renders real Tamil glyphs (see
`/ig-carousel`).

## Part 3: sound effects, for the hook moment only

A sudden sound, or a sudden silence where music was expected, works as an audio
pattern interrupt.

| feeling | effect |
| --- | --- |
| curiosity or tension | soft riser or whoosh, a ticking clock, or a 1 second drop to silence |
| reveal or big point | a deep boom or bass hit exactly when the hook line lands |
| energy or fast start | a quick pop, ding or swoosh on the first cut |

Funny options, for relatable or bold hooks: a slide whistle, kazoo or squeaky
honk on a silly first frame; a record scratch right after a surprising line; a
sad trombone or sad violin when you mention a fail; a cartoon boing or pop on a
funny expression; an air horn or deep meme boom on a bold contrarian opener.

Use only sounds the user has the right to use. Instagram's own audio library and
the creator's own recordings are safe. Do not name a copyrighted clip.

## Part 4: music, scored by emotion

Match the music energy to the message: fast beats for motivation, calm for
teaching. Keep the volume low under the voice.

```
Major key + fast tempo   =  happy and energetic
Minor key + slow tempo   =  serious and emotional
A building riser track   =  anticipation
```

For the hook moment: start with music that matches the emotion of the opening
line. If the hook is a serious or shocking statement, **drop the music to near
silence for 1 to 2 seconds when the line lands**, because the pause makes it hit
harder. Then bring the music up as you move into the main content.

## Sources, as cited in the guide

1. Loewenstein, G. (1994). The Psychology of Curiosity: A Review and Reinterpretation. *Psychological Bulletin.*
2. Zeigarnik, B. (1927). On Finished and Unfinished Tasks.
3. Kahneman, D., and Tversky, A. (1979). Prospect Theory: An Analysis of Decision under Risk. *Econometrica.*
4. Rogers, T. B., Kuiper, N. A., and Kirker, W. S. (1977). Self-Reference and the Encoding of Personal Information. *Journal of Personality and Social Psychology.*
5. Sokolov, E. N. (1963). Perception and the Conditioned Reflex (the orienting response), with later dopamine and surprise research by Wolfram Schultz.
