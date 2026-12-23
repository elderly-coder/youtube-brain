# Pre-Publish & Workflow Anti-Slop Compliance Gate

> **Rule:** NO new workflow goes into production, and NO batch of uploads goes live, without passing **100%** of these gates.  
> **Goal:** Make it mathematically and editorially impossible for YouTube's automated scale-detection models (S-CTS) or human reviewers (`US12432420B2`) to flag our channels for **Inauthentic Content**, **Reused Content**, **Spam/Deceptive Practices**, or **Advertiser-Friendly** violations.

---

## Gate 1 — Originality & Policy Clearance (Per Video)

- [ ] **Original Creative Value:** Does this video deliver an unmistakable original insight, story angle, synthesis, or creative craft that a viewer could NOT get from a generic AI summary or raw third-party clip?
- [ ] **Reused Content Clearance:** If any third-party video/audio/article clips are used:
  - Are clips kept short (supporting evidence only, never raw compilations/montages)?
  - Does our original spoken commentary, custom motion graphics, and narrative structure completely transform the source material?
  - Are all music & stock licenses saved in the project folder?
- [ ] **AI Disclosure Check:** Could a reasonable viewer mistake any AI visual or voice in this video for real footage of a real event/place or a real person's real speech?
  - If **YES** -> Check **"Altered or synthetic content = Yes"** in YouTube Studio AND never frame synthetic visuals as "real footage" / "leaked video".
  - Confirm **ZERO unauthorized celebrity/creator face or voice clones**.
- [ ] **Community Guidelines & Gambling/Scams Check:**
  - Zero misleading bait-and-switch title/thumbnail promises.
  - Zero uncertified gambling, skin-betting, or "guaranteed return" financial claims (links, visuals, OR verbal mentions).
  - Zero hate speech, personal harassment/doxxing, medical/election misinformation, or graphic shock imagery.
- [ ] **Advertiser-Friendly & Audience Check:**
  - Zero strong profanity, slurs, blood/gore, or sexually suggestive elements in the **title or thumbnail**.
  - Zero graphic gaming violence in the **first 7 seconds**.
  - **Paid Promotion** checkbox checked if any sponsor/product placement exists.
  - **Made for Kids** setting accurately matches the actual content and audience.
  - Uploaded as **Unlisted** first so Content ID and ad-suitability checks complete before going Public.

---

## Gate 2 — Anti-Slop Pattern Diversity (Across Last 10–30 Uploads)

Check the new video **against the channel's previous 10–30 uploads** (not in isolation!):

### 1. Title Diversity (Target: `Title Score < 0.25`)
- [ ] Does NOT reuse the exact same fill-in-the-blank title skeleton used in more than 3 of the last 10 videos.
- [ ] Does NOT repeat the exact same 3-word opener or 2-word suffix (e.g., `(Full Story)`, `(Explained)`) from the previous 2 uploads.
- [ ] Does NOT use an identical ALL-CAPS shock-verb pattern (`X EXPOSES Y`) if >30% of recent titles already use it.
- [ ] Varies sentence length and syntactic archetype (Question / Contrarian Thesis / Mystery / Case Study / Comparison).

### 2. Thumbnail Composition Diversity (Target: `Visual Score < 0.30`)
- [ ] Uses a **genuinely different layout geometry** from the previous 2 uploads (NOT just a color/background swap!).
- [ ] Rotates across at least **4 distinct composition archetypes** (focal portrait, split-screen, wide scene, diagram/map/UI, varied editorial typography).
- [ ] Text block coordinates, subject scale, and framing are not locked to one identical Canva/Photoshop template across the channel grid.

### 3. Script Structure & Voice Authenticity (Target: `Script Score < 0.25`)
- [ ] **Opening Hook (First 55 words):** Completely unique to this episode — NO `"Welcome back to..."`, NO `"In this video we will..."`, NO boilerplate channel intro.
- [ ] **Narrative Architecture:** Breaks the rigid `hook -> build -> twist -> outro` template (vary with cold opens, in-medias-res scenes, counter-arguments, primary-source quotes, thematic chapters, or chronological twists).
- [ ] **Banned AI-Slop Clichés Scan:** Contains **ZERO** overused LLM clichés (`delve into`, `tapestry of`, `yet beneath the surface`, `untold story of`, `timeless testament`, `it's not just`, `moreover`, `furthermore`, `in conclusion`, `from obscurity to`, `under the weight of its own`, `accelerated its downfall`).
- [ ] **Natural Burstiness (`CV > 0.50`):** Mixes crisp short lines (3–7 words) with varied analytical sentences (15–28 words) — sounds like a real human storyteller speaking, not a monotonous essay.
- [ ] **Closing Outro (Last 55 words):** Naturally tailored to the video's ending (no word-for-word recycled outro block).

### 4. Cadence & Runtime Naturalness (Target: `Cadence Score < 0.25`)
- [ ] Video runtime matches the **natural depth of the topic** (NOT padded or trimmed to hit an identical fixed duration across every upload; keep channel runtime `CV >= 0.28`).
- [ ] Not cloning the channel's #1 viral hit's exact title/thumbnail/script skeleton on repeat.

---

## Gate 3 — Channel-Wide & Account Hygiene (Monthly Check via `slop-detector-console`)

Run `python main.py --channel "<URL>" --cli` at least **once per month** (and before applying to YPP!) on every active channel:

- [ ] **Overall Machine Confidence `< 0.35`** (Ideal: `< 0.25`; Routing = `low_risk`).
- [ ] **Channel Description (`About`):** `>= 180 chars`, human-written, zero generic boilerplate, clearly stating creator/studio identity, research methodology, and editorial mission (`Description Score <= 0.10`).
- [ ] **Playlists (`US12038965B2`):** Distinct, non-overlapping playlist names, no keyword stuffing (`Full Story`, `24/7`, `Compilation`), no empty/1-video junk playlists (`Playlist Score < 0.20`).
- [ ] **Account & Sibling Hygiene:** Zero suspended sibling channels on the Google Account / AdSense profile; accurate region/business settings.
- [ ] **YPP Terms Deadline Check:** All existing YPP channels have accepted the updated 2027 YouTube Partner Program terms before **January 31, 2027**.

---

## Gate 4 — Appeal-Readiness Evidence Archive (Always Required)

Confirm all 5 files/folders are saved for this video before archiving the project:
- [ ] Research notes & primary source links
- [ ] Script progression (outline -> draft -> human-edited final)
- [ ] Raw voiceover/audio stems + music/stock license proofs
- [ ] Saved NLE project timeline (Premiere / DaVinci / CapCut / After Effects)
- [ ] Layered thumbnail source file (`.psd` / `.fig` / source renders)
