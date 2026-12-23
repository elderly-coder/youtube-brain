# Channel Compliance & Anti-Slop Audit: CNN - Workflow (`@rapcasebook` & `@rapredline`)

- **Audit Date:** 2026-12-21
- **Workflow Path:** `I:\Youtube Work\CNN - Workflow\` (`Darius - rappers CNN` + `Rap Redline Fox template`)
- **Channel #1:** **Rap Casebook** (`@rapcasebook` | `UC32WS7CZXVoUuUs_FdTxqDQ`) — Audit ID: `rapcasebook_1797876817`
- **Channel #2:** **Rap Redline** (`@rapredline` | `UCRNXVmwIhFj7JZysW0Lv-ZQ`) — Audit ID: `rapredline_1797876900`
- **Raw Reports:**
  - `I:\Youtube Work\AI slop detection\slop-detector-console\output\rapcasebook\report_rapcasebook_1797876817.md`
  - `I:\Youtube Work\AI slop detection\slop-detector-console\output\rapredline\report_rapredline_1797876900.md`

---

## 1. Executive Verdict — CRITICAL RED ALERT (HIGHEST DEMONETIZATION RISK IN PORTFOLIO!)

Both channels sit on the **razor edge of YouTube's `0.45` Human Review / Auto-Flag escalation zone** after only **23 uploads**:
- **`@rapcasebook`:** Confidence **`0.39`** (only `0.06` below `0.45`!) — **3 ACTIVE RED MACHINE FINDINGS ALREADY TRIGGERED!**
- **`@rapredline`:** Confidence **`0.38`** / Account Policy Score **`0.40`** — **3 ACTIVE RED MACHINE FINDINGS ALREADY TRIGGERED!** *(Note: transcripts were IP rate-limited on `@rapredline`; with transcripts included, risk can easily cross `0.45`!)*
- **CRITICAL CROSS-CHANNEL CLONE RISK (`US10362349B1` + S-CTS):** Both channels are running near-identical automation workflows, exact **23 uploads in 30 days**, exact **965-character About descriptions**, and covering the **EXACT SAME RAP STORIES ON THE EXACT SAME DAYS** (`2Pac Quad Studios`, `Papoose`, `Crip Mac`, `Tupac Tapes / Angie Martinez`)! If either channel gets flagged or suspended on a shared Google/AdSense/IP footprint, **Sibling Signal Smearing will push the other channel immediately past `0.55–0.70`!**

---

## 2. Side-by-Side Multi-Patent Signal Matrix (Both Channels)

| Signal | `@rapcasebook` | `@rapredline` | Brain Target | Status | Proven Root Cause in `CNN - Workflow` |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Machine Confidence** | **`0.39`** | **`0.38`** (`Acc 0.40`) | `<= 0.25` | **RED ALERT** | 3 major lockstep detectors firing simultaneously |
| **Title Formula Lockstep (30%)** | **`0.69`** | **`0.66`** | `< 0.25` | **CRITICAL RED** | **`22/23` (`@rapcasebook`) & `20/23` (`@rapredline`)** locked into ALL-CAPS clickbait formula (`EXPOSED`, `BACKFIRES`, `SPEAKS OUT`) + parenthetical tails enforced by `prompts/SEO_prompt.json` line 86! |
| **Thumbnail Visual Template (28%)** | **`0.65`** | **`0.44`** | `< 0.30` | **CRITICAL RED** | **`21/23` (`@rapcasebook`, top pairs `0.811`!) & `18/23` (`@rapredline`, top pairs `0.777`!)** locked into ONE visual cluster! `AGENTS.md` forces every `@rapcasebook` thumb through `style_a/b/c_template.jpg` Fox News chyron + `normalize_chyron_edge_to_edge()`, and every `@rapredline` thumb through one fixed Collage Drama layout! |
| **Script Structure & Phrasing (24%)** | `0.17` | *(IP rate-limited)* | `< 0.25` | **YELLOW** | Repeated verbatim 5-grams in `5/8` live `@rapcasebook` scripts: `"rock with itemized receipts over rumors hit like and subscribe to rap casebook"` & `"another person pushed back hard"`. Also feeds raw `competitor_transcript.txt` directly into Claude drafting! |
| **Upload Cadence & Runtime (10%)** | **`0.69`** | **`0.61`** | `< 0.25` | **CRITICAL RED** | **Duration Lockstep:** `@rapcasebook` averages **`13m 39s` (`CV = 0.06`!)**; `@rapredline` averages **`12m 48s` (`CV = 0.10`!)** because `AGENTS.md` hardcodes `~12,000 characters` for EVERY script! Plus **23 uploads in 30 days** on brand-new channels + 4-hour unattended cron runs! |
| **Channel Description Signal (8%)** | `0.10` | `0.10` | `<= 0.10` | **GREEN (Watch Clone!)** | Both channels have exact `965`-char descriptions — distinct copy, good editorial cues, **but identical length/structure fingerprint across sibling channels**. |
| **Playlists (`US12038965B2`)** | `0.15` (`0` lists) | `0.15` (`0` lists) | `< 0.20` | **MISSED GROWTH** | **`0` playlists / `0` YouTube Shows** on both channels! |

---

## 3. Additional Severe Policy & Workflow Violations Found in Code Inspection

1. **DIRECT YOUTUBE METADATA SPAM VIOLATION (`prompts/SEO_prompt.json` lines 152 & 316):**
   - Your workflow explicitly prints a raw block of **`10–18` / `25–35` comma-separated keywords directly inside the YouTube video description** (`{{comma-separated keywords on one line, no label}}`).
   - Under YouTube's **Spam, Deceptive Practices & Scams -> Misleading Metadata** policy (`policies/03_COMMUNITY_GUIDELINES_AND_SAFETY.md`), raw keyword/tag blocks dumped inside the video description are an explicit policy violation!
2. **ZERO YPP Appeal-Proof Archive (`scripts/reset_project.py`):**
   - Unlike `Boring history` and `Angelina Invest`, **`CNN - Workflow` has NO `assets/appeal_proof/` archive!** `reset_project.py` deletes project files cleanly, leaving you defenseless if YouTube flags a hip-hop commentary channel for Reused Content or Inauthentic Content!
3. **Hardcoded Audio/Visual Fingerprint Across Every Single Video (`build_final_video.py` + `data/config.json`):**
   - Every single video uses the **exact same single beat** (`14_darius_drake_type_beat_before_all_this.mp3` / `15_trey_drake_type_beat_shrug_off.mp3`), the **exact same hook card** (`22_darius_amber_slate.mp4` / `23_trey_glacier_sage.mp4`), the **exact same outro** (`outro_ch12_...` / `outro_ch13_...`), and a **robotic 0.5s camera glow bloom repeating every exact `6.0` seconds**!
4. **Reused Content & Copyright Exposure (`enable_logo_blur: false` + Unmuted Celebrity Clips):**
   - Pulling 8–15 third-party YouTube videos via `yt-dlp`, keeping `enable_logo_blur: false` (broadcast/tabloid logos left on screen!), and opening every video with 15–30s of unmuted raw third-party footage + 2–5 unmuted mid-clips inside a **celebrity/rapper gossip niche** (explicitly named by Romayroh as a 2026 enforcement batch target!) carries major **Reused Content** and **Copyright Takedown** risk without transformative on-screen visual analysis (court document callouts, timeline graphics, custom motion overlays).
5. **ZERO Off-Platform Brand Links (`"social_media_links": []`):** Neither channel has linked X, IG, TikTok, or website presence.
6. **Stalled Growth (`80` & `71` subs | `0`–`46` views on latest uploads!):** Both channels dropped from `400–784` views early on down to `0–46` views on recent uploads — classic signs of **audience fatigue + algorithmic template suppression**!

---

## 4. Prioritized Refactor Plan (Pending User Approval Before Implementing)

1. **[P0 — Stop the Bleeding Immediately]:**
   - **STOP covering the same rap stories on both `@rapcasebook` and `@rapredline`!** Give each channel a completely distinct lane (e.g., `@rapcasebook` = Deep Courtroom/Legal Dockets & Business Contracts; `@rapredline` = Completely different music/sports/culture lane OR pause/consolidate focus onto ONE flagship channel until monetized!).
   - **STOP the 4-hour unattended upload spam** — cap at **3–4 flagship uploads/week** (`12–16/mo`)!
   - **REMOVE raw comma-separated keywords from the YouTube description** in `SEO_prompt.json` and `validate_project.py` (keep tags strictly in Studio's Tags field!).
2. **[P1 — Break All 3 Red Slop Detectors (`0.69` / `0.65` / `0.69` -> `< 0.25`)]:**
   - **Break Title Lockstep (`0.69 -> < 0.25`):** Rewrite `SEO_prompt.json` to rotate **5 distinct natural headline archetypes** (Investigative Question, Courtroom Timeline, Financial/Contract Breakdown, Contrast/Irony, Direct Narrative) — cap ALL-CAPS power words to **<= 25% of uploads** and eliminate forced parenthetical tails on 75% of titles!
   - **Break Thumbnail Lockstep (`0.65 -> < 0.30`):** Kill the single Fox News chyron lock (`normalize_chyron_edge_to_edge()` on 100% of uploads!) and replace with **5 rotating thumbnail layout archetypes** (Magazine Documentary Portrait, Court Document/Receipt Evidence Spotlight, Split-Screen Contrast, Clean Editorial Top-Text, Minimalist Dramatic Reaction).
   - **Break Duration Lockstep (`CV 0.06 -> >= 0.28`):** Replace fixed `~12,000 chars` in `AGENTS.md` & `voiceover_script_prompt.json` with **4 rotating runtime profiles** (`R1: 7–9m` [6.5k–8.5k chars], `R2: 11–14m` [10k–13k chars], `R3: 16–20m` [14.5k–18k chars], `R4: 23–28m` [20k–25k chars]) driven by actual story depth!
   - **Stop Feeding Raw Competitor Transcripts Into Script Drafting:** Keep `competitor_transcript.txt` strictly inside Step 8.5 (`coverage_gap_analysis.md`) — NEVER pass it into `draft_script_opus.py`! Kill recurring verbatim CTA/catchphrases (`"rock with itemized receipts over rumors"`).
3. **[P2 — Reused Content Shield, Audio/Edit Variety & Appeal Archive]:**
   - Rotate **6–10 distinct copyright-clean background beats** (never 1 beat across 100% of videos!), randomize transition styles/timing (remove the robotic `6.0s` metronome bloom!), enable `enable_logo_blur: true` or add transformative documentary overlays (timeline cards, document highlights, quote graphics) on third-party clips.
   - Add permanent **`assets/appeal_proof/<episode_slug>/`** archiving (matching `Boring history` & `Angelina Invest`) so `reset_project.py` never deletes YPP appeal evidence!
   - Set up **YouTube Shows** playlists and **Off-Platform Brand Links**.
