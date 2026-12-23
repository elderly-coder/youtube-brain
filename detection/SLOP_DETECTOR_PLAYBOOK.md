# AI Slop Detection — Operational Playbook (`slop-detector-console`)

> **Tool Location:** `I:\Youtube Work\AI slop detection\slop-detector-console`  
> **Source Archive (Preserved Untouched):** `I:\Youtube Work\AI slop detection\slop-detector-console-v1.0.0.zip`  
> **Purpose:** Local CLI-first and Web-Console implementation of YouTube's actual Channel Monetization Review & Scale-Detection pipeline, built directly from **7 verified Google LLC patents** and **Google Research's 2026 S-CTS architecture**.

---

## 1. What This Tool Actually Simulates (Why It Is Our Secret Weapon)

`slop-detector-console` mirrors the exact technical architecture YouTube uses to flag channels for **Inauthentic Content**, **Reused Content**, and **Related Channel** suspension:

| Patent / Paper | Role Inside YouTube & This Tool |
| :--- | :--- |
| **US12432420B2** (Granted 2025-09-30, Luca Chiarandini) | Human Reviewer Console UI, 2-stage Virtual Assistant, candidate channel labels (`Generic or repetitive`, `Off-putting or unsatisfying`, `AI persona on a sensitive topic`, `Reused content`, `Related channel`), and confidence routing (`0.45–0.82` -> human review) |
| **US10362349B1** (Granted 2019-07-23) | Cross-video visual/audio/structural similarity graph + **sibling channel signal smearing** across linked accounts |
| **US12038965B2** (Granted 2024-07-16) | Playlist abuse classifier scoring each playlist `[0, 1]` (0=GOOD, 1=BAD) -> average mapped into 0.1-increment channel score buckets |
| **US20200159769A1** (Published 2020-05-21) | Hierarchical entity score aggregation (`Video -> Playlist -> Channel -> Account`) + **Protection Score** lower-bound modifier |
| **US10554679B2** (Granted 2020-02-04) | Account-owner relationship graph linking sibling channels & monetization/royalty hold triggers |
| **US11727046B2** (Granted 2023-08-15) | Search-query & title-skeleton template co-occurrence clustering + viral-video cloning detection |
| **US9942255B1** (Granted 2018-04-10) | Hosted-account behavioral history, creation vs. business region mismatch, and ban-circumvention signals |
| **Google Research S-CTS (2026)** | Scalable Cluster Termination System: **`Psi_A`** (upload cadence, velocity, runtime lockstep) + **`Psi_C`** (multimodal thumbnail/transcript/narrative template distillation + LLM channel verdict) |

---

## 2. How to Run `slop-detector-console` Properly

All commands run from `I:\Youtube Work\AI slop detection\slop-detector-console` (Python 3.11.9 verified; all 9 packages installed).

### A. Headless CLI Audit (Fastest — Best for Agent Audits & Batch Checks)
```powershell
cd "I:\Youtube Work\AI slop detection\slop-detector-console"

# Audit any live YouTube channel by URL or @handle (no YouTube API key required!)
python main.py --channel "https://www.youtube.com/@YourChannelHandle" --cli

# Deep audit (up to 60 videos, up to 15 transcripts)
python main.py --channel "https://www.youtube.com/@YourChannelHandle" --max-videos 45 --max-transcripts 12 --cli

# Compare against built-in calibration benchmarks:
python main.py --demo oldworldstorieshq --cli   # Flagged AI-slop benchmark (confidence ~0.72, human_review)
python main.py --demo original_creator --cli    # Clean original creator benchmark (confidence 0.05, low_risk)
```

**Outputs Saved Automatically:**
- `I:\Youtube Work\AI slop detection\slop-detector-console\output\<channel_slug>\<audit_id>.json`
- `I:\Youtube Work\AI slop detection\slop-detector-console\output\<channel_slug>\report_<audit_id>.md`
- Downloaded 16:9 thumbnails & avatar in `output\<channel_slug>\thumbnails\`

> **Brain Sync Rule:** After running a live audit on one of our channels, copy/summarize the report into `i:\Youtube Work\YouTube brain\audits\channels\<channel_slug>_YYYY-MM-DD.md` so our Brain tracks improvement over time!

### B. Full Interactive Reviewer Console (Web UI)
```powershell
cd "I:\Youtube Work\AI slop detection\slop-detector-console"

# Start FastAPI server at http://127.0.0.1:8765 and open Chrome
python main.py

# Or start headless server without auto-opening Chrome
python main.py --no-browser --port 8765
```

**What You Can Do in the Web UI (and REST API):**
- Inspect per-video badges (which exact videos matched the dominant title skeleton or dominant visual template cluster!).
- Simulate **sibling channel signal smearing** (`POST /api/audit/{audit_id}/sibling`) to test how a suspended sibling channel impacts your channel's Account Policy Score.
- Query the grounded **US12432420B2 Virtual Assistant** (`POST /api/assistant/ask`) with prepopulated reviewer questions (profanity check, kid-friendly check, common themes, last 5 video titles).
- Export full Markdown/JSON reports (`GET /api/export/{audit_id}?fmt=md|json`).

---

## 3. Exact Detector Mechanics, Formulas & Our Strict Target Guardrails

Below are the **exact mathematical mechanics** implemented in `core/detectors/` — and the **strict GREEN targets** every one of our channels must stay inside so YouTube can NEVER flag us.

### Master Routing & Final Confidence Score (`hierarchical_scorer.py`)
- **Content Risk (with transcripts):**  
  `0.30 * Title + 0.28 * Visual + 0.24 * Script + 0.10 * Cadence + 0.08 * Description`
- **Content Risk (if transcripts unavailable/rate-limited):**  
  `0.34 * Title + 0.34 * Visual + 0.22 * Cadence + 0.10 * Description`
- **Channel Policy Risk:**  
  `0.84 * ContentRisk + 0.10 * PlaylistScore + 0.06 * ViralCloneRatio - EffectiveProtection`
- **Account Policy Score (with sibling smearing):**  
  `max(ChannelRisk, 0.58 * ChannelRisk + 0.42 * SiblingRisk)`
- **Final Confidence:**  
  `clamp((0.72 * ChannelRisk + 0.28 * AccountScore) * EvidenceCoverage, 0.05, 0.94)`

| Confidence Band | Routing Status | Meaning | Our Standard |
| :--- | :--- | :--- | :--- |
| **`< 0.45`** | `low_risk` | Cleared for routine monitoring | **TARGET: Keep ALL our channels `<= 0.25` (NEVER exceed `0.35`)** |
| **`0.45 – 0.81`** | `human_review` | Escalated to a human YPP Policy Reviewer | **RED ALERT — Immediate workflow refactor required!** |
| **`>= 0.82`** | `auto_flag` | Exceeded automated enforcement threshold | **CRITICAL — Imminent demonetization/termination risk!** |

---

### Signal 1 — Title Formula Lockstep (`title_patterns.py`) — *Weight: 30%*
**How it detects slop:**
- Extracts title skeletons by treating words appearing in `>= max(2, 20% of videos)` as scaffold words and replacing unique entities/numbers with `{ENTITY}` / `{NUM}`.
- Measures: Dominant skeleton share (`46%`), 3-word prefix reuse (`16%`), 2-word suffix reuse (`10%`), pairwise Jaccard similarity (`12%`), near-duplicate titles (`>= 0.55` Jaccard, `10%`), character length uniformity CV (`6%`).
- **Hard Boosts:**
  - If `>= 60%` of titles are near-duplicates -> score jumps to `>= 0.61`.
  - If `>= 70%` of titles use partial ALL-CAPS shock verbs (e.g., `"NAME EXPOSES..."`, `"NAME DESTROYS..."`) -> score jumps to `>= 0.62`.

**Our Bulletproof Target (`score < 0.25`):**
- Keep dominant title skeleton `< 30%` (NEVER `>= 45%`).
- Rotate at least **4–5 distinct title syntaxes** across every 10 uploads (e.g., narrative question, contrarian claim, chronological mystery, specific data/number case study, direct comparison).
- Never repeat the same 3-word opener or 2-word parenthetical suffix (like `(Full Story)` or `(Explained)`) on more than 2 out of 10 videos.
- Avoid ALL-CAPS shock-verb templates on more than 20–30% of uploads; vary title lengths naturally (length CV `> 0.28`).

---

### Signal 2 — Thumbnail Visual Template Uniformity (`visual_templates.py`) — *Weight: 28%*
**How it detects slop (OpenCV):**
- Crops 4:3 letterbox bars if present -> normalizes to `256x144` -> extracts THREE features:
  1. **Zero-centered 4x6 Spatial Edge-Density (Canny) + Luminance Layout Vector** (`50%` weight) — **catches identical text-box & graphic layouts even when you swap colors!**
  2. **64-bit Perceptual dHash** (`30%` weight) — captures macro composition.
  3. **HSV Color Histogram** (`20%` weight) — captures repeated color palette/lighting.
- Clusters thumbnails into connected components whenever pairwise combined similarity `>= 0.64`.
- Triggers warning finding at `score >= 0.62` or dominant visual cluster `>= 65%`.

**Our Bulletproof Target (`score < 0.30`):**
- **Color swapping alone FAILS.** You must change actual **layout geometry, camera framing, and text coordinates**.
- Maintain at least **4–5 distinct thumbnail composition archetypes** rotated across consecutive uploads:
  1. Close-up focal portrait / character left or right (asymmetrical)
  2. Split-screen / before-vs-after / versus contrast
  3. Minimalist central object / dramatic wide scene (zero or minimal text)
  4. Annotated diagram / map / timeline / UI breakdown
  5. Editorial magazine headline layout (varied text position — top, bottom, corner, or none)
- Keep mean layout similarity `< 35%` and dominant visual cluster `< 40%`.

---

### Signal 3 — Script Structure, Phrasing & AI Clichés (`script_structure.py`) — *Weight: 24%*
**How it detects slop:**
- **Long-stretch phrasing reuse (`28%`):** Exact 5-gram shingle overlap across videos.
- **Opening hook overlap (`22%`):** 3-gram overlap across the **first 55 words**.
- **TF-IDF cosine similarity (`16%`):** Full-script lexical similarity.
- **Closing outro overlap (`14%`):** 3-gram overlap across the **last 55 words**.
- **AI-slop cliché density (`12%`):** Scans for 25 notorious LLM/documentary-slop phrases.
- **Sentence burstiness (`8%`):** Measures sentence-length Coefficient of Variation (`CV`); uniform medium-length AI sentences (`CV < 0.48`) raise risk!
- Also scans for **profanity** and **mature topics** (`murder`, `massacre`, `execution`, `torture`, `genocide`, `warfare`, `bloodshed`, `assassination`, `slaughter`, `suicide`, `drugs`, `cartel`) — if `ai_marker_density >= 0.55` AND `mature_topic_hits >= 6`, triggers the **`AI persona on a sensitive topic`** reviewer flag!

**BANNED AI-SLOP PHRASES (Zero-Tolerance List from `script_structure.py`):**
> Never allow these generic stock clichés in our scripts (especially repeatedly across videos):  
> `"welcome back to"` · `"in this full documentary"` · `"in this video we will"` · `"for centuries"` · `"reshaped the ancient world"` · `"untold story of"` · `"untold history of"` · `"yet beneath the surface"` · `"beneath the surface"` · `"in the end what remains"` · `"timeless testament"` · `"let us know in the comments"` · `"let's delve into"` · `"delve into"` · `"tapestry of"` · `"it's not just"` · `"moreover"` · `"furthermore"` · `"in conclusion"` · `"to understand the rise"` · `"from obscurity to"` · `"under the weight of its own"` · `"accelerated its downfall"` · `"before we begin don't forget to"` · `"if you enjoyed this documentary"`

**Our Bulletproof Target (`score < 0.25`):**
- **Unique First 55 Words Every Time:** Never start videos with `"Welcome back to [Channel]..."` or a boilerplate intro. Open with a cold-open scene, vivid quote, unexpected statistic, or direct conflict specific to that single episode.
- **Unique Last 55 Words Every Time:** Avoid copy-pasting the exact same word-for-word outro CTA script across uploads.
- **Zero Recurring 5-Grams:** Keep 5-gram overlap `< 5%` across videos.
- **High Sentence Burstiness (`CV > 0.52`):** Mix punchy 3–6 word sentences with rich 20–30 word analytical explanations. Always run scripts through an aggressive humanization / de-slopping pass!

---

### Signal 4 — Upload Cadence, Runtime Lockstep & Viral Cloning (`cadence_and_account.py`) — *Weight: 10% (+ 6% Viral Clone)*
**How it detects slop (`S-CTS Psi_A`):**
- **Duration Lockstep (`48%` of cadence score):** Measures video runtime CV. `CV <= 0.05` = `1.0` risk; `CV >= 0.28` = `0.0` risk. Batch AI pipelines that pad every video to e.g. `24:00 ± 30s` score near `1.0`.
- **Upload Velocity (`34%`):** Starts increasing risk above `8 uploads / 30 days`; daily automated publishing (`>= 24–30 uploads/30d`) hits max velocity risk.
- **Interval Regularity (`18%`):** Robotic fixed intervals (`mean_gap <= 2.5 days` AND `gap_CV <= 0.45`).
- **Viral-Video Format Cloning:** Checks whether the channel's #1 most-viewed video belongs to the dominant title pattern; if yes, `viral_clone_ratio = dominant_ratio`.

**Our Bulletproof Target (`cadence_score < 0.25`, `viral_clone_ratio < 0.30`):**
- **Natural Runtime Variation (`duration_cv >= 0.28`):** Let topic depth determine length! Mix shorter tight essays (e.g., 8–11 min), mid-length breakdowns (14–19 min), and deep dives (24–35 min). NEVER pad scripts to hit a fixed target minute mark.
- **Sustainable Quality Cadence:** Prioritize fewer, higher-craft videos over daily automated dumps (or if posting frequently, ensure natural runtime variation + high title/thumbnail/script diversity so cadence alone never tips the scale).
- **Never Clone One Viral Hit Into an Assembly Line:** Learn *why* a video worked (topic curiosity, pacing, emotional stakes), NOT by cloning its exact title/thumbnail/script template 20 times in a row.

---

### Signal 5 — Channel Description Editorial Footprint (`cadence_and_account.py`) — *Weight: 8% (+ Protection Bonus!)*
**How it detects slop:**
- Missing description -> `0.85` risk.
- Short (`< 130 chars`) without editorial cues -> `0.62–1.0` risk.
- Generic boilerplate phrases penalized: `"new video every day"`, `"new documentary every day"`, `"subscribe for more"`, `"daily uploads"`, `"business: contact via email"`, `"for business inquiries"`, `"untold stories of"`, `"welcome to my channel"`.
- **Protection Bonus (`+0.08` Protection Score!):** Descriptions `>= 160 chars` with genuine original editorial cues (`filmed`, `research`, `interview`, `built by`, `hosted by`, `written by`, `independent`, `primary source`, `editorial`, `my name is`, `we build`, `studio`, `podcast`, `original`, `documenting`, `journalist`, `engineer`) drop risk to **`0.10`** AND actively boost the channel's Protection Score!

**Our Bulletproof Target (`score <= 0.10`):**
- Every channel About section MUST be **200–600 characters**, zero generic boilerplate, explicitly explaining: who runs the studio/channel, our editorial mission, our research/primary-source process, and how our original storytelling/analysis works.

---

### Signal 6 — Playlist Abuse Classifier (`US12038965B2`) — *Weight: 10% of Channel Risk*
**How it detects slop:**
- Penalizes high keyword overlap between playlist titles on the same channel (`48%`), keyword stuffing (`>= 7` words, repeated words, spam keywords like `"full story"`, `"to sleep to"`, `"all episodes"`, `"compilation"`, `"24/7"`, `37%`), and empty/1-video or >200-video dump playlists (`15%`).

**Our Bulletproof Target (`playlist_score < 0.20`, Bucket `0.0 - 0.2`):**
- Create **3–8 distinct, cleanly named thematic playlists** (2–5 words each, minimal word overlap between playlist titles, 5–40 curated videos each, human-written playlist descriptions).
- Delete empty or 1-video junk playlists and avoid spam terms (`Full Story`, `24/7`, `All Episodes`, `To Sleep To`).

---

### Signal 7 — Account Hierarchy, Protection Score & Sibling Signal Smearing (`US20200159769A1` / `US10362349B1`)
**How it works:**
- **Protection Score (Authority Buffer):** Earned by crossing `15,000` subs (`+0.06`), `100,000` subs (`+0.04`), strong editorial channel description (`+0.08`), and clean title/visual scores with zero suspended siblings (`+0.06`). **Warning:** High content risk or a suspended sibling wipes out up to 72% of your Protection Score!
- **Sibling Signal Smearing:** A SINGLE suspended sibling channel on the same Google Account / AdSense profile adds `0.72` sibling risk (`+0.14` per additional suspended sibling), and a `created_in` vs. `business_location` mismatch adds `+0.12`. That directly forces Account Policy Score upward (`0.58 * ChannelRisk + 0.42 * SiblingRisk`)!

**Our Bulletproof Target (`sibling_risk = 0.00`):**
- Audit **every** channel attached to our Google Account / AdSense profile using `slop-detector-console`.
- Keep account metadata (country/business location) consistent and accurate.
- Never jeopardize a monetized account by attaching unvetted mass-production test channels to it.

---

## 4. Operational Notes & Troubleshooting

- **Transcript Rate Limiting (`timedtext` IP limit):** If YouTube temporarily rate-limits transcript fetching on your IP, `slop-detector-console` automatically rebalances weights across Titles (`34%`), Visual Templates (`34%`), Cadence (`22%`), and Description (`10%`) and reports `YouTube timedtext rate-limited (IP)`. When auditing our own channels, we can also inspect our local scripts directly against the exact `script_structure.py` metrics!
- **Gemini API Key (Optional):** The Web UI Virtual Assistant works **offline** via its deterministic Channel Review Engine (CRE), or upgrades to Gemini automatically if `GEMINI_API_KEY` is set in `config.json`, environment variables, or `~/.gemini/config/mcp_config.json`.
- **Never edit/overwrite `slop-detector-console-v1.0.0.zip`:** Keep the archive untouched as our clean backup; run everything out of the extracted `I:\Youtube Work\AI slop detection\slop-detector-console\` directory.
