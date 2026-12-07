# Content Agency Client Onboarding Playbook
*How to Onboard & Scale New Instagram Clients Using the Merged 16 Tamil Instagram Skills*

---

## Overview: The Agency Advantage

As a content creator and agency owner running Instagram for businesses in South India, your biggest edge is **authentic local resonance without AI slop**.
Most agencies give clients generic, robotic videos with fake AI voiceovers that get scrolled past.
Using the **16 merged Instagram skills** with the South Indian Tamil engine (`tamil-style.md`, `voice.md`, `hookscore.py`, `beats.py`, `caption.py`, `humanize.py`), your agency produces content that sounds like a real Tamilian talking to another Tamilian on their phone.

---

## The 6-Phase Agency Onboarding Pipeline

```mermaid
flowchart TD
    A["Phase 1: Discovery & Intake<br><i>WhatsApp/Form Intake Form</i>"] --> B["Phase 2: Voice Calibration<br><i>Generate voice.md (Tanglish/Tamil)</i>"]
    B --> C["Phase 3: 12-Point Profile Audit<br><i>/ig-profile (Score 40 -> 85+)</i>"]
    C --> D["Phase 4: Problem-First Topics<br><i>/ig-topics & /ig-viral</i>"]
    D --> E["Phase 5: 14-Day Launch Sprint<br><i>6 Reels (Score >80), 2 Carousels</i>"]
    E --> F["Phase 6: Live Production<br><i>./agency switch & Skill Execution</i>"]
```

---

## Phase 1: Client Intake & Discovery (Day 1)

When a new client signs or enquires, send them the **Bilingual Intake Questionnaire** (`onboarding/INTAKE_FORM_TAMIL_ENGLISH.md`) via WhatsApp or Google Forms.

### The 6 Non-Negotiable Intake Points:
1. **Target Audience & Location:** Exactly who buys (e.g. "Families on NH-44 driving between Madurai and Tirunelveli", NOT "everyone").
2. **Language & Dialect:**
   - *Tanglish* (Tamil in Latin script - standard for Reels & captions).
   - *Tamil Script* (for on-screen graphic cards & carousel slides).
   - *Dialect:* Neutral, Chennai, Kongu (Coimbatore/Tiruppur), Madurai/Tirunelveli, or Tanglish Urban.
3. **Core Offer & Price Point:** What they actually sell (e.g. "Diwali Lunch Feast for 4 at ₹1,099" or "AC Suite stay at ₹1,499").
4. **Verified Proof Numbers:** Concrete numbers the skills can use. Empty proof results in `{{your number}}`. (e.g. "50+ campaigns", "50,000 parcels shipped", "₹18,000 lost").
5. **Off-Limits:** Topics, competitors, or claims forbidden by policy or NDA.
6. **Primary Conversion Action (CTA):** One single word Latin keyword (e.g. `BOOK`, `MENU`, `AUDIT`, `FEAST`, `ORDER`).

---

## Phase 2: Client Workspace Creation & Voice Calibration (Day 1)

Run the agency CLI to spin up the client environment:

```bash
./agency new <client-slug> \
  --name "Brand Name" \
  --handle "@handle" \
  --niche "Industry" \
  --audience "Target Audience" \
  --dialect "neutral" \
  --offer "Core Product/Service" \
  --proof "Verified numbers" \
  --cta "KEYWORD"
```

### What this automatically creates:
```text
clients/<client-slug>/
├── voice.md             # Fully calibrated spoken Tamil & Tanglish profile
├── onboarding-intake.md # Client interview answers
├── audit.md             # 12-point initial profile audit
├── topics.md            # Problem-first topic bank
├── plan.md              # 14-day Launch Sprint calendar
└── content/
    ├── reels/           # Ready-to-shoot scripts & beat sheets
    ├── carousels/       # Slide-by-slide copy & covers
    └── stories/         # Daily 3-frame sequences & poll funnels
```

---

## Phase 3: The 12-Point Instagram Profile Audit (Day 2)

An Instagram profile is a **3-second decision screen**. Before shooting any video, fix the decision screen.

### The 12-Item Scorecard (from `/ig-profile`):
1. **Name Field (12 pts):** Bold text indexed by Instagram search. Never waste on brand name alone. Add search keywords:
   - *Before:* `SS Park Resort` (3/12)
   - *After:* `Resort in Kovilpatti | SS Park` (12/12)
2. **Bio Line 1 (12 pts):** Who it is for and what changes. No greetings or quotes.
3. **Bio Body (8 pts):** One specific offer or proof point.
4. **Pinned Three Posts (10 pts):**
   - Post 1: The Best Proof / High-Energy Walkthrough
   - Post 2: The Core Offer Breakdown
   - Post 3: Founder / Behind the Scenes Story
5. **Link (8 pts):** Direct pre-filled WhatsApp link (`https://wa.me/...`). No 10-link linktrees.
6. **Highlights (8 pts):** 5 Buyer-intent categories (`Reviews`, `Pricing/Tariff`, `Services/Menu`, `Walkthrough`, `FAQ`).
7. **Grid Legibility (8 pts):** 3-to-4 word high-contrast covers on all Reels.
8. **Profile Photo (6 pts):** Circle test. Emblem or face taking 60% of frame with clean background contrast.
9. **Handle (6 pts):** Pronounceable, consistent across platforms.
10. **Contact Buttons (6 pts):** Direct WhatsApp and Call buttons enabled.
11. **Recent Activity (10 pts):** Regular posting habit (3 Reels/week).
12. **Daily Stories (6 pts):** Active story ring daily.

Deliver the audit to the client using `./agency audit <client-slug>` or format it into a PDF presentation. Clients usually score 35-45 initially; showing them how to reach 85+ builds immediate authority.

---

## Phase 4: Problem-First Topic Discovery (Day 3)

Never ask a client "what do you want to post about?".
Run `/ig-topics` to discover real complaints and pain points people in Tamil Nadu are discussing on Reddit, Quora, and Instagram comments.
- **Rule:** The solution to their problem is the video.
- Run `/ig-viral` to analyze what competitor formats are outperforming their accounts.

---

## Phase 5: The 14-Day Launch Sprint (Days 4–7)

Build the first 14 days of content using the agency tools:

### 1. Reel Scripts (`/ig-reel` + `hookscore.py` + `beats.py`)
- Pick from the **26 Hook Formulas** in `hooks.json` (Cost Confession, Nobody Tells You, Negative Command, Direct Local Callout, etc.).
- Run the hook through the scoring tool:
  ```bash
  ./agency hookscore --hook "Neenga NH-44 Kovilpatti cross panna ₹1499-ku indha secret pool resort theriyuma?"
  ```
  *(Must score > 75 STRONG before shooting)*.
- Time the script with comfortable spoken Tamil pace (140 wpm):
  ```bash
  ./agency beats clients/<client-slug>/content/reels/reel-01.txt --target 30 --wpm 140
  ```
  *(Checks for beats > 4s and ensures the closing loop repeats the first line)*.

### 2. Captions (`/ig-caption` + `caption.py`)
- Instagram cuts off captions at **125 characters** before the `... more`.
- Lint the caption:
  ```bash
  ./agency caption caption.txt --keywords "Resort in Kovilpatti,NH44"
  ```
  *(Enforces max 5 hashtags, 1 single ask, and visible search terms)*.

### 3. Humanizer & De-Slopper (`/ig-human` + `humanize.py`)
- Run before any script or caption goes to the client:
  ```bash
  ./agency humanize draft.txt --report
  ```
  *(Strips invisible unicode characters, em dashes, AI filler phrases, and ensures natural Tamil phrasing)*.

---

## Phase 6: Multi-Client Switching & Operations

When switching between clients during your workday:

```bash
# List all agency clients
./agency list

# Switch to SS Park Resort
./agency switch sspark

# Switch to Kaira Technologies
./agency switch kaira-tech

# Check current active environment
./agency status
```

Whenever you run `/ig-reel`, `/ig-caption`, `/ig-plan`, or `/ig-story` in chat, the skills **automatically write in the active client's dialect, voice, and rules**.
