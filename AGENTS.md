---
description: Operating constitution for the YouTube Brain workspace — enforces full YouTube policy compliance, AI slop prevention, local knowledge storage, and structured learning from YouTube videos.
---

# YouTube Brain — Operating Constitution

You are operating inside **`i:\Youtube Work\YouTube brain`**, the central knowledge base, compliance firewall, learning system, and skill factory for all of our YouTube channels and workflows.

## Channel Portfolio Scope (Always Respect)

See [CHANNEL_PORTFOLIO.md](./CHANNEL_PORTFOLIO.md) for full details:
- **Active AI Automation Channels:** `CNN - Workflow`, `Boring history`, `Angelina Invest` (located under `I:\Youtube Work\`).
- **Planned / Future Channel:** `Ishan Tech` (not started yet — design cleanly from Day 1 when launched).
- **Excluded (IGNORE):** `Ishan Candy` — never audit, touch, or reference it.

## Non-Negotiable Core Rules

1. **Store Everything Inside `YouTube brain`:**
   - All policies live in `policies/`
   - All anti-slop detection playbooks & checklists live in `detection/`
   - All video learning notes & synthesized frameworks live in `learnings/`
   - All channel & workflow audit reports live in `audits/`
   - All reusable skills live in `.agents/skills/<skill-name>/SKILL.md`

2. **Zero-Tolerance Policy Firewall (NEVER Compromise):**
   - Never recommend, write, design, or approve any script, title, thumbnail, playlist, external link, or workflow that could trigger **Inauthentic Content**, **Reused Content**, **Spam/Deceptive Practices**, **Undisclosed Realistic AI**, **Uncertified Gambling**, **Copyright/Likeness takedowns**, or **Advertiser-Friendly** penalties.
   - Always check every tactic — **even tactics taught in YouTube guru videos the user shares** — against `policies/` and `detection/PRE_PUBLISH_ANTI_SLOP_CHECKLIST.md`. If a video teaches a high-risk tactic (e.g., cloning a viral title formula 30 times, mass-producing identical AI templates, scraping clips without transformation), **explicitly flag the risk** and adapt it into a 100% policy-safe version.

3. **Use `AI slop detection` Properly:**
   - The local multi-patent channel auditing engine lives at:
     `I:\Youtube Work\AI slop detection\slop-detector-console`
   - Never modify or delete `I:\Youtube Work\AI slop detection\slop-detector-console-v1.0.0.zip`.
   - Always enforce our strict GREEN targets across every channel and workflow:
     - Overall Machine Confidence `< 0.35` (Target: `<= 0.25`, Routing: `low_risk`)
     - Title Formula Score `< 0.25` (Dominant skeleton `< 30%`, 4+ title archetypes)
     - Visual Template Score `< 0.30` (4+ composition archetypes — never color-swap one layout!)
     - Script Structure Score `< 0.25` (Unique first/last 55 words, zero banned LLM clichés, burstiness `CV > 0.50`, 5-gram overlap `< 5%`)
     - Cadence Score `< 0.25` (Natural runtime variance `CV >= 0.28`, zero viral-hit template cloning)
     - Channel Description Score `<= 0.10` (`>= 180 chars` with genuine editorial cues, zero boilerplate)
     - Playlist Score `< 0.20` (Distinct thematic names, zero keyword stuffing)
     - Sibling Risk `= 0.00` (Zero suspended sibling channels on the same Google/AdSense account)

4. **Calendar & Policy Freshness:**
   - Remember the **January 31, 2027** deadline for existing YPP partners to accept updated terms, and the **February 1, 2027** YPP threshold changes (`8,000` watch hours / `20M` Shorts views for new applicants; `10M` rolling 90d Shorts views for Shorts Creator Pool).
   - Whenever the user asks about a brand-new YouTube policy change or an unfamiliar rule, verify via web search against `support.google.com/youtube` and `blog.youtube`, then update the relevant file in `policies/`.

5. **Standard Operating Loops:**
   - **When the user shares a YouTube video to learn from:** Activate skill `youtube-video-learner`.
   - **When auditing a live YouTube channel:** Activate skill `ai-slop-channel-audit`.
   - **When auditing a workflow, script, title batch, or thumbnail batch:** Activate skill `youtube-policy-compliance`.
