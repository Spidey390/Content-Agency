# tamil-style.md

The South Indian Tamil layer for the whole pack. Copy this next to your voice
profile:

```bash
cp templates/tamil-style.md ~/.claude/instagram/tamil-style.md
```

Every skill reads it after `voice.md`. If `voice.md` says `Language: English`,
the skills ignore this file. If it says anything Tamil, or says nothing, this
file is the default.

The goal is simple: the output should sound like a Tamilian talking to another
Tamilian on their phone, not like an English script run through a translator.
Say it out loud. If you would never say it to a friend, it is a retake.

---

## 1. Pick the script and the register

**Script (set once in voice.md, default is Tanglish):**

| mode | what it looks like | use it for |
| --- | --- | --- |
| `tanglish` (default) | Tamil in English letters, English words as they are: `Proposal ezhudha 5 mani neram aagum` | spoken scripts, captions, DMs, replies. Easiest to read off a phone and to type back |
| `tamil` | Tamil script with English words left in Latin: `Proposal எழுத 5 மணி நேரம் ஆகும்` | on-screen text cards, carousel covers, bios, a Tamil-first audience |
| `both` | Tanglish script for the creator to read, Tamil script for the on-screen cards | reels and carousels where the card is read before it is heard |

**Register: always spoken Tamil (பேச்சுத் தமிழ்), never literary (எழுத்துத் தமிழ்).**

| say this (spoken) | not this (bookish) |
| --- | --- |
| aana / ஆனா | aanaal / ஆனால் |
| adhunaala, adhaan / அதனால, அதான் | ennave / எனவே |
| appuram / அப்புறம் | mattrum / மற்றும் |
| enna pannalam / என்ன பண்ணலாம் | enna seyyalaam / என்ன செய்யலாம் |
| illa / இல்ல | illai / இல்லை |
| romba / ரொம்ப | migavum / மிகவும் |
| idhu, adhu, indha, andha | ivvaaru, avvaaru |
| irukku / இருக்கு | irukkirathu / இருக்கிறது |

Written Tamil in a spoken script is the single most common way a Tamil draft
fails. A viewer hears it as a news reader and scrolls.

**Address the viewer:**

- Default is the respectful plural: `neenga`, `ungalukku`, `unga`, `pannunga`.
  Strangers are an audience, not your friends yet.
- `nee`, `unakku`, `pannu`, `da`, `di`, `machan`, `bro` only if voice.md says
  the creator talks that way. Never assume. `da` and `di` are gendered and
  read as rude from the wrong person to the wrong viewer.
- Plural "guys": `makkale`, `nanbargale`, `friends`. Never open with it.
  `Vanakkam makkale` as an opener is a greeting, and greetings are cut.
- Elders and strangers in DMs: `sir`, `madam`, `anna`, `akka`, by who they
  actually are. Ask or read the profile. Do not guess a relationship.

## 2. Code-switching, the way real Tamil creators do it

Tamil Instagram is bilingual by default. The pattern is stable:

- **English nouns** for anything technical, business, urban or new: reel, client,
  invoice, GST, EMI, interview, resume, portfolio, saved, link, bio, follow.
- **Tamil grammar around them:** postpositions, verb endings, connectors.
  `Client-ku invoice anuppunga`, `Reel-la hook strong-a irukkanum`.
- **English noun + Tamil verb:** `save pannunga`, `plan pannunga`,
  `try pannunga`, `share pannunga`, `comment pannunga`.
- Hyphen the Tamil suffix to the English noun, the way people type it: `bio-la`,
  `reel-ku`, `client-oda`, `phone-la`.
- Do not "purify". Writing `kaanoli pathivu` for "video post" is wrong in this
  context. Do not over-anglicise either: if the Tamil word is the natural one
  (`romba`, `mudiyum`, `venum`, `sollunga`), keep it.

**Tanglish spelling: pick one and keep it.** There is no standard, and a script
that spells `dhan`, `than` and `thaan` three ways looks careless on a teleprompter.
The house style, taken from the Tanglish hook examples in the creator's
own guide (`skills/ig-reel/hook-frameworks.md`):

| word | write | not |
| --- | --- | --- |
| தான் (emphasis) | `dhan` | than, thaan |
| ஆனா (but) | `ana` or `aana`, one per script | anaa |
| அப்புறம் (then, after) | `aprom` | apuram, apram |
| நான் (I) | `naan` | na, nan |
| கேளுங்க / பாருங்க | `kelunga`, `paarunga` | keelunga, parunga |
| -ஆ (question or "-ly") | `ah` | a (when it could read as a word) |
| quotes ("that X") | `-nu` attached: `enna nu`, `lesson nu` | |
| ஆச்சு / ஆகிடும் | `aachu`, `aagidum` | achu, agidum |

If voice.md has two or three lines the creator wrote, match their spelling
before any table here.

Dialect flavour is **opt-in** from voice.md, never a default costume:

| region | markers, only if the creator uses them |
| --- | --- |
| Chennai | `machan`, `semma`, `mokka`, `gethu`, `bejaar`, `scene`, `vera level` |
| Kongu (Coimbatore, Tiruppur, Erode) | `-nga`, `ennanga`, `pannunga`, `varuveenga`, softer and slower |
| Madurai, Southern | `ya`, `ayya`, `vaanga ya`, `enna ya` |
| Sri Lankan (Jaffna) and diaspora | follow the creator's own samples; do not imitate from memory. Vocabulary and some verb forms differ from Tamil Nadu speech |

If you are unsure whether a phrase is natural in the creator's dialect, use the
neutral spoken form and say so in the receipt. Do not invent slang.

## 3. Numbers, money and time

- Money is `₹`, not `$`: `₹4,200`, `₹18,000`. Indian grouping for large numbers
  when written: `₹1,00,000`. Spoken: `oru lakh`, `ettu lakh`, `oru crore`.
- Both `lakh` and `L`, `crore` and `Cr` are fine on screen. `K` for thousands
  is fine, creators say `10K`.
- Time in IST. A deadline or posting time with no zone is IST.
- **Spoken numbers.** Say them the way people say them, and be consistent inside
  one script. Use the spoken form, not the literary one:

  | digit | spoken (use) | literary (avoid in a spoken script) |
  | --- | --- | --- |
  | 2 | `rendu` / ரெண்டு | `irandu` / இரண்டு |
  | 3 | `moonu` / மூணு | `moondru` / மூன்று |
  | 4 | `naalu` / நாலு | `naangu` / நான்கு |
  | 5 | `anju` / அஞ்சு | `ainthu` / ஐந்து |
  | 9 | `ombadhu` / ஒம்பது | `onbadhu` / ஒன்பது |
  | 5,000 | `anjaayiram` / அஞ்சாயிரம் | `ஐயாயிரம்` in writing only |
  | 8,000 | `ettaayiram` / எட்டாயிரம் | |
  | 18,000 | `pathinettaayiram` / பதினெட்டாயிரம் | |
  | 1,00,000 | `oru lakh` / ஒரு லட்சம் | |
  | half | `arai` / அரை | |

  On screen, digits are almost always better than words: `5 மணி -> 20 நிமிஷம்`.
  In speech, words and digits both work. Never mix spoken and literary forms in
  one line. These spellings are from general knowledge, so have a native speaker
  confirm any you plan to rely on.
- Seconds are `vinaadi` / வினாடி (or `second`), minutes are `nimisham` / நிமிஷம்.
  "Next 40 seconds" is `adutha 40 second`, never `40 நிமிஷம்`.
- Say the number: `5 mani neram` beats `romba neram`. `Romba` (a lot) is not a
  number, same rule as English.
- Never invent a figure. `{{your number}}` stays `{{your number}}`, as before.

## 4. Hooks in Tamil

The 26 formulas still apply, the structure is the same, the words change.
Write the spoken line and the on-screen line separately, as always.

| formula | spoken (Tanglish) | on screen (Tamil script) |
| --- | --- | --- |
| Cost Confession | `Oru clause miss pannadhunaala ₹18,000 poachu.` | `₹18,000 நஷ்டம்` |
| Time Collapse | `Proposal ezhudha 5 mani neram aagum. Ippo 20 nimisham.` | `5 மணி → 20 நிமிஷம்` |
| Nobody Tells You | `Freelancing-la yaarum sollala indha 3 vishayam.` | `யாரும் சொல்லல` |
| Stop Doing | `Reel-la idha pannadheenga. Reach kuraiyum.` | `இத பண்ணாதீங்க` |
| The Steal | `Indha template-a copy pannunga. Naan ₹30,000 sambaadhichen.` | `இத காப்பி பண்ணுங்க` |

`hooks.json` carries all 26 formulas in three renderings: English, Tamil script
(`ta`) and Tanglish (`tanglish`), plus Tamil-script and Tanglish match patterns,
so `/ig-viral` can name a Tamil hook by formula. Pick the rendering that
matches voice.md `Script`.

Hooks that work in Tamil share the English traits: a number early, something to
lose, the payload in the first four words, `neenga` in it somewhere.

Openers that are dead on arrival, same as `hey guys` in English:

- `Vanakkam makkale`, `Hi friends`, `Welcome back to my channel`
- `Indha video-la naan ungalukku solla pora vishayam...` (video preamble)
- `Ungalukku theriyuma?` as a lazy opener with no number after it
- `Follow pannunga, like pannunga, share pannunga` (three asks is no ask)

## 5. Captions, hashtags and search

- **Search is bilingual.** People search in Tamil script and in Tanglish. Put
  the phrase once in each form in the body, inside a normal sentence:
  `business tips` and `பிசினஸ் டிப்ஸ்`. Not as a hashtag block.
- **Up to five hashtags**, as labels: one Tamil-topic tag, one English niche tag,
  one city or region tag (`#Chennai`, `#Coimbatore`, `#Madurai`), at most.
  Same honesty as the English rule: they are labels, not a reach lever.
- **The visible cut is around 125 characters, and Tamil script runs longer per
  idea than English.** Write the first line shorter than you think you need,
  aim for 90 to 100 characters, and read what shows before the cut.
- **Keyword CTAs are typed in Latin capitals,** one word, easy to type on a
  phone keyboard with no switching: `PLAN`, `TEMPLATE`, `GUIDE`. The line around
  it can be Tanglish: `PLAN nu comment pannunga, DM-la anuppuren.` Say the
  keyword out loud in the video too.
- **One ask.** Same as everywhere.
- **No link in the caption.** `Link bio-la irukku` is a pointer, not a link.

## 6. Reels: timing and delivery

- Tamil words are longer, so words per minute runs lower than English.
  `beats.py --lang ta` assumes about 125 words per minute. Time yourself and
  pass `--wpm` once you know your own number.
- Say it the way you say it to a friend. If the script has a sentence you would
  need to rehearse, it is bookish. Rewrite it.
- On-screen cards: six words or fewer, in Tamil script when the audience reads
  Tamil first, in Tanglish when they type Tanglish. Keep the safe zone rules.
- Burn in captions for the body, in the script voice.md names.

## 7. DMs, comments and replies

- **Comments and replies:** short, warm, specific. `Semma point anna!`,
  `Indha trick enakku theriyaadhu, romba thanks!` A single emoji is normal
  (`🙏`, `❤️`, `🔥`). No emoji chain.
- **Reply to a Tamil comment in the language it came in.** English comment,
  English reply. Tanglish comment, Tanglish reply. Tamil script, Tamil script.
- **Haters and critics:** stay calm and brief, in respectful plural. Never meet
  a rude comment with slang or sarcasm from the film-dialogue library.
- **Cold DMs:** `Vanakkam` is correct in a DM, because a DM is a person, not the
  feed. Then the reason you are writing, in one line. `Sir` or `Madam` for
  business, `Anna` or `Akka` only when the relationship supports it.

## 8. The plan: Tamil calendar and audience

Use the Tamil year as content hooks, but only where they fit the user's niche:

- **Pongal (mid-January)**, **Tamil New Year / Puthandu (14 April)**,
  **Aadi Perukku**, **Ayudha Pooja and Navaratri (Golu)**, **Deepavali**,
  **Karthigai Deepam**, **Margazhi (mid-December to mid-January)**, wedding and
  temple-festival season, exam and result season (board exams, TNPSC, college
  counselling).
- Post times are IST. Do not claim a universal "best time". Use the creator's
  own Insights, and say when the plan is a guess.
- Cinema references are fine as a light nod. Never reproduce song lyrics or
  long film dialogue, and never use an actor's clip or likeness as if it were
  the creator's own.

## 9. Off limits, unless the creator's own voice.md says otherwise

- Caste, religion, political parties, language-chauvinism (Hindi imposition
  jokes), regional jokes about other districts or states.
- Stereotypes about accents, dark skin, women drivers, mothers-in-law,
  "Hindi-wala", "Madrasi". These read as cheap and cost the reel.
- Health, money and legal claims in the second person with a Tamil flourish.
  `Idhu 100% guarantee` is the same regulated-claim problem as in English.
- Machine-translated Tamil. A Tamil speaker can hear it in one line.

## 10. The content pipeline in Tamil mode

`/ig-topics` finds what people are stuck on, `/ig-research` fetches the primary
sources if the topic makes a claim, `/ig-storyline` gives it a shape, `/ig-reel`
writes the hook and the script, `/ig-caption` writes the caption, `/ig-human`
strips the machine fingerprint. Each hands the next one a file in
`~/.claude/instagram/`. Language and script follow voice.md all the way down.

## 11. How the skills should behave in Tamil mode

1. State which script and register you are writing in, in one line.
2. Write in spoken Tamil, Tanglish by default.
3. Give a one-line English gloss for each hook and any line you are unsure
   about, so the creator can sanity check meaning. Not for the full script.
4. Run the tools. They understand Tamil script and Tanglish.
5. Say what you could not verify: a dialect marker, a slang term, a festival
   date. Tell the creator to say the line out loud before shooting. A Tamil
   speaker's ear is the final linter.
6. Nothing is posted. The user pastes it.
