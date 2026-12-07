# Content Agency Hub — Instagram Client Onboarding System
*Powered by `instagram-agent-skill-tamil-merged` — South Indian Spoken Tamil & Tanglish Engine*

Welcome to the Content Agency operating workspace. This system is purpose-built for creators and agency owners to onboard and manage multiple Instagram clients across Tamil Nadu and the Tamil diaspora with zero AI slop and 100% authentic voice calibration.

---

## ⚡ Quick Start: 3 Essential Commands

```bash
# 1. View all onboarded clients and see who is currently active
./agency list

# 2. Switch active client (instantly re-points all 16 skills to this client's voice)
./agency switch <client_id>

# 3. Onboard a brand new client in under 60 seconds
./agency new madurai-bakes \
  --name "Madurai Bakes" \
  --handle "@maduraibakes" \
  --niche "Custom Cakes & Pastries" \
  --dialect "Madurai" \
  --proof "1,200+ birthday cakes delivered in Madurai" \
  --cta "CAKE"
```

---

## 🏢 Onboarded Clients in this Agency

| # | Client ID | Brand Name | Handle | Location & Niche | Primary CTA | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **`vs-family-dental`** | VS Family Dental | `@vsfamilydental` | Thoothukudi • Complete Family Dental Care | `SMILE` / Call 6383074821 | Active |
| 2 | **`the-taste-of-7`** | The Taste of 7 | `@the_tasteof7` | Kovilpatti • Multi-Cuisine Family Dining | `TABLE` / Call 94872 39111 | Ready |
| 3 | **`vpk-foods`** | VPK Foods | `@vpkfoods` | Kovilpatti • GI-Tagged Kadalai Mittai & Snacks | `SNACK` / vpkfoods.in | Ready |
| 4 | **`jj-avenue-trichy`**| JJ Avenue Real Estate | `@jj_avenue_trichy` | Trichy • DTCP & RERA Approved Plots | `PLOT` / Call 6383920147 | Ready |
| 5 | **`pasumai-palangal`**| Pasumai Palangal | `@pasumaipalangal` | Thoothukudi • Premium & Imported Fresh Fruits | `FRUIT` / pasumaipalangal.com | Ready |
| 6 | **`benil-industries`**| Benil Industries | `@benil__industries` | Chennai • Premium Soundproof uPVC Windows | `UPVC` / Call 9092714442 | Ready |
| 7 | **`mahesh-jewellers`**| Mahesh Jewellers | `@maheshjewellerstvm`| Thiruvengadam • 916 HUID Gold (Since 1970) | `GOLD` / Store Visit & DM | Ready |
| 8 | **`surya-promoters`** | Surya Promoters | `@surya_promoters_madurai` | Madurai • DTCP Residential Plots & Sites | `LAND` / DM Enquiry | Ready |
| 9 | **`kaira-technologies`**| Kaira Technologies | `@kaira_technologies_` | Pan-India / South TN • Performance Marketing | `LEADS` / Call 6383076001 | Ready |
| 10 | **`dinesh-furniture-mart`**| Dinesh Furniture Mart | `@dinesh_furniture_mart` | Kavalkinaru • Wooden & Steel Furniture | `WOOD` / Call 9443486465 | Active |

To activate any client across all 16 skills:
```bash
./agency switch <client_id>
```

---

## 📂 Workspace Structure

```text
Content Agency/
├── agency                     # Executable bash CLI runner
├── agency.py                  # Core agency automation & switcher engine
├── templates/
│   ├── voice.md               # Standard voice template
│   ├── voice-tamil.md         # Tamil localized voice template
│   └── tamil-style.md         # Spoken Tamil & Tanglish grammar & code-switch guide
├── onboarding/
│   ├── CLIENT_ONBOARDING_PLAYBOOK.md   # Step-by-step agency master SOP
│   ├── INTAKE_FORM_TAMIL_ENGLISH.md    # Ready-to-send bilingual WhatsApp questionnaire
│   └── DELIVERABLES_CHECKLIST.md       # 14-day client delivery roadmap
├── clients/
│   ├── _template/             # Clean boilerplate for manual client setup
│   └── <client_id>/           # Client folders created via `./agency new <client_id>`
│       ├── voice.md           # Spoken Tamil/Tanglish calibrated profile
│       ├── onboarding-intake.md # Discovery record
│       ├── audit.md           # 12-point profile audit
│       ├── topics.md          # Problem-first topics bank
│       ├── plan.md            # 14-day Launch Sprint calendar
│       └── content/           # Ready-to-shoot reels, carousels, stories
└── .engine/
    └── instagram-agent-skill-main/  # Python scoring & linting tools
```

---

## 🔄 How Client Switching Works

When you run:
```bash
./agency switch <client_id>
```
The agency engine automatically updates the active symlinks in:
- `~/.claude/instagram/voice.md` ➔ `clients/<client_id>/voice.md`
- `~/.gemini/instagram/voice.md` ➔ `clients/<client_id>/voice.md`
- `~/.claude/instagram/plan.md` ➔ `clients/<client_id>/plan.md`
- `~/.claude/instagram/swipe.md` ➔ `clients/<client_id>/swipe.md`

Now, whenever you run any of the **16 Instagram Skills** (`/ig-reel`, `/ig-caption`, `/ig-plan`, `/ig-topics`, etc.) in chat, the AI reads that specific client's tone, dialect, forbidden words, positions, proof numbers, and conversion keyword.

---

## 🛠️ Agency CLI Commands Reference

| Command | What it does | Example |
| --- | --- | --- |
| `./agency list` | Shows all onboarded clients and highlights active one | `./agency list` |
| `./agency switch <id>` | Switches active client for all 16 skills | `./agency switch client-name` |
| `./agency status` | Verifies symlink health and active voice profile | `./agency status` |
| `./agency new <id>` | Creates client workspace, voice.md, audit, and plan | `./agency new client-name` |
| `./agency audit <id>` | Displays client's 12-point Instagram profile audit | `./agency audit client-name` |
| `./agency sprint <id>` | Displays the 14-day Launch Sprint calendar | `./agency sprint client-name` |
| `./agency hookscore` | Scores Reel hook against 26 formulas (0-100) | `./agency hookscore --hook "..."` |
| `./agency beats` | Times script and checks static beats (>4s) & loop | `./agency beats script.txt --target 30` |
| `./agency caption` | Lints caption for 125-char cutoff and max 5 hashtags | `./agency caption cap.txt --keywords "..."` |
| `./agency humanize` | Strips AI slop and invisible Unicode characters | `./agency humanize draft.txt --report` |
| `./agency detect` | Scores AI detection probability | `./agency detect draft.txt` |

---

## 🎯 The 16 Integrated Instagram Skills

| Skill Command | Agency Use Case During Onboarding |
| --- | --- |
| `/ig-profile` | Scores client's current profile out of 100 on a 12-part rubric and rewrites bio & name field. |
| `/ig-audit` | Audits past posts to identify what failed and why. |
| `/ig-topics` | Pulls real client problems from Reddit/Quora/Insta in Tamil Nadu. |
| `/ig-viral` | Reverse engineers viral competitor reels outperforming their accounts. |
| `/ig-reel` | Writes ready-to-shoot scripts using 26 hook formulas with timed beat sheets. |
| `/ig-caption` | Writes feed-tested captions showing the 125-char cutoff before `... more`. |
| `/ig-carousel` | Slide-by-slide copy for educational swipe posts. |
| `/ig-plan` | Builds the 14-day or weekly posting schedule. |
| `/ig-story` | 3-frame daily story sequences that funnel viewers into DMs. |
| `/ig-dm` | High-converting keyword delivery responses and follow-ups. |
| `/ig-reply` | First 60-minute comment replies categorized by lead intent. |
| `/ig-human` | Strips AI slop, em dashes, and invisible watermarks before client sees it. |
| `/ig-storyline`| Turns dry client tips into emotional Before/After stories. |
| `/ig-repurpose`| Cuts long YouTube/webinar/client interview videos into reels. |
| `/ig-research` | Collects primary source facts and verified statistics. |
| `/ig-comment` | High-value outbound comments for the client's daily engagement round. |
