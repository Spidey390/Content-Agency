#!/usr/bin/env python3
"""
Content Agency Client Onboarding & Instagram Agent Manager
Powers onboarding, client switching, and content generation using the 16 merged Instagram skills.
"""

import sys
import os
import re
import json
import shutil
import argparse
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent
CLIENTS_DIR = BASE_DIR / "clients"
TEMPLATES_DIR = BASE_DIR / "templates"
ENGINE_DIR = BASE_DIR / ".engine" / "instagram-agent-skill-main"
SKILLS_DIR = ENGINE_DIR / "skills"

CLAUDE_IG_DIR = Path.home() / ".claude" / "instagram"
GEMINI_IG_DIR = Path.home() / ".gemini" / "instagram"
ACTIVE_FILE = CLIENTS_DIR / ".active_client"

# Color constants for terminal
class Style:
    BOLD = "\033[1m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    RED = "\033[91m"
    DIM = "\033[2m"
    RESET = "\033[0m"

def get_active_client():
    if ACTIVE_FILE.exists():
        client = ACTIVE_FILE.read_text().strip()
        if (CLIENTS_DIR / client).is_dir():
            return client
    return None

def set_active_client(client_slug):
    client_dir = CLIENTS_DIR / client_slug
    if not client_dir.is_dir():
        print(f"{Style.RED}Error: Client '{client_slug}' does not exist in {CLIENTS_DIR}.{Style.RESET}")
        return False

    voice_path = client_dir / "voice.md"
    if not voice_path.exists():
        print(f"{Style.RED}Error: Client '{client_slug}' missing voice.md.{Style.RESET}")
        return False

    ACTIVE_FILE.parent.mkdir(parents=True, exist_ok=True)
    ACTIVE_FILE.write_text(client_slug)

    # Ensure config dirs exist
    CLAUDE_IG_DIR.mkdir(parents=True, exist_ok=True)
    GEMINI_IG_DIR.mkdir(parents=True, exist_ok=True)

    # Update symlinks
    def safe_symlink(target, link_path):
        if link_path.is_symlink() or link_path.exists():
            link_path.unlink()
        link_path.symlink_to(target)

    # 1. voice.md
    safe_symlink(voice_path, CLAUDE_IG_DIR / "voice.md")
    safe_symlink(voice_path, GEMINI_IG_DIR / "voice.md")

    # 2. tamil-style.md
    tamil_style = TEMPLATES_DIR / "tamil-style.md"
    if tamil_style.exists():
        safe_symlink(tamil_style, CLAUDE_IG_DIR / "tamil-style.md")
        safe_symlink(tamil_style, GEMINI_IG_DIR / "tamil-style.md")

    # 3. plan.md (if client has one, otherwise remove stale link)
    plan_path = client_dir / "plan.md"
    if plan_path.exists():
        safe_symlink(plan_path, CLAUDE_IG_DIR / "plan.md")
        safe_symlink(plan_path, GEMINI_IG_DIR / "plan.md")
    else:
        for p in [CLAUDE_IG_DIR / "plan.md", GEMINI_IG_DIR / "plan.md"]:
            if p.is_symlink() or p.exists(): p.unlink()

    # 4. swipe.md (if client has one, otherwise remove stale link)
    swipe_path = client_dir / "swipe.md"
    if swipe_path.exists():
        safe_symlink(swipe_path, CLAUDE_IG_DIR / "swipe.md")
        safe_symlink(swipe_path, GEMINI_IG_DIR / "swipe.md")
    else:
        for p in [CLAUDE_IG_DIR / "swipe.md", GEMINI_IG_DIR / "swipe.md"]:
            if p.is_symlink() or p.exists(): p.unlink()

    return True

def cmd_list(args):
    print(f"\n{Style.BOLD}=== CONTENT AGENCY CLIENTS ==={Style.RESET}\n")
    if not CLIENTS_DIR.exists():
        print("No clients found.")
        return

    active = get_active_client()
    clients = [d for d in CLIENTS_DIR.iterdir() if d.is_dir() and not d.name.startswith((".", "_"))]

    if not clients:
        print("No onboarded clients yet. Run `./agency new <client_id>` to onboard.")
        return

    print(f"{'STATUS':<10} {'CLIENT ID':<16} {'NAME':<24} {'DIALECT':<18} {'HANDLE':<16}")
    print("-" * 88)

    for c in sorted(clients, key=lambda x: x.name):
        is_active = (c.name == active)
        status_tag = f"{Style.GREEN}* ACTIVE{Style.RESET}" if is_active else f"{Style.DIM}  idle  {Style.RESET}"

        # Parse voice.md metadata
        voice_file = c / "voice.md"
        name = c.name
        handle = "-"
        dialect = "neutral"
        if voice_file.exists():
            content = voice_file.read_text()
            m_name = re.search(r"-\s+\*\*Name:\*\*\s*(.*)", content)
            if m_name and m_name.group(1).strip():
                name = m_name.group(1).strip()
            m_handle = re.search(r"-\s+\*\*Handle:\*\*\s*(.*)", content)
            if m_handle and m_handle.group(1).strip():
                handle = m_handle.group(1).strip()
            m_dia = re.search(r"-\s+\*\*Dialect:\*\*\s*(.*)", content)
            if m_dia and m_dia.group(1).strip():
                dialect = m_dia.group(1).strip().split("/")[0].strip()

        print(f"{status_tag:<19} {c.name:<16} {name[:23]:<24} {dialect[:17]:<18} {handle[:15]:<16}")

    print(f"\n{Style.CYAN}Switch active client:{Style.RESET} ./agency switch <client_id>")
    print(f"{Style.CYAN}All 16 Instagram skills (/ig-reel, /ig-caption, etc.) automatically execute in the active client's voice.{Style.RESET}\n")

def cmd_switch(args):
    client_slug = args.client
    if set_active_client(client_slug):
        voice_path = CLIENTS_DIR / client_slug / "voice.md"
        content = voice_path.read_text()
        m_name = re.search(r"-\s+\*\*Name:\*\*\s*(.*)", content)
        name = m_name.group(1).strip() if m_name else client_slug
        m_handle = re.search(r"-\s+\*\*Handle:\*\*\s*(.*)", content)
        handle = m_handle.group(1).strip() if m_handle else "N/A"
        m_lang = re.search(r"-\s+\*\*Language:\*\*\s*(.*)", content)
        lang = m_lang.group(1).strip() if m_lang else "Tamil"
        m_dia = re.search(r"-\s+\*\*Dialect:\*\*\s*(.*)", content)
        dia = m_dia.group(1).strip() if m_dia else "neutral"

        print(f"\n{Style.GREEN}{Style.BOLD}✓ Switched active client to: {name} ({client_slug}){Style.RESET}")
        print(f"  • Handle:    {handle}")
        print(f"  • Language:  {lang}")
        print(f"  • Dialect:   {dia}")
        print(f"  • Linked:    {CLAUDE_IG_DIR / 'voice.md'}")
        print(f"\n{Style.YELLOW}All 16 Instagram skills are now live for {name}.{Style.RESET}")
        print(f"Try running:")
        print(f"  - `/ig-reel`     (writes Reel script matching {name}'s voice)")
        print(f"  - `/ig-caption`  (writes feed-linted caption with correct search terms)")
        print(f"  - `/ig-plan`     (plans the 7-day content schedule)")
        print(f"  - `/ig-topics`   (pulls pain-point topics for this niche)\n")

def cmd_status(args):
    active = get_active_client()
    print(f"\n{Style.BOLD}=== AGENCY ENVIRONMENT STATUS ==={Style.RESET}\n")
    if not active:
        print(f"{Style.YELLOW}No active client currently selected.{Style.RESET}")
        print("Run `./agency switch <client_id>` or `./agency new <client_id>`.")
        return

    client_dir = CLIENTS_DIR / active
    voice_path = client_dir / "voice.md"
    print(f"Active Client:   {Style.GREEN}{Style.BOLD}{active}{Style.RESET}")
    print(f"Client Folder:   {client_dir}")
    print(f"Voice Profile:   {voice_path} ({'EXISTS' if voice_path.exists() else 'MISSING'})")

    symlink_ok = (CLAUDE_IG_DIR / "voice.md").is_symlink() and (CLAUDE_IG_DIR / "voice.md").resolve() == voice_path.resolve()
    print(f"Claude Symlink:  {'✓ HEALTHY' if symlink_ok else '✗ BROKEN'} -> {CLAUDE_IG_DIR / 'voice.md'}")

    gemini_symlink_ok = (GEMINI_IG_DIR / "voice.md").is_symlink() and (GEMINI_IG_DIR / "voice.md").resolve() == voice_path.resolve()
    print(f"Gemini Symlink:  {'✓ HEALTHY' if gemini_symlink_ok else '✗ BROKEN'} -> {GEMINI_IG_DIR / 'voice.md'}")

    reels_count = len(list((client_dir / "content" / "reels").glob("*.md"))) if (client_dir / "content" / "reels").exists() else 0
    print(f"Reels Drafted:   {reels_count}")
    print(f"Has Audit:       {'YES' if (client_dir / 'audit.md').exists() else 'NO'}")
    print(f"Has Plan:        {'YES' if (client_dir / 'plan.md').exists() else 'NO'}\n")

def cmd_new(args):
    client_slug = re.sub(r"[^a-z0-9_-]", "", args.client.lower().replace(" ", "-"))
    client_dir = CLIENTS_DIR / client_slug

    if client_dir.exists():
        print(f"{Style.RED}Error: Client '{client_slug}' already exists at {client_dir}.{Style.RESET}")
        return

    print(f"\n{Style.BOLD}=== ONBOARDING NEW CLIENT: {client_slug} ==={Style.RESET}\n")

    # Collect details (from args or prompt if interactive)
    name = args.name or client_slug.replace("-", " ").title()
    handle = args.handle or f"@{client_slug.replace('-', '')}"
    niche = args.niche or "Local Business / Creator"
    audience = args.audience or "Tamil-speaking audience in Tamil Nadu looking for solutions"
    dialect = args.dialect or "neutral"
    script_mode = args.script or "tanglish"
    offer = args.offer or "Consultation / Booking / Product"
    proof = args.proof or "500+ happy clients, ₹10L+ results"
    cta = args.cta or "BOOK"

    if args.interactive:
        print(f"{Style.CYAN}Answer quick onboarding questions (press Enter to keep default):{Style.RESET}")
        val = input(f"Client Display Name [{name}]: ").strip()
        if val: name = val
        val = input(f"Instagram Handle [{handle}]: ").strip()
        if val: handle = val
        val = input(f"Niche/Industry [{niche}]: ").strip()
        if val: niche = val
        val = input(f"Target Audience [{audience}]: ").strip()
        if val: audience = val
        val = input(f"Dialect (neutral / Chennai / Kongu / Madurai / Tanglish urban) [{dialect}]: ").strip()
        if val: dialect = val
        val = input(f"Script (tanglish / tamil / both) [{script_mode}]: ").strip()
        if val: script_mode = val
        val = input(f"What they sell/offer [{offer}]: ").strip()
        if val: offer = val
        val = input(f"Proof points / verified numbers [{proof}]: ").strip()
        if val: proof = val
        val = input(f"Keyword CTA [{cta}]: ").strip()
        if val: cta = val

    # Create folder structure
    (client_dir / "content" / "reels").mkdir(parents=True, exist_ok=True)
    (client_dir / "content" / "carousels").mkdir(parents=True, exist_ok=True)
    (client_dir / "content" / "stories").mkdir(parents=True, exist_ok=True)
    (client_dir / "assets").mkdir(parents=True, exist_ok=True)

    # 1. Generate voice.md
    voice_content = f"""# voice.md — {name}

## Language (South Indian Tamil style is default)
- **Language:** Tamil
- **Script:** {script_mode}
- **Dialect:** {dialect}
- **How I address viewers:** neenga (respectful)
- **Words I say in Tamil, words I keep in English:** I say romba, venum, sollunga; keep professional & tech terms in English
- **Words I would never say:** bookish Tamil (ennave, mattrum, illai), vulgar slang
- **Region I am talking to:** Tamil Nadu and Tamil diaspora

## Who I am
- **Name:** {name}
- **Handle:** {handle}
- **What I do, in one sentence:** Helping our target audience with {niche}
- **Who I am talking to:** {audience}
- **My niche, in one line:** {niche}
- **What I sell:** {offer}

## What I sound like
- **Three of my own reels or captions that sound most like me:**
  1. "Deepavali-ku pattasaa dhaan patha vaikkanum… aduppa illa! Unga festival special naanga ready pannidrom."
  2. "Romba simple formula: Client kitta delivery date solradhukkum approval kekkuradhukkum neraiya difference irukku."
  3. "Indha oru mistake unga business-la daily ₹1,000s waste pannudhu."
- **On camera I am:** calm, direct, confident, helpful
- **Words I actually use:** romba, correct, exactly, kandippa, super
- **Words I would never say out loud:** mokka, waste, nanbargale (no greetings)
- **Do I swear:** no
- **Emoji in captions:** one, rarely
- **Face on camera:** sometimes
- **Voiceover or to-camera:** both
- **Pace:** 140 wpm (comfortable spoken Tamil pace)

## My positions
Three to five things I believe that some of my audience does not:
1. Artificial AI slop kills customer trust; real team, real stories and genuine proof win every single time.
2. An Instagram profile is a decision screen, not an art gallery — if a stranger can't understand what you sell in 3 seconds, they scroll.
3. Chasing 1M views from non-buyers is worthless; 1,000 qualified local views that turn into WhatsApp DMs builds a sustainable business.

## Off limits
- **Topics I do not post about:** politics, religion, unverified sensational gossip
- **Clients, numbers or names I cannot say publicly:** non-disclosed contracts, private phone numbers
- **Claims I am not allowed to make:** 100% guaranteed overnight miracles

## Proof I can use
- {proof}
- Real customer transformations and verified reviews
- On-time delivery track record

## The ask
- **My keyword CTA, if I use one:** {cta}
- **What the keyword sends them:** Free blueprint, price tariff, or direct WhatsApp booking link
- **Where my link goes:** WhatsApp direct chat link
"""
    (client_dir / "voice.md").write_text(voice_content)

    # 2. Generate onboarding intake record
    intake_content = f"""# Client Onboarding Intake Record: {name}

- **Date Onboarded:** Today
- **Client Slug:** `{client_slug}`
- **Brand / Person:** {name} ({handle})
- **Niche:** {niche}
- **Target Audience:** {audience}
- **Offer / Products:** {offer}
- **Key Differentiator:** Authentic local presence in {dialect} Tamil / Tanglish
- **Core Proof Numbers:** {proof}
- **Primary CTA Keyword:** `{cta}`
- **Conversion Goal:** Direct WhatsApp enquiries & high-ticket bookings

### Next Steps in Agency Pipeline:
1. Run `./agency audit {client_slug}` to generate 12-point Instagram profile audit.
2. Run `/ig-topics` to discover 10 problem-first content angles.
3. Run `./agency sprint {client_slug}` to generate 14-day launch sprint.
4. Shoot first 3 Reels using hookscore-validated hooks (>80 score).
"""
    (client_dir / "onboarding-intake.md").write_text(intake_content)

    # 3. Generate initial audit template
    audit_content = f"""# Instagram Profile Audit: {handle}
**Client:** {name} | **Agency Audit Date:** Initial Intake

## 1. Executive Summary
An Instagram profile is a 3-second decision screen. When a stranger discovers a Reel on the Explore feed, they give the profile about 3 seconds to answer:
1. *Is this relevant to me?*
2. *What exactly do they offer?*
3. *How do I book or buy?*

## 2. 12-Part Rubric Scorecard (Target: 80+/100)
| Item | Max Pts | Current | What Is Holding It Back | Actionable Fix |
| --- | --- | --- | --- | --- |
| Name Field | 12 | 3 | Wasted on brand name only | Add search keywords (e.g. "{niche} | {name}") |
| Bio Line 1 | 12 | 4 | Generic tagline / greeting | Clear statement of who it helps and the transformation |
| Bio Body | 8 | 3 | Missing proof or offer | Add 1 verified outcome ({proof}) |
| Pinned 3 | 10 | 2 | Random high-view posts | Pin: 1 Walkthrough/Proof, 1 Offer, 1 Personal Story |
| Link | 8 | 4 | Plain website link | Pre-filled WhatsApp direct booking link |
| Highlights | 8 | 3 | Generic or messy covers | 5 Intent Highlights: Reviews, Pricing, Menu/Services, Process, FAQ |
| Grid Legibility | 8 | 3 | Random cover frames | 3-to-4 word bold legible covers on every Reel |
| Photo | 6 | 4 | Fails circle contrast test | High contrast emblem or face taking 60% of circle |
| Handle | 6 | 5 | Good readability | Keep {handle} consistent |
| Contact Buttons | 6 | 4 | Missing direct WhatsApp | Add WhatsApp button directly in profile action buttons |
| Recent Activity | 10 | 4 | Inconsistent posting gap | Commit to 3 high-value Reels/week |
| Story Presence | 6 | 2 | No daily story habit | 3-frame daily story sequence (Hook, Value, Poll/DM) |
| **TOTAL** | **100** | **41** | **Current State** | **Target After Fix: 88+/100** |

## 3. Recommended Bio Rewrite
```
{name.upper()}
📍 Tamil Nadu | {niche}
🎯 {offer}
⭐ {proof}
👇 Tap link below to book / enquire:
```
"""
    (client_dir / "audit.md").write_text(audit_content)

    # 4. Generate starter topics.md
    topics_content = f"""# Content Topic Bank: {name} ({niche})

## Core Content Pillars
1. **Myth Busting & Common Mistakes:** What everyone in {niche} gets wrong.
2. **Behind-the-Scenes & Authenticity:** Real people, real process, zero AI slop.
3. **Problem-First Solutions:** Answering specific complaints from customers in Tamil Nadu.
4. **Client Proof & Case Studies:** Demonstrating real numbers ({proof}).
5. **Direct Offer & Call-to-Action:** Clear instructions to comment `{cta}` for details.

## First 6 Reel Concepts:
1. **Hook Formula 1 (Cost Confession):** "Indha oru mistake unga business-la daily ₹1,000s waste pannudhu."
2. **Hook Formula 2 (Negative Command):** "Inime {niche}-ku AI generic slop videos post pannadheenga."
3. **Hook Formula 3 (Nobody Tells You):** "Nobody tells you that {niche}-la 90% per indha simple step miss panraanga."
4. **Hook Formula 4 (The Replacement):** "Inime manual hours waste panna venaam, indha simple framework use pannunga."
5. **Hook Formula 5 (The Audit/Proof):** "En kitta vara clients ellarum kekkura ore question idhudhaan."
6. **Hook Formula 6 (Direct Local Callout):** "Neenga Tamil Nadu-la {niche} theditu irukkeengala? Stop scrolling."
"""
    (client_dir / "topics.md").write_text(topics_content)

    # 5. Generate starter plan.md
    plan_content = f"""# 14-Day Content Launch Sprint: {name}

| Day | Format | Topic / Angle | Hook | CTA |
| --- | --- | --- | --- | --- |
| Day 1 | Reel | Problem & Agitation | "Indha mistake unga money-ah waste pannudhu" | Comment `{cta}` |
| Day 2 | Story | Poll: "What is your biggest roadblock?" | Sticker Poll | DM reply |
| Day 3 | Carousel | 5 Steps to solve this problem | "Swipe to see the exact blueprint" | Save post |
| Day 5 | Reel | Behind the Scenes / Case Study | "{proof} — Here is how we did it" | Comment `{cta}` |
| Day 7 | Story | Client FAQ & direct answer | Question box | DM |
| Day 8 | Reel | Contrarian truth | "Why popular advice in {niche} is wrong" | Share with founder |
| Day 10 | Carousel | The Comparison: Method A vs Method B | "Before vs After breakdown" | Save |
| Day 12 | Reel | Offer breakdown | "Here is what you get when you work with us" | Comment `{cta}` |
| Day 14 | Post-Mortem | Review top performing reel, double down | - | - |
"""
    (client_dir / "plan.md").write_text(plan_content)

    # Automatically switch to the newly created client
    set_active_client(client_slug)

    print(f"{Style.GREEN}{Style.BOLD}✓ Client workspace created successfully at:{Style.RESET} {client_dir}")
    print(f"  • voice.md:            Configured with {dialect} Tamil / Tanglish")
    print(f"  • onboarding-intake.md: Generated client profile")
    print(f"  • audit.md:            12-part profile audit template ready")
    print(f"  • topics.md:           6 problem-first Reel concepts")
    print(f"  • plan.md:             14-day Launch Sprint calendar")
    print(f"  • content/:            Directories for reels, carousels, stories")
    print(f"\n{Style.GREEN}✓ Switched active client to: {client_slug}{Style.RESET}")
    print(f"\n{Style.CYAN}Next step:{Style.RESET} Run `/ig-reel` in chat to write the first Reel script for {name}!\n")

def cmd_audit(args):
    client_slug = args.client or get_active_client()
    if not client_slug:
        print(f"{Style.RED}Error: No client specified and no active client.{Style.RESET}")
        return
    client_dir = CLIENTS_DIR / client_slug
    audit_file = client_dir / "audit.md"
    if not audit_file.exists():
        print(f"{Style.YELLOW}No audit.md found for {client_slug}. Run `./agency new {client_slug}` first.{Style.RESET}")
        return
    print(f"\n{Style.BOLD}=== INSTAGRAM PROFILE AUDIT: {client_slug} ==={Style.RESET}\n")
    print(audit_file.read_text())

def cmd_sprint(args):
    client_slug = args.client or get_active_client()
    if not client_slug:
        print(f"{Style.RED}Error: No client specified and no active client.{Style.RESET}")
        return
    client_dir = CLIENTS_DIR / client_slug
    plan_file = client_dir / "plan.md"
    if not plan_file.exists():
        print(f"{Style.YELLOW}No plan.md found for {client_slug}.{Style.RESET}")
        return
    print(f"\n{Style.BOLD}=== 14-DAY LAUNCH SPRINT: {client_slug} ==={Style.RESET}\n")
    print(plan_file.read_text())

# Tool execution wrappers
def run_tool(script_path, args_list):
    if not script_path.exists():
        print(f"{Style.RED}Tool not found at: {script_path}{Style.RESET}")
        return 1
    import subprocess
    cmd = [sys.executable, str(script_path)] + args_list
    return subprocess.run(cmd).returncode

def cmd_hookscore(args):
    tool = SKILLS_DIR / "ig-reel" / "hookscore.py"
    if args.hook:
        sys.exit(run_tool(tool, ["--hook", args.hook]))
    elif args.file:
        sys.exit(run_tool(tool, [args.file]))
    else:
        print("Provide either --hook 'text' or a path to hooks.txt")

def cmd_beats(args):
    tool = SKILLS_DIR / "ig-reel" / "beats.py"
    extra = []
    if args.target:
        extra.extend(["--target", str(args.target)])
    if args.wpm:
        extra.extend(["--wpm", str(args.wpm)])
    sys.exit(run_tool(tool, [args.script] + extra))

def cmd_caption(args):
    tool = SKILLS_DIR / "ig-caption" / "caption.py"
    extra = []
    if args.keywords:
        extra.extend(["--keywords", args.keywords])
    sys.exit(run_tool(tool, [args.file] + extra))

def cmd_humanize(args):
    tool = SKILLS_DIR / "ig-human" / "humanize.py"
    extra = ["--report"] if args.report else []
    sys.exit(run_tool(tool, [args.file] + extra))

def cmd_detect(args):
    tool = SKILLS_DIR / "ig-human" / "detect.py"
    sys.exit(run_tool(tool, [args.file]))

def main():
    parser = argparse.ArgumentParser(description="Content Agency Client Onboarding & Instagram Agent Manager")
    subparsers = parser.add_subparsers(dest="command", help="Agency command to run")

    # list
    subparsers.add_parser("list", help="List all onboarded clients and show active status")

    # switch
    p_switch = subparsers.add_parser("switch", help="Switch active client for all 16 skills")
    p_switch.add_argument("client", help="Client slug (folder name in clients/)")

    # status / active
    subparsers.add_parser("status", help="Show current active client and symlink health")
    subparsers.add_parser("active", help="Alias for status")

    # new
    p_new = subparsers.add_parser("new", help="Onboard a new client")
    p_new.add_argument("client", help="Client slug (e.g. madurai-bakes, kovilpatti-silk)")
    p_new.add_argument("--name", help="Display name")
    p_new.add_argument("--handle", help="Instagram @handle")
    p_new.add_argument("--niche", help="Client niche/industry")
    p_new.add_argument("--audience", help="Target audience description")
    p_new.add_argument("--dialect", default="neutral", help="Tamil dialect (neutral/Chennai/Kongu/Madurai/Tanglish urban)")
    p_new.add_argument("--script", default="tanglish", help="Script mode (tanglish/tamil/both)")
    p_new.add_argument("--offer", help="What they sell")
    p_new.add_argument("--proof", help="Key numbers or outcomes")
    p_new.add_argument("--cta", default="BOOK", help="Keyword CTA")
    p_new.add_argument("-i", "--interactive", action="store_true", help="Interactive intake prompt")

    # audit
    p_audit = subparsers.add_parser("audit", help="Display or generate 12-point Instagram profile audit")
    p_audit.add_argument("client", nargs="?", help="Client slug (default: active client)")

    # sprint
    p_sprint = subparsers.add_parser("sprint", help="Display 14-day Launch Sprint")
    p_sprint.add_argument("client", nargs="?", help="Client slug (default: active client)")

    # hookscore
    p_hook = subparsers.add_parser("hookscore", help="Score a Reel hook using the 26 formulas engine")
    p_hook.add_argument("--hook", help="Single hook text to score")
    p_hook.add_argument("file", nargs="?", help="File containing hooks to score")

    # beats
    p_beats = subparsers.add_parser("beats", help="Time a Reel script and generate beat sheet")
    p_beats.add_argument("script", help="Path to script file")
    p_beats.add_argument("--target", type=float, default=30.0, help="Target duration in seconds")
    p_beats.add_argument("--wpm", type=float, default=140.0, help="Words per minute (Tamil default: 140)")

    # caption
    p_cap = subparsers.add_parser("caption", help="Lint an Instagram caption for 125-char cutoff and hashtags")
    p_cap.add_argument("file", help="Path to caption file")
    p_cap.add_argument("--keywords", help="Comma-separated keywords")

    # humanize
    p_hum = subparsers.add_parser("humanize", help="Clean AI slop and invisible Unicode markers")
    p_hum.add_argument("file", help="Path to text draft")
    p_hum.add_argument("--report", action="store_true", help="Print detailed change report")

    # detect
    p_det = subparsers.add_parser("detect", help="Score AI detection metrics")
    p_det.add_argument("file", help="Path to text draft")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    commands = {
        "list": cmd_list,
        "switch": cmd_switch,
        "status": cmd_status,
        "active": cmd_status,
        "new": cmd_new,
        "audit": cmd_audit,
        "sprint": cmd_sprint,
        "hookscore": cmd_hookscore,
        "beats": cmd_beats,
        "caption": cmd_caption,
        "humanize": cmd_humanize,
        "detect": cmd_detect,
    }

    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
