# 05 — Copyright, Fair Use, YPP Appeals & Production Evidence Protocol

> **Effective Basis:** YouTube Copyright / DMCA / Content ID framework + Fair Use standards + Official YPP Appeal (7-day / 21-day), Video Appeal, and Reapplication (30-day / 90-day) rules.

---

## 1. Copyright vs. Content ID vs. Reused Content (Know the Difference!)

| Mechanism | Who Triggers It | Immediate Effect | Strikes? |
| :--- | :--- | :--- | :--- |
| **Content ID Claim** | Automated audio/video fingerprint match by rights holder | Rights holder chooses to **Monetize** (takes ad revenue), **Track**, or **Block** video in some/all regions | **NO copyright strike** (unless rights holder escalates to a takedown) |
| **Copyright Takedown (DMCA)** | Manual legal removal request by copyright owner | Video removed immediately + **1 Copyright Strike** on channel | **YES** — **3 active copyright strikes within 90 days = permanent channel termination** (and NO Second Chance eligibility!) |
| **Reused Content (YPP Policy)** | YouTube monetization review (automated + human) | Entire channel **rejected from or removed from YPP** | No strike, **but full-channel demonetization** (even if you have copyright permission!) |

### Dangerous Myths That Get Channels Killed
- ❌ *"I wrote 'No copyright infringement intended' / 'Fair use under Section 107' in the description."* -> **Zero legal protection.**
- ❌ *"I gave credit to the original creator in the description."* -> **Does NOT grant copyright permission OR satisfy Reused Content.**
- ❌ *"I only used 5 seconds / 10 seconds / flipped the video / zoomed in / pitched the audio."* -> **Myth.** There is NO safe "5-second rule." Modifying visuals to evade Content ID can worsen enforcement and still fails Copyright & Reused Content.
- ❌ *"The video is Creative Commons / stock footage / public domain / I paid for a license."* -> Clears **Copyright**, does **NOT** exempt you from **Reused Content** unless you add substantial original commentary, scripting, and transformative editing.

---

## 2. Fair Use & Safe Third-Party Media Usage

Under U.S. copyright law (4 statutory factors — only a court decides Fair Use, though YouTube evaluates clear transformative use in disputes):
1. **Purpose and character of the use:** Is it **transformative** (criticism, commentary, news reporting, teaching, parody) adding new meaning/message, rather than acting as a substitute for the original?
2. **Nature of the copyrighted work:** Factual/news works have slightly broader latitude than purely creative fiction/music.
3. **Amount and substantiality used:** Use only the **minimum clip length** strictly necessary to make your analytical point (avoid using the "heart" of a work or unedited multi-minute stretches).
4. **Effect on the market:** Does your video replace the viewer's need to watch/buy the original? If yes -> NOT fair use.

### Safe Asset Sourcing Standard for Our Workflows
- **Music & SFX:** Use ONLY properly licensed music (YouTube Audio Library, Epidemic Sound, Artlist, or original/licensed AI music with clear commercial rights and zero Content ID conflicts). Keep license certificates in each project folder!
- **Stock Footage / Images:** Use paid commercial stock licenses (Storyblocks, Envato, Artgrid, Pexels/Unsplash verified) OR original filmed/custom-generated assets — ALWAYS heavily edited with original voiceover, graphics, text callouts, and narrative transformation (never raw stock montages!).
- **Third-Party Commentary Clips (News, Interviews, Films):** Keep clips short (typically 3–8 seconds per beat), cut frequently with original narration, overlay visual analysis/graphics/diagrams, and ensure our original commentary is the primary reason a viewer watches.

---

## 3. YPP Appeal & Reapplication Rules (Exact Timelines)

If a channel is ever rejected from YPP or receives a YPP suspension notice for *Inauthentic Content* or *Reused Content*:

### Critical Rule #0 — DO NOT DELETE VIDEOS BEFORE APPEALING!
- If you intend to **appeal**, leave your videos **exactly as they are** (do NOT delete, private, or unlist them!).
- Human reviewers inspect your channel in its current state against the rejection snapshot. Deleting videos before an appeal causes **automatic appeal failure** AND permanently deletes the watch hours attached to those videos.

### Exact Timelines
- **Pre-Suspension Warning Window:** **7 days** (in scenarios where YouTube issues an advance notice before removing monetization).
- **Post-Rejection / Post-Suspension Appeal Window:** **21 days** from the decision date to submit a **Video Appeal** via YouTube Studio -> Earn tab.
- **Appeal Review Turnaround:** Usually within **14 days** (if approved, monetization restores within 30 days).
- **Reapplication Cool-Down (If you fix instead of appealing, or if appeal fails):**
  - **First-time YPP rejection:** Reapply after **30 days**.
  - **Subsequent rejection OR rejected appeal:** Must wait **90 days** before reapplying.

---

## 4. The Winning 5-Minute Video Appeal Blueprint

When YouTube offers a **Video Appeal** (standard for Inauthentic Content & Reused Content reviews), follow these exact rules:
1. **Upload as `Unlisted`** on the affected channel; keep it **under 5 minutes**; submit the URL inside YouTube Studio -> Earn tab.
2. **Language:** Speak in English (or include clean hardcoded/English captions if speaking another language).
3. **Include your channel URL in the first 30 seconds** (verbally and on screen).
4. **Address the ENTIRE channel, not just one video** — explain your channel's mission, editorial angle, and target audience.
5. **Show concrete behind-the-scenes proof of human creation (SCREEN RECORDING + CAMERA IF POSSIBLE):**
   - Show your **research documents / primary sources / original script drafts** (showing human outlining and rewriting).
   - Open your **video editor timeline (Premiere Pro / DaVinci Resolve / CapCut / After Effects)** showing multi-track cuts, keyframing, color grading, custom motion graphics, sound design, and SFX layers.
   - Show your **voiceover recording setup / raw audio stems / editing passes**.
   - Show **how you create varied custom thumbnails** (Photoshop / Figma / layered project files).
   - If using third-party clips, show **how you transform them** with script commentary and multi-layer editing.
   - If using AI tools as creative assistants, clearly show **how human creative direction, original writing, custom editing, and fact-checking drive every video**.

---

## 5. Mandatory Production Evidence Archive (For Every Channel & Video)

Per `slop-detector-console` Fix #5 (`fix_appeal_proof` — **Always Required**), every single workflow we run MUST preserve a lightweight archive folder per video so we can record an unbeatable Video Appeal in 15 minutes if YouTube's automated system ever misfires:

```text
<channel_project>/<video_slug>/
├── 01_research_and_sources.md     # Links to primary sources, notes, unique angle
├── 02_script_drafts/              # Outline -> Draft -> Human-edited final script
├── 03_audio_stems/                # Raw voiceover / narration stem + music licenses
├── 04_project_timeline/           # Saved NLE file (.prproj / .drp / CapCut project)
└── 05_thumbnail_layers/           # Layered source file (.psd / .fig / raw renders)
```

> **Why this matters:** Even 100% original channels occasionally get hit by automated sweeps. Having NLE timelines, research notes, layered thumbnails, and voiceover stems ready turns a potential 90-day revenue wipeout into a fast appeal win.
