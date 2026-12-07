---
name: agency-client-onboard
description: Onboard a new Instagram client for the content agency using instagram-agent-skill-tamil-merged, calibrate voice.md in spoken Tamil/Tanglish, run 12-point profile audit, generate 14-day launch sprint, and switch active client.
---

# Content Agency Client Onboarding Skill

Use this skill whenever the user says:
- "Onboard a new client"
- "Add client [name]"
- "Switch to client [name]"
- "Audit client [name]"
- "Write content for client [name]"

## The Agency Engine CLI
The agency provides an integrated CLI located in the workspace:
`./agency` (or `python3 agency.py`)

### Common Operations:

1. **List all clients:**
   ```bash
   ./agency list
   ```

2. **Switch active client:**
   ```bash
   ./agency switch <client_id>
   ```
   *This automatically updates `~/.claude/instagram/voice.md` and `~/.gemini/instagram/voice.md` to point to the client's `voice.md`. All 16 Instagram skills will now write in this client's voice.*

3. **Onboard a new client:**
   ```bash
   ./agency new <client_id> --name "Name" --handle "@handle" --niche "Niche" --dialect "neutral/Chennai/Kongu/Madurai" --proof "Numbers" --cta "KEYWORD"
   ```

4. **Score a Reel Hook (26 formulas):**
   ```bash
   ./agency hookscore --hook "Neenga NH-44 Kovilpatti cross panna ₹1499-ku indha secret pool resort theriyuma?"
   ```

5. **Time a Script & Check Loop:**
   ```bash
   ./agency beats path/to/script.txt --target 30 --wpm 140
   ```

6. **Lint Caption (125-char cutoff):**
   ```bash
   ./agency caption path/to/caption.txt --keywords "keyword1,keyword2"
   ```

7. **Clean AI Slop & Invisible Unicode:**
   ```bash
   ./agency humanize path/to/draft.txt --report
   ```

## Client Onboarding Steps:
1. Review the client intake in `onboarding/INTAKE_FORM_TAMIL_ENGLISH.md`.
2. Generate client profile in `clients/<client_id>/voice.md`.
3. Ensure Spoken Tamil (`பேச்சுத் தமிழ்`) register is used per `templates/tamil-style.md`.
4. Audit current profile against the 12-item rubric in `clients/<client_id>/audit.md`.
5. Map problem-first topics and 14-day content sprint in `clients/<client_id>/plan.md`.
6. Switch to the client using `./agency switch <client_id>` and trigger `/ig-reel` for the first video.
