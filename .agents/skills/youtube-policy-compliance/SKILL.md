---
name: youtube-policy-compliance
description: >-
  Audit any YouTube channel, production workflow, script, title batch, thumbnail batch,
  external link, or sponsor integration against YouTube's latest 2025-2026+ policies
  (Inauthentic Content, Reused Content, AI Disclosure & Likeness, Community Guidelines,
  Gambling, Advertiser-Friendly, COPPA, Copyright) and our Anti-Slop Guardrails.
  Use whenever creating, reviewing, or refactoring YouTube content or workflows.
---

# YouTube Policy & Workflow Compliance Audit Skill

## Reference Files (Load Relevant Files Before Reviewing)
- Policy Master Index: [00_POLICY_INDEX.md](../../../policies/00_POLICY_INDEX.md)
- YPP, Inauthentic & Reused Content: [01_YPP_MONETIZATION_INAUTHENTIC_AND_REUSED.md](../../../policies/01_YPP_MONETIZATION_INAUTHENTIC_AND_REUSED.md)
- AI Disclosure & Likeness: [02_AI_SYNTHETIC_DISCLOSURE_AND_LIKENESS.md](../../../policies/02_AI_SYNTHETIC_DISCLOSURE_AND_LIKENESS.md)
- Community Guidelines & Safety: [03_COMMUNITY_GUIDELINES_AND_SAFETY.md](../../../policies/03_COMMUNITY_GUIDELINES_AND_SAFETY.md)
- Advertiser-Friendly & COPPA: [04_ADVERTISER_FRIENDLY_AND_MONETIZATION_SAFETY.md](../../../policies/04_ADVERTISER_FRIENDLY_AND_MONETIZATION_SAFETY.md)
- Copyright, Fair Use & Appeals: [05_COPYRIGHT_FAIR_USE_AND_APPEALS.md](../../../policies/05_COPYRIGHT_FAIR_USE_AND_APPEALS.md)
- Pre-Publish Anti-Slop Gate: [PRE_PUBLISH_ANTI_SLOP_CHECKLIST.md](../../../detection/PRE_PUBLISH_ANTI_SLOP_CHECKLIST.md)

## Audit Procedure

### Step 1: Identify Scope
Determine whether we are auditing:
1. A **single video asset** (script, title, thumbnail, audio/visual plan)
2. A **batch of uploads** (last 10–30 titles, thumbnails, scripts, runtimes)
3. A **full production workflow** (prompts, n8n/Python automation, templates, editing pipeline, asset sources)

### Step 2: Run the 6-Layer Policy Firewall
Evaluate the target systematically against every layer:
1. **Inauthentic Content Risk (Template / AI-Slop Audit):**
   - Check prompts/scripts for rigid skeletons (`hook -> build -> twist -> outro`), identical openings/closings (first & last 55 words), recurring 5-grams, low sentence burstiness (`CV < 0.48`), and the 25 banned `AI_SLOP_MARKERS` listed in [SLOP_DETECTOR_PLAYBOOK.md](../../../detection/SLOP_DETECTOR_PLAYBOOK.md).
   - Check title generation logic for fill-in-the-blank formulas, repeated 3-word prefixes / 2-word suffixes, or ALL-CAPS shock-verb templates.
   - Check thumbnail generation logic for fixed layout geometry (remember: swapping only colors does NOT pass OpenCV layout correlation!).
   - Check runtime targeting (padding every script to a fixed word/minute count creates duration lockstep `CV < 0.14`).
2. **Reused Content & Copyright Risk:**
   - Inspect every third-party clip, article source, stock asset, and audio track.
   - Verify transformative human commentary/editing (permission/CC/stock license alone does NOT clear Reused Content).
   - Confirm commercial licenses are archived.
3. **AI Disclosure & Likeness Risk:**
   - Flag any realistic synthetic people, voice clones of real individuals, or photorealistic synthetic events/places.
   - Confirm mandatory Studio disclosure checkbox status and ZERO unauthorized celebrity/creator face or voice cloning.
4. **Community Guidelines & Gambling/Scam Risk:**
   - Verify zero misleading clickbait/bait-and-switch, zero uncertified gambling/skin-betting/social casino links/logos/verbal mentions, zero financial "guaranteed return" promises, zero hate/harassment/misinformation/child-safety issues.
5. **Advertiser-Friendly & COPPA Risk:**
   - Check title/thumbnail for profanity, gore, or suggestive cues; verify first-7s gaming violence safety; verify Paid Promotion & Made for Kids classifications.
6. **Appeal-Readiness Archive Check:**
   - Verify the workflow saves research notes, script drafts, raw voiceover stems, NLE project timelines, and layered thumbnails.

### Step 3: Output Structured Verdict & Fixes
- Assign each area a clear status: **PASS (Green)**, **AT RISK (Yellow)**, or **VIOLATION (Red)**.
- For every Yellow or Red item, cite the exact YouTube policy AND/OR `slop-detector-console` detector that triggers it, and provide an **exact, drop-in compliant rewrite** (prompt fix, title rotation matrix, thumbnail composition rotation, script rewrite, etc.).
- When auditing an internal workflow, save the audit report into `audits/workflows/<workflow_slug>_YYYY-MM-DD.md` using [the workflow audit template](../../../audits/workflows/_TEMPLATE_WORKFLOW_AUDIT.md).
