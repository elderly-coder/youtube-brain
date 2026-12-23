# YouTube Policy Library — Master Index

> **Last Updated:** December 23, 2026  
> **Scope:** Complete, current YouTube Partner Program (YPP), Monetization, AI/Synthetic Media, Community Guidelines, Advertiser-Friendly, Copyright, and Enforcement rules.  
> **Rule #1 of YouTube Brain:** Every channel, script, title, thumbnail, playlist, external link, and production workflow MUST pass these policies AND the `AI slop detection` compliance thresholds before publishing.

---

## Urgent Calendar Alert (2026 -> 2027 Transition)

| Date | Milestone | Action Required |
| :--- | :--- | :--- |
| **January 31, 2027** | **Existing YPP Partner Terms Deadline** | All existing monetized channels affected by the 2027 YPP / Shorts / Premium Lite updates **must review and accept the updated YPP terms in YouTube Studio** to prevent monetization interruption. |
| **February 1, 2027** | **New YPP Ad-Revenue Entry Thresholds Take Effect** | New applicants for full YPP ad revenue need **1,000 subscribers** + **8,000 public long-form watch hours** (up from 4,000) OR **20M qualified Shorts views in 90 days** (up from 10M). Ongoing Shorts Creator Pool earning requires maintaining **10M Shorts views / rolling 90 days**. *(Existing YPP partners do NOT lose status if below the new entry bar; Fan Funding tier at 500 subs remains unchanged.)* |

---

## Policy Library Files

| File | Coverage | Primary Risk Prevented |
| :--- | :--- | :--- |
| [01_YPP_MONETIZATION_INAUTHENTIC_AND_REUSED.md](./01_YPP_MONETIZATION_INAUTHENTIC_AND_REUSED.md) | YPP eligibility (current + Feb 2027), **Inauthentic Content** (July 2025 rename + 2026 AI Slop crackdown), **Reused Content**, Shorts monetization, AdSense integrity, Channel-wide review & Sibling risk | YPP rejection, demonetization, "Inauthentic content" / "Reused content" removal, AdSense ban |
| [02_AI_SYNTHETIC_DISCLOSURE_AND_LIKENESS.md](./02_AI_SYNTHETIC_DISCLOSURE_AND_LIKENESS.md) | Mandatory Altered/Synthetic Content disclosure, C2PA/SynthID auto-detection, **AI-Assisted vs. AI-Slop boundary**, Likeness Detection, Synthetic Face/Voice Privacy takedowns | Misleading synthetic labels, auto-applied penalties, likeness/voice takedowns |
| [03_COMMUNITY_GUIDELINES_AND_SAFETY.md](./03_COMMUNITY_GUIDELINES_AND_SAFETY.md) | Full Community Guidelines: Spam/Deceptive Practices/Scams, Child Safety, Harassment, Hate Speech, Violence/Dangerous, Misinformation, Gambling/Skins/Social Casinos (2025–2026 updates), Privacy, Nudity, **Circumvention & Second Chance Program** | Community Guidelines strikes, instant channel termination, sibling account cascades |
| [04_ADVERTISER_FRIENDLY_AND_MONETIZATION_SAFETY.md](./04_ADVERTISER_FRIENDLY_AND_MONETIZATION_SAFETY.md) | Ad suitability self-certification, **July 2025 First-7s profanity update**, graphic gaming (8–15s vs 0–7s), EDSA/Public Interest updates, Paid Promotions & FTC disclosure, COPPA / Made for Kids | Yellow icons (limited ads), low RPM, FTC/COPPA regulatory exposure |
| [05_COPYRIGHT_FAIR_USE_AND_APPEALS.md](./05_COPYRIGHT_FAIR_USE_AND_APPEALS.md) | Copyright, Content ID, Fair Use vs. Reused Content trap, 7-day/21-day/30-day/90-day appeal & reapplication rules, **Video Appeal Blueprint & Production Evidence Archive** | Copyright strikes, failed YPP appeals, avoidable watch-hour loss from blind deletion |

---

## Quick Risk Triage Matrix (What Kills Channels Fastest)

| Threat Level | Violation Category | Typical Consequence | Prevention System in YouTube Brain |
| :--- | :--- | :--- | :--- |
| **EXISTENTIAL** | Spam, Deceptive Practices & Scams / Circumvention | Immediate channel termination (>85% of all YouTube channel removals); ban extends to sibling channels | `03_COMMUNITY_GUIDELINES_AND_SAFETY.md` + Account isolation rules |
| **EXISTENTIAL** | Child Safety / Copyright (3 strikes in 90 days) | Immediate termination (no Second Chance eligibility for copyright or severe safety violations) | `03_COMMUNITY_GUIDELINES_AND_SAFETY.md` + `05_COPYRIGHT_FAIR_USE_AND_APPEALS.md` |
| **CRITICAL** | **Inauthentic Content** (formerly Repetitious Content / AI Slop) | Full-channel YPP demonetization or rejection; **signal smearing** onto sibling channels on the same Google/AdSense account | `01_YPP_MONETIZATION_INAUTHENTIC_AND_REUSED.md` + `../detection/SLOP_DETECTOR_PLAYBOOK.md` |
| **CRITICAL** | **Reused Content** | Full-channel YPP demonetization or rejection (even with copyright permission!) | `01_YPP_MONETIZATION_INAUTHENTIC_AND_REUSED.md` + `05_COPYRIGHT_FAIR_USE_AND_APPEALS.md` |
| **HIGH** | Undisclosed Realistic AI / Synthetic Likeness Abuse | Forced labels, 48-hour privacy takedowns, escalating strikes/restrictions | `02_AI_SYNTHETIC_DISCLOSURE_AND_LIKENESS.md` |
| **HIGH** | Uncertified Gambling / Skin Betting / Social Casino Links or Mentions | Content removal, mandatory 18+ age-gating, channel penalties | `03_COMMUNITY_GUIDELINES_AND_SAFETY.md` |
| **MEDIUM** | Advertiser-Friendly Violations / Misclassified "Made for Kids" | Yellow icons (limited/no ads), disabled comments/memberships, severe RPM drop | `04_ADVERTISER_FRIENDLY_AND_MONETIZATION_SAFETY.md` |

---

## How Policies Connect to `AI slop detection`

YouTube does **not** enforce monetization policies by checking one video in isolation. YouTube evaluates the **entire channel and linked account hierarchy** (`Video -> Playlist -> Channel -> Account`).

- **Policies (`policies/`)** define *what* YouTube forbids and *why*.
- **Detection (`../detection/SLOP_DETECTOR_PLAYBOOK.md`)** operationalizes *how* YouTube's automated scale-detection models (S-CTS `Psi_A` / `Psi_C`) and human reviewer console (`US12432420B2`) actually detect violations across titles, thumbnails, transcripts, cadence, descriptions, playlists, and sibling channels.
- **Pre-Publish Gate (`../detection/PRE_PUBLISH_ANTI_SLOP_CHECKLIST.md`)** turns both into a mandatory pass/fail checklist for every workflow and video.

---

## Official Primary Sources (Always Verify Major Changes Here)

- YouTube Help Center (Policies & Safety): https://support.google.com/youtube
- YouTube Channel Monetization Policies: https://support.google.com/youtube/answer/1311392
- YouTube Spam, Deceptive Practices & Scams Policy: https://support.google.com/youtube/answer/2801973
- YouTube Official Blog (Policy & Leadership Updates): https://blog.youtube/
- YouTube Help — *Upcoming and recent ad guideline updates* (monthly changes)
