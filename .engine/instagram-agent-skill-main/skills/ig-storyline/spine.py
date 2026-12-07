#!/usr/bin/env python3
"""
spine.py - check a script against the four steps of the storytelling master
formula: CHANGE -> SHAPE -> SPINE -> SHOW.

The method is from "Storytelling for Content Creators" by @sreevignesh05:
  1. CHANGE  Starts at ____. Ends at ____. If both blanks say the same thing
             there is no story.
  2. SHAPE   Pick one of the eight story shapes. One per video.
  3. SPINE   Every line causes the next ("because of that"), not "and then".
  4. SHOW    One person, one detail. Replace feeling words with things you can see.

What this is:  four local heuristics on the text. They catch the common
failures: before and after that say the same thing, no named shape, a script
made of "and then" beats, and a script full of feeling words with nothing
you could picture.

What this is NOT:  a judge of whether the story is good. It cannot tell if a
line truly causes the next one. The real test is the one in the guide: write
"because of that" between every pair of lines and see which ones refuse it.
This script flags the lines that are most likely to refuse.

Works on English, Tanglish and Tamil script.

Usage
  python3 spine.py script.txt --before "40 followers after 6 months" \\
        --after "10,000 followers in 9 weeks" --shape "Man in Hole"
  python3 spine.py script.txt --json
  python3 spine.py script.txt --pixar     # script uses the 7 labelled blanks
"""

import argparse
import json
import re
import sys

SHAPES = {
    "man in hole": (1, "Man in Hole", True, "teach a fix or a solution"),
    "boy meets girl": (2, "Boy Meets Girl", True, "something you lost and got back"),
    "from bad to worse": (3, "From Bad to Worse", False, "warn people away from a mistake"),
    "bad to worse": (3, "From Bad to Worse", False, "warn people away from a mistake"),
    "which way is up": (4, "Which Way Is Up?", None, "a messy topic, told honestly"),
    "which way is up?": (4, "Which Way Is Up?", None, "a messy topic, told honestly"),
    "creation story": (5, "Creation Story", True, "how you built something, step by step"),
    "old testament": (6, "Old Testament", False, "how a win got destroyed"),
    "new testament": (7, "New Testament", True, "your comeback"),
    "cinderella": (8, "Cinderella", True, "your full journey from zero"),
    "rags to riches": (8, "Cinderella", True, "your full journey from zero"),
}

WORD_RE = re.compile(r"[A-Za-z0-9₹']+|[஀-௿]+")

# Words that announce a feeling instead of showing a thing.
FEELING = {
    "nervous", "happy", "sad", "difficult", "amazing", "awesome", "great", "good",
    "bad", "hard", "easy", "struggling", "struggled", "struggle", "tough", "scared",
    "afraid", "excited", "beautiful", "nice", "best", "worst", "terrible", "awful",
    "stressed", "confident", "worried", "angry", "frustrated", "painful", "incredible",
    "kashtam", "kastam", "kashtapattu", "santhosham", "sandhosham", "bayam", "payam",
    "nalla", "semma", "super", "mokka", "tension", "stress", "vedhanai", "kovam",
    "azhugai", "easy", "feel", "feeling", "ketta", "romba kashtam",
    "கஷ்டம்", "சந்தோஷம்", "பயம்", "கோபம்", "வருத்தம்", "அருமை", "சூப்பர்", "செம",
    "டென்ஷன்", "நல்ல", "கெட்ட",
}
# Words nobody can picture ("many people", "a lot").
VAGUE = {
    "romba", "neraya", "nerya", "lot", "lots", "many", "much", "several", "various",
    "ஏகப்பட்ட", "நிறைய", "ரொம்ப", "everything", "everyone", "everybody",
}
# "And then" beats: a diary, not a story.
AND_THEN = re.compile(
    r"(?i)^\s*(?:and then|then|after that|next|later|appuram|aprom|apram|apuram|adhukku appuram|"
    r"adhuku aprom|அப்புறம்|அப்றம்|அதுக்கு அப்புறம்)\b")
# A line that names its own cause or turn.
CAUSAL = re.compile(
    r"(?i)\b(?:because|so|that'?s why|therefore|as a result|since|adhunaala|athunaala|adhanaala|"
    r"idhunaala|ithunaala|adhanala|so naan|adhaan|idhaan|ana|aana|but|until|finally|kadaisila|"
    r"last la|appo|appadiye|apdi|ippo|from then|dhan|dhaan)\b|அதனால|இதனால|ஆனா|கடைசில")
PIXAR = ["once upon a time", "every day", "until one day", "because of that",
         "because of that", "until finally", "and ever since then"]
PIXAR_TA = ["once upon a time", "everyday", "until one day", "because of that",
            "because of that", "until finally", "ever since"]
NUMBER = re.compile(r"[₹$]\s?\d|\b\d[\d,.]*\b|\b(?:oru|irandu|rendu|moonu|naalu|anju|aaru|ezhu|ettu|pathu|"
                    r"noor|aayiram|lakh|crore)\b|ஆயிரம்|லட்சம்|கோடி", re.IGNORECASE)
NAME = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}\b", re.MULTILINE)
ROLE = re.compile(r"(?i)\bmy (?:friend|brother|sister|mom|dad|amma|appa|anna|akka|thambi|thangachi|"
                  r"cousin|boss|client|neighbou?r|colleague)\b|\b(?:en|enoda) (?:friend|nanban|anna|akka|"
                  r"thambi|thangachi|amma|appa|client|boss)\b")


def clamp(n):
    return max(0.0, min(100.0, n))


def lines_of(raw):
    return [l.strip() for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("#")]


def toks(s):
    return {w.lower() for w in WORD_RE.findall(s) if len(w) > 2}


def check_change(before, after):
    if not before or not after:
        return 0.0, "no --before / --after given. Fill both blanks first: Starts at ____, ends at ____."
    a, b = toks(before), toks(after)
    jac = len(a & b) / max(1, len(a | b))
    weak = re.search(r"(?i)\b(?:struggl\w+ a lot|things got better|changed many things|romba kashtam|"
                     r"nalla aachu|everything changed|so much better)\b", before + " " + after)
    concrete = bool(NUMBER.search(before)) + bool(NUMBER.search(after))
    score = 100.0
    notes = []
    if jac > 0.6:
        score = 10.0
        notes.append("before and after say almost the same thing, so there is no story yet")
    elif jac > 0.35:
        score -= 35
        notes.append("before and after overlap a lot")
    if weak:
        score -= 35
        notes.append(f"vague blank (\"{weak.group(0)}\"): put a number or an exact state in it")
    if concrete == 0:
        score -= 25
        notes.append("neither blank has a number")
    elif concrete == 1:
        score -= 10
        notes.append("only one blank has a number")
    return clamp(score), "; ".join(notes) or "two different, concrete blanks"


def check_shape(shape):
    if not shape:
        return 0.0, "no --shape named. Pick one of the eight and write its name at the top of the script."
    s = SHAPES.get(shape.strip().lower())
    if not s:
        return 20.0, f"\"{shape}\" is not one of the eight shapes: " + ", ".join(sorted({v[1] for v in SHAPES.values()}))
    num, name, ends_up, use = s
    if ends_up is False:
        return 70.0, f"{num} {name} ends low. Use it rarely, and say the lesson after the story ends, not inside it."
    if ends_up is None:
        return 70.0, f"{num} {name} is the hardest to land. Do not force a neat ending."
    return 100.0, f"{num} {name}: good for {use}."


def check_spine(lines, pixar=False):
    body = lines
    if pixar:
        low = [l.lower() for l in lines]
        missing = [lab for lab in dict.fromkeys(PIXAR_TA)
                   if not any(x.startswith(lab) or lab in x[:24] for x in low)]
        labelled = 7 - len(missing)
        score = clamp(labelled / 7 * 100)
        return score, f"{labelled}/7 Pixar blanks present" + (f"; missing: {', '.join(missing)}" if missing else "")
    if len(body) < 3:
        return 50.0, "too short to judge"
    at = [i + 1 for i, l in enumerate(body) if AND_THEN.search(l)]
    caus = [i + 1 for i, l in enumerate(body) if i and CAUSAL.search(l)]
    share_at = len(at) / len(body)
    share_caus = len(caus) / max(1, len(body) - 1)
    score = clamp(60 + share_caus * 60 - share_at * 140)
    detail = f"{len(caus)} of {len(body) - 1} lines carry a cause or a turn; {len(at)} \"and then\" line(s)"
    if at:
        detail += f" (lines {', '.join(map(str, at[:6]))}: cut them or connect them to the line above)"
    if share_caus < 0.3:
        detail += ". Few lines name a cause: put \"because of that\" between every pair and see what refuses it"
    return score, detail


def check_show(raw, lines):
    low = raw.lower()
    ws = [w.lower() for w in WORD_RE.findall(raw)]
    if len(ws) < 12:
        return 50.0, "too short to judge"
    feel, where = [], []
    for i, l in enumerate(lines):
        ll = l.lower()
        for f in FEELING:
            if re.search(r"(?<![\w஀-௿])" + re.escape(f) + r"(?![\w஀-௿])", ll):
                feel.append(f)
                where.append(i + 1)
    vague = [w for w in ws if w in VAGUE]
    nums = len(NUMBER.findall(raw))
    named = bool(NAME.search(raw) or ROLE.search(raw))
    score = 100.0
    notes = []
    per100 = (len(feel) + len(vague)) * 100 / len(ws)
    score -= min(50, per100 * 12)
    if nums == 0:
        score -= 25
        notes.append("no number anywhere")
    if not named:
        score -= 20
        notes.append("no named person (a name, or my friend / en friend, even if the name is you)")
    detail = f"{nums} number(s); {len(feel)} feeling word(s), {len(vague)} vague word(s)"
    if feel:
        detail += f" ({', '.join(sorted(set(feel))[:5])}; lines {', '.join(map(str, sorted(set(where))[:6]))})"
    if notes:
        detail += "; " + "; ".join(notes)
    detail += ". One person. One detail."
    return clamp(score), detail


CHECKS = ["CHANGE", "SHAPE", "SPINE", "SHOW"]


def run(raw, before=None, after=None, shape=None, pixar=False):
    lines = lines_of(raw)
    res = {
        "CHANGE": check_change(before, after),
        "SHAPE": check_shape(shape),
        "SPINE": check_spine(lines, pixar),
        "SHOW": check_show(raw, lines),
    }
    s = [res[c][0] for c in CHECKS]
    import statistics
    overall = statistics.mean(s) * 0.6 + min(s) * 0.4
    verdict = "READY" if overall >= 70 and min(s) >= 55 else ("REWORK" if overall >= 45 else "NOT A STORY YET")
    return res, overall, verdict


def bar(n, w=24):
    f = round(n / 100 * w)
    return "#" * f + "." * (w - f)


def main():
    ap = argparse.ArgumentParser(description="Check a script: Change, Shape, Spine, Show.")
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--before", help="the Before blank, one line")
    ap.add_argument("--after", help="the After blank, one line")
    ap.add_argument("--shape", help="one of the eight story shapes")
    ap.add_argument("--pixar", action="store_true", help="script is written in the 7 labelled Pixar blanks")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raw = sys.stdin.read() if a.input == "-" else open(a.input, encoding="utf-8").read()
    res, overall, verdict = run(raw, a.before, a.after, a.shape, a.pixar)
    if a.json:
        print(json.dumps({"checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in res.items()},
                          "score": round(overall, 1), "verdict": verdict}, indent=2, ensure_ascii=False))
        return
    print("\nSTORY CHECK  (Change -> Shape -> Spine -> Show)")
    print("=" * 66)
    for c in CHECKS:
        s, d = res[c]
        print(f"  {c:<7} {bar(s)} {s:5.1f}")
        print(f"          {d}")
    print("-" * 66)
    print(f"  {'STORY':<7} {bar(overall)} {overall:5.1f}   {verdict}")
    if verdict != "READY":
        # The guide's rule: always start checking at number 1. A failed CHANGE
        # makes every later score meaningless, so report the first failure in
        # order, not the lowest score.
        first = next((c for c in CHECKS if res[c][0] < 55), min(CHECKS, key=lambda c: res[c][0]))
        print(f"\n  Fix {first} first. Check in order: change, shape, spine, show. "
              "Nine times out of ten the problem is the first one.")
    print()


if __name__ == "__main__":
    main()
