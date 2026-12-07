#!/usr/bin/env python3
"""
hookscore.py - score the first line of a Reel on the five things strong hooks
have in common, and rank a batch of them against each other.

What this is:  five local heuristics, computed on your machine from the text
alone. They measure properties that hooks which hold attention tend to share -
a length you can say in under three seconds, a concrete marker, something at stake,
the payload at the front rather than the back, and a viewer to aim it at.

What this is NOT:  a view predictor. It was tested against 74 real short-form
hooks, transcribed from the first three seconds of the top eight and bottom
eight performers on five channels. Separating a real hook from a deliberately
bad one it does well: AUC 0.83, and 9 of 10 written-to-be-bad hooks scored
below the real median. Separating a good creator's hits from that same
creator's misses it barely does at all: AUC 0.56, where 0.50 is a coin flip.

So use it for what it measured well. It catches greetings, preambles, hooks
with nothing concrete in them and hooks that take five seconds to say. It will
not tell you which of two decent hooks will travel, and nothing that reads text
can, because that is decided by your face, your edit, your audio and who
Instagram shows it to. Trust the retention graph over this script.

Each check returns 0 to 100. Higher is better.

Usage
  python3 hookscore.py hooks.txt              # one hook per line, ranked
  python3 hookscore.py --hook "I lost $18,000 on one missing contract."
  pbpaste | python3 hookscore.py -
  python3 hookscore.py hooks.txt --json
"""

import argparse
import json
import re
import statistics
import sys

WORD_RE = re.compile(r"[A-Za-z0-9$₹%'’\u0B80-\u0BFF-]+")   # Latin, digits, Tamil script
TAMIL_RE = re.compile(r"[\u0B80-\u0BFF]")
NUMBER_RE = re.compile(
    r"[$₹]\s?\d[\d,]*(?:\.\d+)?"                    # money, whole
    r"|\b\d[\d,]*(?:\.\d+)?\s?"                      # a figure, with or
    r"(?:%|k\b|x\b|hrs?\b|hours?\b|mins?\b|minutes?\b"  # without a unit
    r"|days?\b|weeks?\b|months?\b|years?\b"
    r"|மணி|நிமிஷ[\w\u0B80-\u0BFF]*|நிமிட[\w\u0B80-\u0BFF]*|வினாடி|நாள்|வாரம்|மாசம்|வருஷ[\w\u0B80-\u0BFF]*|லட்சம்|கோடி|ஆயிரம்"
    r"|mani\b|nimisham\b|naal\b|vaaram\b|maasam\b|varusham\b|lakh\b|crore\b)?",
    re.IGNORECASE)
PROPER_RE = re.compile(r"(?<!^)\b[A-Z][a-z]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")

# Spoken hooks say their numbers out loud. "Zero dollars" and "twenty grand"
# are as concrete as "$0" and "$20,000", and counting only digits missed them.
# "one" and "first" are deliberately absent: they are filler far more often
# than they are a quantity.
SPOKEN_NUMBERS = {
    "zero", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
    "billion", "dozen", "half", "twice", "triple",
}
# Tamil and Tanglish. Spoken Tamil says its numbers too: "ettu lakh" is as
# concrete as "8,00,000". Both Latin-letter and Tamil-script forms are here
# because creators write either.
SPOKEN_NUMBERS |= {
    "irandu", "rendu", "moonu", "moondru", "naalu", "anju", "aindhu", "aaru",
    "ezhu", "ettu", "onbadhu", "ombadhu", "pathu", "paththu", "noor", "nooru",
    "aayiram", "ayiram", "pathaayiram", "lakh", "lakhs", "lacs", "crore", "crores",
    "இரண்டு", "ரெண்டு", "மூணு", "மூன்று", "நாலு", "நான்கு", "அஞ்சு", "ஐந்து",
    "ஆறு", "ஏழு", "எட்டு", "ஒன்பது", "பத்து", "நூறு", "ஆயிரம்", "லட்சம்",
    "கோடி", "பாதி",
}
MONEY_WORDS_TA = {
    "rupees", "rupee", "rupaa", "rupa", "ரூபாய்", "சம்பளம்", "சம்பாத்தியம்",
    "வருமானம்", "லாபம்", "வாடகை", "கடன்", "emi", "gst", "salary",
}

MONEY_WORDS = {
    "dollars", "dollar", "bucks", "grand", "percent", "cents",
    "millionaire", "billionaire", "revenue", "profit", "salary", "rent",
}
MONEY_WORDS |= MONEY_WORDS_TA | {"ரூபா", "ரூபாய்", "பணம்", "பணத்த", "விலை", "செலவு", "சம்பளம்", "subscribers", "views"}

# Spelled-out Tamil numbers and units. Tamil stacks suffixes and fuses numbers
# ("பதினெட்டாயிரம்" is 18,000), so match by stem and by the ஆயிரம்/லட்சம்/கோடி ending.
_TA_NUM_STEMS = ("ரெண்டு", "இரண்டு", "மூணு", "மூன்று", "நாலு", "நான்கு", "அஞ்சு", "ஐந்து",
                 "ஆறு", "ஏழு", "எட்டு", "ஒம்பது", "ஒன்பது", "பத்து", "இருபது", "இருவது",
                 "முப்பது", "நாற்பது", "நாப்பது", "அம்பது", "ஐம்பது", "நூறு", "அரை", "ஒரு லட்சம்")
_TA_NUM_END = ("ஆயிரம்", "ஆயிரத்", "லட்சம்", "லட்ச", "கோடி")
_TA_UNITS = ("மணி", "நிமிஷ", "நிமிட", "வினாடி", "நாள்", "நாளு", "வாரம்", "வாரத்", "மாசம்", "மாசத்",
             "வருஷ", "வருட")
# Roman Tanglish number words with suffixes ("pathaayiram", "ettu lakh")
_TG_NUM_END = ("aayiram", "ayiram", "latcham", "lakh", "crore")


def _ta_num(token):
    """True for a spelled-out Tamil or Tanglish number, or a number-with-unit stem."""
    if token.startswith(_TA_NUM_STEMS) or token.endswith(_TA_NUM_END) or token.endswith(_TG_NUM_END):
        return True
    return False


def _ta_money(token):
    return token.startswith(("ரூபா", "பணம்", "பணத்", "சம்பள", "செலவு", "விலை", "லாப", "வருமான")) or \
        token.startswith(("rupa", "salary", "sambala", "selavu", "panam", "panatha"))

# Words that put something on the line. A hook with none of these is a
# statement; a hook with one is a reason to keep watching.
STAKES = {
    "stop", "never", "wrong", "mistake", "mistakes", "lost", "lose", "losing",
    "cost", "costs", "broke", "broken", "failed", "failure", "fail", "nobody",
    "no", "not", "don't", "dont", "doesn't", "didn't", "can't", "won't",
    "quit", "quitting", "fired", "deleted", "delete", "killed", "kills", "kill",
    "replaced", "replaces", "cut", "beat", "free", "paid", "charged", "hired",
    "saved", "first",
    "banned", "illegal", "worst", "hate", "hated", "wasted", "waste", "scam",
    "lie", "lied", "lying", "truth", "secret", "hidden", "stole", "stolen",
    "before", "until", "instead", "but", "except", "unless", "problem",
    "risk", "danger", "warning", "regret", "wish", "should", "shouldn't",
    "still", "already", "only", "without", "versus", "vs", "actually",
}

# Openers that spend the first second saying nothing.
# Tamil and Tanglish stakes: the same "something to lose" words, said the way
# people say them. Tamil is agglutinative ("pannadhunaala", "poachu"), so the
# stems below are matched as prefixes in check_stakes and check_frontload.
STAKES_TA = {
    "pannadheenga", "pannaadheenga", "pannadhinga", "venam", "venaam", "vendaam",
    "illa", "illai", "illaama", "ilandhen", "ilandhaen", "poachu", "pochu",
    "nashtam", "nastam", "kashtam", "thappu", "thappa", "mosam", "mosamaana",
    "yaarum", "yaaravadhu", "sollala", "solla", "maraikka", "ragasiyam",
    "ragasiya", "unmai", "poi", "ematru", "emaathu", "emaaththu", "kadan",
    "vegama", "kuraiyum", "kuraiyuthu", "waste", "mattum", "dhaan", "adhaan",
    "ippove", "innaiku", "ippadi", "aabathu", "bayam", "payam", "echarikkai",
    "இல்ல", "இல்லை", "வேண்டாம்", "வேணாம்", "பண்ணாதீங்க", "பண்ணாதீங்கோ",
    "நஷ்டம்", "கஷ்டம்", "தப்பு", "தப்பா", "மோசம்", "யாரும்", "சொல்லல",
    "ரகசியம்", "உண்மை", "பொய்", "ஏமாற்று", "கடன்", "ஆபத்து", "பயம்",
    "எச்சரிக்கை", "வீண்", "இழந்தேன்", "போச்சு", "குறையும்",
    "நிறுத்துங்க", "நிறுத்து", "மாட்டாங்க", "ஆகாது", "flop", "தோல்வி", "தோத்த", "ஏமாந்த",
    "ஆச்சு", "திருடுங்க", "தப்பான", "வரலை", "வரலையா", "கவனிக்காதது", "பிடிக்காது",
    "niruthunga", "maattanga", "maatanga", "aagadhu", "thozhvi", "thirudunga", "varalai",
    "varalaya", "kavanikkaadhadhu", "ematrathinga",
}
STAKES |= STAKES_TA

WEAK_OPENERS_TA = [
    "vanakkam", "வணக்கம்", "hi friends", "hello friends", "nanbargale",
    "நண்பர்களே", "makkale", "மக்களே", "welcome back", "indha video",
    "இந்த வீடியோ", "innaiku naan", "இன்னைக்கு நான்", "ungalukku theriyuma",
    "உங்களுக்கு தெரியுமா", "naan ungalukku", "so friends", "ok friends",
]

WEAK_OPENERS = [
    "so", "ok", "okay", "hey", "hi", "hello", "guys", "yo", "alright",
    "welcome", "today", "basically", "honestly", "look", "listen", "um",
    "just", "let", "lets", "let's", "i wanted", "i want", "one of",
    "have you", "did you", "do you", "are you", "in this", "in today",
    "the thing", "a lot", "there is", "there are", "this is", "it is",
    "as a", "when it", "if you've", "you know",
] + WEAK_OPENERS_TA

# Imperatives that earn the front position.
IMPERATIVES_TA = {
    "pannunga", "paarunga", "padinga", "sollunga", "vaanga", "kelunga",
    "copy", "venaam", "pannadheenga", "ezhudhunga", "anuppunga", "eduthukonga",
    "பண்ணுங்க", "பாருங்க", "கேளுங்க", "சொல்லுங்க", "வாங்க", "எடுத்துக்கோங்க",
    "பண்ணாதீங்க", "நிறுத்துங்க", "நிறுத்து", "காப்பி",
}

IMPERATIVES = {
    "stop", "steal", "copy", "delete", "try", "watch", "read", "save",
    "use", "build", "make", "write", "send", "take", "start", "quit",
    "never", "always", "don't", "dont", "do", "put", "run", "check",
} | IMPERATIVES_TA

DEALBREAKERS_TA = [
    (re.compile(r"(?i)^\s*(?:vanakkam|வணக்கம்|hi friends|hello friends|nanbargale|நண்பர்களே|makkale|மக்களே|welcome back)"),
     "Greeting. Vanakkam belongs in a DM, not the first second of a Reel."),
    (re.compile(r"(?i)\b(?:indha|intha) (?:video|reel)-?(?:la|le)\b|இந்த (?:வீடியோ|ரீல்)(?:ல|இல்)"),
     "Video preamble (\"indha video-la...\"). Delete it and open on the payoff."),
    (re.compile(r"(?i)\bfollow pannunga.*\blike pannunga|\blike pannunga.*\bshare pannunga"),
     "Three asks in one breath is no ask. Pick one, and put it at the end."),
]

DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:stop scrolling|don'?t scroll)"),
     "Opens with \"stop scrolling\". Asking for attention proves you have not earned it."),
    (re.compile(r"(?i)\b(?:in (?:this|today'?s) (?:video|reel)|i'?m going to show you|i'?ll show you how)\b"),
     "Video preamble. Delete it and open on the payoff."),
    (re.compile(r"(?i)^\s*(?:hey |hi |what'?s up |welcome )"),
     "Greeting. Nobody came to the feed to be greeted."),
    (HASHTAG_RE,
     "Hashtag in the hook. Hashtags belong at the bottom of the caption, if anywhere."),
    (EMOJI_RE,
     "Emoji in the hook. On-screen text at hook size has room for words or for an emoji, not both."),
] + DEALBREAKERS_TA


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # "$18,000" is one word when it is spoken, so it is one word here too.
    return WORD_RE.findall(re.sub(r"(?<=\d),(?=\d)", "", text))


def check_length(text):
    """A hook has to land before the thumb moves. Roughly two seconds."""
    w = words(text)
    n = len(w)
    secs = n / 2.75                      # ~165 words per minute, spoken
    chars = len(text.strip())
    if 5 <= n <= 12:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 12) * 11)
    if chars > (90 if TAMIL_RE.search(text) else 60):   # two lines of big on-screen text; Tamil script runs longer
        score -= 12
    return clamp(score), f"{n} words, {chars} chars, ~{secs:.1f}s spoken (want 5-12 words)"


def check_specificity(text):
    """One concrete thing beats three abstract ones."""
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    propers = set(PROPER_RE.findall(text))
    low = [w.lower().strip("'’") for w in words(text)]
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS or _ta_num(w) or _ta_money(w)]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} concrete marker(s)" + (f": {found}" if found else
                   " - no number, no name, nothing checkable"))


_TA_STEMS = ("nashta", "kashta", "pannadhe", "pannaadhe", "ilandh", "poach",
             "thappu", "sollal", "kuraiy", "நஷ்ட", "கஷ்ட", "பண்ணாத", "இழந்த", "குறைய", "போச்ச")


def _ta_stem(token):
    """Tamil stacks suffixes on a stem (pannadhunaala, nashtamaa). Match the stem."""
    return len(token) > 4 and token.startswith(_TA_STEMS)


def check_stakes(text):
    """Tension, cost, negation. Something the viewer might lose."""
    w = [x.lower().strip("'’") for x in words(text)]
    hits = [x for x in w if x in STAKES or _ta_stem(x)]
    markers = sorted(set(hits))
    if re.search(r"\$\s?\d", text):
        markers.append("a price")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} tension marker(s)" + (f": {', '.join(markers[:4])}" if markers else
                                         " - nothing is at stake in this line")
    return clamp(score), detail


def check_frontload(text):
    """The interesting word cannot be in position nine."""
    w = words(text)
    if not w:
        return 0.0, "empty"
    low = [x.lower().strip("'’") for x in w]
    opener = " ".join(low[:2])
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        if opener.startswith(weak) or low[0] == weak:
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        if (token in STAKES or _ta_stem(token) or token in SPOKEN_NUMBERS or token in MONEY_WORDS
                or _ta_num(token) or _ta_money(token)
                or NUMBER_RE.match(w[i]) or (i and PROPER_RE.match(w[i]))):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "no payload word anywhere in the line"
    elif payload <= 3:
        base = 100.0
        where = f"payload at word {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"payload at word {payload + 1}, could move forward"
    else:
        base = 40.0
        where = f"payload at word {payload + 1}, too late"
    detail = where + (f"; weak opener \"{hit_opener}\"" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text):
    """Aimed at one viewer, or floating in the air."""
    low = text.lower()
    w = [x.lower().strip("'’") for x in words(text)]
    if (re.search(r"\b(you|your|you're|youre|yourself)\b", low)
            or re.search(r"\b(neenga|neengal|nee|unga|ungal|ungalukku|ungaluku|unakku|unnaku|un|ongalukku)\b", low)
            or re.search(r"நீங்க|நீ\b|உங்க|உனக்கு|உன்|உங்களுக்கு", text)):
        return 100.0, "speaks to the viewer"
    if w and w[0] in IMPERATIVES:
        return 90.0, f"imperative opener (\"{w[0]}\")"
    if (re.search(r"\b(i|my|me|we|our)\b", low)
            or re.search(r"\b(naan|nan|en|enakku|enaku|naanga|naam|nammaku|namma)\b", low)
            or re.search(r"நான்|என்|எனக்கு|நாங்க|நாம|நம்ம", text)):
        return 70.0, "first person, no viewer named"
    return 35.0, "third person, nobody in the room"


CHECKS = ["LENGTH", "SPECIFICITY", "STAKES", "FRONTLOAD", "ADDRESS"]


def run(text):
    results = {
        "LENGTH": check_length(text),
        "SPECIFICITY": check_specificity(text),
        "STAKES": check_stakes(text),
        "FRONTLOAD": check_frontload(text),
        "ADDRESS": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    # The weakest property caps the hook, same logic as detect.py: one bad
    # property is enough for the thumb to keep moving.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "STRONG" if overall >= 70 and min(scores) >= 55 and not flags else (
        "OK" if overall >= 50 else "WEAK")
    return results, overall, verdict, flags


# Which psychology framework a hook leans on. Informational, never scored: it
# names the lever so you can pick a different one on the next Reel instead of
# using the same one every time. Source: "The 4 Hooks", @sreevignesh05.
FRAMEWORKS = [
    ("Loss Aversion", re.compile(
        r"(?i)\b(?:stop|never|mistake|lose|lost|losing|cost|costs|wrong|before you|don'?t|dont|"
        r"pannadheenga|pannaadheenga|pannadha|pannina|thappu|loss|nashtam|ignore pannina|"
        r"vaangardhuku munnadi|munnadi)\b|நஷ்டம்|தப்பு|பண்ணாதீங்க")),
    ("Direct Callout", re.compile(
        r"(?i)\b(?:you|your|neenga|ungalukku|unga|unakku|unna|unagaaga|ungalu?kaaga)\b|"
        r"(?:if you|beginners?|students?|parents|freelancers?|creators?),? "
        r"(?:this|idha|indha|ida)|\b(?:kelunga|paarunga|paatheenga)\b|உங்களுக்கு|நீங்க|உங்க\b|கேளுங்க|பாருங்க")),
    ("Open Loop", re.compile(
        r"(?i)\b(?:i |naan |naa |na )[^.?!]{0,60}\b(?:kadaisila|end la|at the end|last la|"
        r"sollren|solren|sollraen|solluren|will tell|reveal)\b|\bfirst\b[^.?!]{0,40}\bthen\b|"
        r"\b(?:and then|until|finally|kadaisila)\b|கடைசில")),
    ("Pattern Interrupt", re.compile(
        r"(?i)^\s*(?:stop|nobody|everyone|everybody|no one)\b|\b(?:is a lie|is wrong|waste|"
        r"nirutha|niruthunga|venaam|vendaam|opposite|wrong advice|ellame waste)\b|"
        r"\bdon'?t\b[^.?!]{0,30}\binstead\b|வேணாம்|வீண்")),
    ("Curiosity Gap", re.compile(
        r"(?i)\b(?:real reason|the reason|secret|ragasiyam|reason enna|why|yen|enna nu|"
        r"adhuku (?:real )?reason|oru chinna|oru main|nobody tells|nobody told|yaarum sollala|"
        r"turns out|here'?s what|idhan reason)\b|\?\s*$|ரகசியம்|காரணம்")),
]


def framework_of(text):
    """Return the framework names a hook leans on, best match first, or []."""
    hits = [name for name, pat in FRAMEWORKS if pat.search(text)]
    return hits[:2]


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nHOOK SCORE", file=out)
    print("=" * 62, file=out)
    print(f"  \"{text.strip()}\"\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'HOOK SCORE':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    fw = framework_of(text)
    print(f"  {'LEANS ON':<13} " + (", ".join(fw) if fw else "no clear psychology lever (see hook-frameworks.md)"), file=out)
    for f in flags:
        print(f"\n  DEALBREAKER  {f}", file=out)
    if verdict != "STRONG":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Weakest property: {weakest}. Fix that one and re-run.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nHOOK RANKING\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        if r.get("frameworks"):
            print(f"        leans on: {', '.join(r['frameworks'])}", file=out)
        print(f"        weakest: {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        dealbreaker: {f}", file=out)
    print("\nShoot the top one. If the top one is under 50, none of these are the hook.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Score a Reel hook on five properties.")
    ap.add_argument("input", nargs="?", default="-", help="file with one hook per line, or -")
    ap.add_argument("--hook", help="score a single hook given on the command line")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("nothing to score", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "frameworks": framework_of(line),
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
