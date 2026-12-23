---
name: youtube-video-learner
description: >-
  Watch, transcribe, and learn from YouTube videos or local video files provided by the
  user. Extracts actionable YouTube growth, storytelling, packaging, monetization, and
  workflow lessons; stress-tests every tactic against our YouTube Policy Library and
  AI Slop Detector thresholds; saves structured knowledge into `learnings/`; and builds
  or updates reusable workspace skills in `.agents/skills/`. Use whenever the user shares
  a YouTube video or local training video for the YouTube Brain to learn from.
---

# YouTube Video Learner & Skill Builder Skill

## Goal
Turn every YouTube video the user shares into **permanent, policy-verified, executable intelligence** stored cleanly inside `i:\Youtube Work\YouTube brain`.

## Step-by-Step Pipeline

### Step 1: Watch & Extract Complete Video Content
- Read and follow the installed `video-vision` (`C:\Users\nsmov\.gemini\config\skills\video-vision\SKILL.md`) or `watch-video` skill to analyze the YouTube URL or local video file thoroughly (transcript + visual slides/frames/timestamps/examples shown on screen).
- Do NOT rely solely on a superficial summary — capture **exact frameworks, numbers, hook formulas, retention mechanics, editing patterns, workflow diagrams, prompts, and concrete before/after examples** shown in the video.

### Step 2: Policy & Anti-Slop Stress Test (MANDATORY!)
Before accepting ANY tactic from a video into our Brain, run it through our compliance firewall:
1. Check against [policies/00_POLICY_INDEX.md](../../../policies/00_POLICY_INDEX.md) (especially **Inauthentic Content**, **Reused Content**, **AI Disclosure**, **Spam/Clickbait**, **Gambling**, **Ad-Friendly**, and **2027 YPP rules**).
2. Check against [detection/SLOP_DETECTOR_PLAYBOOK.md](../../../detection/SLOP_DETECTOR_PLAYBOOK.md):
   - Would this tactic create Title Formula Lockstep, Thumbnail Visual Template Lockstep, Script 5-gram/Hook overlap, Duration Lockstep, or Viral-Hit Cloning?
3. Label every extracted tactic clearly as:
   - **SAFE AS-IS** — Fully compliant and low slop-risk.
   - **SAFE WITH MODIFICATION** — Good core principle, but requires adaptation (e.g., *"Use the curiosity gap concept, NOT the exact repeated fill-in-the-blank title phrasing"*).
   - **REJECTED (POLICY DANGER)** — Directly risks demonetization, Inauthentic/Reused flag, or strikes; document WHY we reject it so we never accidentally adopt it later.

### Step 3: Save Structured Video Note
Create a new file at:
`i:\Youtube Work\YouTube brain\learnings\videos\YYYY-MM-DD_<short-slug>.md`
using [the video note template](../../../learnings/videos/_TEMPLATE_VIDEO_NOTE.md).

### Step 4: Update Master Learning Log & Synthesized Frameworks
1. Append a concise row to [learnings/LEARNING_LOG.md](../../../learnings/LEARNING_LOG.md) linking to the new video note and any skills/frameworks updated.
2. Merge recurring high-value principles into the relevant domain playbook under `learnings/frameworks/` (e.g., `hooks_and_retention.md`, `titles_and_thumbnails.md`, `storytelling_and_scripts.md`, `monetization_and_strategy.md`, `ai_workflow_craft.md`).

### Step 5: Build or Upgrade Actionable Skills (`.agents/skills/`)
When a video (or cluster of videos) teaches a concrete, repeatable capability (e.g., retention script doctoring, high-CTR varied packaging, faceless documentary storytelling without slop, Shorts retention pacing):
- **Create a new skill** at `i:\Youtube Work\YouTube brain\.agents\skills\<skill-name>\SKILL.md` (lowercase hyphenated name, crisp YAML frontmatter, step-by-step SOP, built-in compliance guardrails), **OR**
- **Upgrade an existing skill** with the new verified techniques and link back to the source video note.

### Step 6: Cross-Check Against Our Active Workflows (If Applicable)
Highlight 2–3 concrete things we should immediately **start doing**, **stop doing**, or **fix** in our channels and production workflows based on what we just learned!
