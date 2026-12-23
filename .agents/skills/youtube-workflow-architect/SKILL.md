---
name: youtube-workflow-architect
description: >-
  Design, audit, and refactor automated or AI-assisted YouTube production pipelines
  (`CNN - Workflow`, `Boring history`, `Angelina Invest`, future `Ishan Tech`) so they
  defeat Google S-CTS (2026/2027), US12432420B2 Reviewer Console flags, Reused Content,
  and sibling signal smearing while maximizing production craft and RPM.
---

# YouTube Automation Workflow Architect Skill

## Reference Files
- [2026_2027_ai_automation_master_playbook.md](../../../learnings/frameworks/2026_2027_ai_automation_master_playbook.md)
- [SLOP_DETECTOR_PLAYBOOK.md](../../../detection/SLOP_DETECTOR_PLAYBOOK.md)
- [01_YPP_MONETIZATION_INAUTHENTIC_AND_REUSED.md](../../../policies/01_YPP_MONETIZATION_INAUTHENTIC_AND_REUSED.md)
- [02_AI_SYNTHETIC_DISCLOSURE_AND_LIKENESS.md](../../../policies/02_AI_SYNTHETIC_DISCLOSURE_AND_LIKENESS.md)

## Non-Negotiable Architecture Standards for Every Automation Workflow

When designing or fixing ANY workflow codebase in `I:\Youtube Work\`, enforce ALL 10 invariants:

1. **Zero Fixed-Length Script Targets (Runtime `CV >= 0.28`):**
   - NEVER hardcode a single character/word target (e.g., `~12,000 chars` on every video -> creates `CV 0.06–0.10` duration lockstep!).
   - Require **4+ rotating runtime profiles** driven by topic depth (e.g., `8–11m`, `13–17m`, `19–24m`, `28–38m`).
2. **4-Step Research-First, Zero-Competitor-Rewrite Scripting:**
   - NEVER feed raw `competitor_transcript.txt` to an LLM to rewrite/reorganize! Use competitor transcripts ONLY to map **Coverage Gaps** (what they missed/got wrong) and build scripts from **primary-source research dossiers** + **Net Information Gain**.
   - Enforce a dedicated **De-Slop / Humanize Pass** that checks against `slop-detector-console`'s `AI_SLOP_MARKERS`, ensures burstiness `CV > 0.50`, eliminates recurring 5-grams (including verbatim repeated legal disclaimers and sign-offs!), and varies the first & last 55 words completely.
3. **Zero Single-Template Visual & Audio Lockstep:**
   - **Thumbnails:** Rotate `>= 4` genuinely distinct spatial composition templates (NEVER pass every video through one fixed chyron/border layout or `normalize_chyron_edge_to_edge()`!).
   - **Video Assembly:** Never reuse the exact same background music track, exact same 6.0-second metronomic transition interval, or exact same fixed intro/outro template card on 100% of uploads. Rotate copyright-clean music libraries/cues and vary pacing & visual transitions per episode seed.
   - **Hybrid Visuals Rule:** Avoid 100% AI-generated visuals across a full long-form video — mix in real archival imagery, custom animated data graphics/charts, or verified licensed stock footage alongside bespoke AI art.
4. **Zero Description Metadata Spam:**
   - NEVER paste raw comma-separated keyword walls inside YouTube descriptions (explicit YouTube Spam / Misleading Metadata violation!). Keep tags strictly in YouTube Studio's Tags field (`<= 500` chars).
5. **Sustainable Cadence Gate (`3–4` Flagship Uploads/Week):**
   - Disable unattended 4-hour spam schedulers and cap active channels at **12–16 high-craft uploads per 30 days** (`>= 48h` apart) to stay below S-CTS `Psi_A` velocity flags.
6. **Zero Cross-Channel Clone Overlap (`US10362349B1`):**
   - Never let two workflows cover the **same topic/story** or share identical Channel About descriptions, prompt skeletons, or editing cards. Each channel must own a completely distinct sub-niche, visual world, and voice.
7. **Voice Authenticity & Likeness Safety:**
   - Use studio/professional ElevenLabs voices (synthesized in small chunks for natural cadence) or a **written-consent private cloned voice**. Zero unauthorized real-person voice/face cloning.
8. **Mandatory Studio Metadata Sync:**
   - Ensure the local editorial `channel-description.txt` (`>= 180 chars` + editorial research cues, zero boilerplate) is actually pasted live into YouTube Studio!
   - Link real off-platform brand accounts (X, IG, FB, Pinterest, Website) in `Studio -> Customization -> Links`.
   - Toggle YouTube Studio **"Altered or synthetic content = Yes"** whenever photorealistic synthetic visuals depict real events/places/people.
9. **Mandatory Permanent Appeal-Proof Archive (`assets/appeal_proof/`):**
   - EVERY workflow's reset script MUST permanently preserve `assets/appeal_proof/<episode_slug>/` containing: research sources, script drafts, raw voiceover/music license proofs, NLE/edit plan timelines, and layered thumbnail files.
10. **Pre-Publish Automated Verification:**
    - Run `i:\Youtube Work\YouTube brain\detection\check_local_scripts.py` on local batches and `slop-detector-console` monthly on live channels to verify **Confidence `<= 0.25`** across the board.
