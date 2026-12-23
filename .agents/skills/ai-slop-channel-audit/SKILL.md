---
name: ai-slop-channel-audit
description: >-
  Run and interpret the local multi-patent AI slop detector
  (`I:\Youtube Work\AI slop detection\slop-detector-console`) against any live YouTube
  channel or local script/packaging batch. Use whenever the user wants to audit a
  channel for Inauthentic Content, Reused Content, template lockstep, or sibling
  signal smearing, or launch the Reviewer Console Web UI.
---

# AI Slop Channel Audit Skill (`slop-detector-console`)

## Reference Manual
Always refer to [SLOP_DETECTOR_PLAYBOOK.md](../../../detection/SLOP_DETECTOR_PLAYBOOK.md) for the complete mathematical formulas, thresholds, patent mappings, and banned phrase lists.

## Tool Path
- Executable root: `I:\Youtube Work\AI slop detection\slop-detector-console`
- Original backup zip (DO NOT MODIFY): `I:\Youtube Work\AI slop detection\slop-detector-console-v1.0.0.zip`

## Step-by-Step Procedure

### Option A: Headless CLI Audit (Default for Agent Analysis)
1. Run the CLI audit in PowerShell (adjust `--max-videos` up to `60` and `--max-transcripts` up to `15` for deeper scans):
   ```powershell
   cd "I:\Youtube Work\AI slop detection\slop-detector-console"
   python main.py --channel "<CHANNEL_URL_OR_HANDLE>" --max-videos 30 --max-transcripts 8 --cli
   ```
2. Read the generated JSON snapshot and Markdown report inside:
   `I:\Youtube Work\AI slop detection\slop-detector-console\output\<channel_slug>\`
3. Inspect ALL 7 signal scores against our strict YouTube Brain GREEN targets:
   - **Machine Confidence:** must be `< 0.35` (Target: `<= 0.25`, `low_risk`)
   - **Title Formula Lockstep:** `< 0.25`
   - **Thumbnail Visual Template:** `< 0.30`
   - **Script Structure & Phrasing:** `< 0.25` *(if YouTube rate-limited `timedtext`, note it explicitly and ask to scan local scripts directly!)*
   - **Upload Cadence & Runtime Lockstep:** `< 0.25` (duration `CV >= 0.28`, viral clone ratio `< 0.30`)
   - **Channel Description Editorial Signal:** `<= 0.10` (`>= 180 chars` + editorial cues)
   - **Playlist Abuse Classifier (`US12038965B2`):** `< 0.20`
   - **Account Hierarchy & Sibling Smearing:** `0.00`
4. Inspect per-video flags in the JSON (`in_dominant_title_pattern`, `in_dominant_visual_template`, `repeated_phrases`, `matched_ai_markers`, `top_pairs`) so we identify the **exact offending videos and patterns**, not vague advice.
5. Save a permanent audit record & remediation plan into:
   `i:\Youtube Work\YouTube brain\audits\channels\<channel_slug>_YYYY-MM-DD.md`
   using [the channel audit template](../../../audits/channels/_TEMPLATE_CHANNEL_AUDIT.md).

### Option B: Launch Interactive Web Reviewer Console
Only when the user asks to browse visually, inspect thumbnails side-by-side, test sibling-channel smearing in the UI, or use the Virtual Assistant interactively:
```powershell
cd "I:\Youtube Work\AI slop detection\slop-detector-console"
python main.py --port 8765
```
*(Or pass `--no-browser` if starting as a background daemon and opening via the browser subagent.)*

### Option C: Local Pre-Publish Script Check (When Scripts Aren't Uploaded Yet)
When checking unpublished local scripts before recording/uploading, run `analyze_script_structure` directly from Python against our local script files so we catch repeated hooks, 5-grams, low burstiness, and `AI_SLOP_MARKERS` **before** a single video goes live!

```powershell
cd "I:\Youtube Work\AI slop detection\slop-detector-console"
python -c "import json, pathlib; from core.detectors.script_structure import analyze_script_structure; ... "
```

## Critical Reminder
- NEVER advise blindly deleting videos on a channel about to submit a YPP appeal (see [05_COPYRIGHT_FAIR_USE_AND_APPEALS.md](../../../policies/05_COPYRIGHT_FAIR_USE_AND_APPEALS.md)).
- Always prioritize fixes in order of highest weighted impact: **1) Sibling risk / Account**, **2) Title formula (30%)**, **3) Visual template (28%)**, **4) Script structure (24%)**, **5) Cadence & runtime (10%)**, **6) Playlists (10% of channel)**, **7) Channel About description (8% + Protection bonus)**.
