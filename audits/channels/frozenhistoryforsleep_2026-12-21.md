# Channel Compliance & Anti-Slop Audit: Frozen History for Sleep (`@FrozenHistoryforSleep`)

- **Audit Date:** 2026-12-21
- **Channel URL:** https://www.youtube.com/channel/UCoMK7r0qTQi34v3KhYiF4YA (`@FrozenHistoryforSleep`)
- **Workflow Path:** `I:\Youtube Work\Boring history\Boring History v.2.2`
- **Audit ID (`slop-detector-console`):** `frozenhistoryforsleep_1797876807`
- **Raw Report Path:** `I:\Youtube Work\AI slop detection\slop-detector-console\output\frozenhistoryforsleep\report_frozenhistoryforsleep_1797876807.md`
- **Live Stats:** `197` subs | `103` total videos | `27` uploads in last 30d | Last 30 vids views: max `553`, median `125`, mean `155`, min `18` | Avg length `177m` (`101m–244m`)

---

## 1. Executive Verdict

- **Machine Confidence:** `0.18` *(Target: `<= 0.25`, Max Safe: `< 0.35`)* — **GREEN (Low Risk)**, **BUT 3 individual signals are YELLOW (`>= 0.30`) and growth is severely bottlenecked (`103 videos`, max `553 views`)!**
- **Routing Status:** `low_risk` | **Suggested Label:** `Low risk / Compliant`
- **Account Policy Score:** `0.18` | **Protection Modifier:** **`0.00`** *(losing free `-0.08` Protection Score because the live About description was never updated!)*

---

## 2. Multi-Patent Signal Matrix vs. YouTube Brain Targets

| Signal | Live Score | Brain Target | Status | Observed Metric & Root Cause |
| :--- | :---: | :---: | :---: | :--- |
| **Title Formula Lockstep (30%)** | **`0.30`** | `< 0.25` | **YELLOW** | **`96.7%` (29/30) end with suffix `"for sleep"`** (`| History for Sleep` / `| Relaxing History for Sleep`)! Local `AGENTS.md` calls for organic no-suffix rotation, but live titles still lock into `"for sleep"`! |
| **Thumbnail Visual Template (28%)** | `0.04` | `< 0.30` | **GREEN** | `5/30` in primary cluster, mean layout match `16%` (top pairs `0.755` / `0.699` on winter cabin shots — monitor closely) |
| **Script Structure & Phrasing (24%)** | `0.18` | `< 0.25` | **GREEN (Watch!)** | Live burstiness **`0.475`** (local 20-script archive: **`0.465`**, below `0.48` AI-uniformity threshold!), **local TF-IDF cosine = `0.937` (93.7% lexical overlap!)**, AI markers `['for centuries', 'welcome back to', 'beneath the surface']`, recurring 5-grams: `"in the middle of the"` (`14/20`), `"at the foot of the"` (`12/20`), `"the foot of the bed"` (`12/20`), `"thousands of tiny pockets of"` (`10/20`!), `"at two in the morning"` (`10/20`!) |
| **Upload Cadence & Runtime Lockstep (10%)** | **`0.32`** | `< 0.25` | **YELLOW** | **`27 uploads/30d`** (nearly daily 2–4 hour uploads on a 197-sub channel — contradicts `AGENTS.md`'s own `3–4/week` rule! Runtime CV `0.27`, right below `0.28` target) |
| **Channel Description Signal (8%)** | **`0.30`** | `<= 0.10` | **YELLOW** | Live About (`983 chars`) still uses old generic copy (`"Step out of the modern world into the deep freeze..."`) with ZERO editorial cues! Local `channel-description.txt` wasn't pasted into Studio (and local line 8 falsely mentions `.srt` captions!) |
| **Playlist Abuse Classifier (10% ch.)** | `0.15` | `< 0.20` | **YELLOW (Missed Growth!)** | **`0` public playlists!** Missing **YouTube Shows (OTT Smart TV Seasons)** despite targeting 65+ Smart TV bedtime viewers! |
| **Account Hierarchy & Sibling Risk** | `0.18` | `0.00` | **GREEN** | Protection `0.00` — updating live About description immediately unlocks `-0.08` Protection Score! |

---

## 3. Strategic & Policy Diagnosis (Applying All 4 Learning Videos)

1. **Severe Micro-Niche Lexical Trap (`TF-IDF 0.937`, 103 videos, max 553 views):** Every single episode is trapped inside *"freezing/cold/winter warmth"* -> scripts repeat the same insulation physics (`"thousands of tiny pockets of [still air]"`, `"at the foot of the bed"` in 50–60% of videos!), causing audience fatigue AND high semantic similarity for S-CTS Stage 1 summaries!
2. **Cadence Over-Spamming (`27 uploads/30d`):** Posting nearly daily 3-hour videos on a 197-sub channel triggers S-CTS `Psi_A` ("non-human high frequency publishing") while starving each video of browse testing time.
3. **100% AI Visuals Risk (`MYAxy2hbU-A` + `FWE3fu_0Sfc`):** Pure AI visuals throughout 2–4 hour videos lack the archival credibility Paul used to hit `$300K` on a single sleep channel (`$77 CPM`) with zero demonetizations.
4. **Huge Untapped Revenue & Authority Levers:**
   - **ZERO YouTube Shows / Playlists** (massive loss on Smart TV binge sessions & TV RPM!).
   - **ZERO Spotify Podcast distribution** (Paul makes `$20K+/mo` extra repurposing the exact same sleep audio on Spotify!).
   - **ZERO Off-Platform Brand Links** (X, IG, FB, Pinterest, Website in Studio -> Customization -> Links).
   - **100K Impressions Diagnostic Needed:** After `103` uploads with max `553` views, check 28-day Impressions in Studio immediately (`nFT1xNDprIk` Mistake #2)!

---

## 4. Prioritized Action Plan (Pending User Approval Before Implementing)

1. **[P0 — Immediate Studio Fixes (10 Minutes)]:**
   - Fix line 8 of local `channel-description.txt` (remove false `.srt` mention) and paste it live into YouTube Studio -> drops Description risk `0.30 -> 0.10` and unlocks `-0.08` Protection!
   - Create **4–5 distinct YouTube Shows** (e.g., *Polar & Sea Expeditions*, *Frontier Nights*, *Historic Storms & Blizzards*, *Ancient & Ice Age Worlds*) with Netflix-style artwork pinned to Home Tab.
   - Link matching off-platform brand accounts (X, IG, FB, Pinterest) in Studio -> Customization -> Links.
   - Check 28-day **Impressions** in YouTube Studio to determine whether the channel needs a packaging/niche-bend pivot or a clean brand relaunch.
2. **[P1 — Workflow Refactor (`Boring History v.2.2`)]:**
   - Strictly enforce **`3` flagship uploads/week** (`12–14/mo`, `>= 48h` apart) — stop uploading 27/month!
   - Break the `96.7%` `"for sleep"` title suffix lockstep: ensure at least **40%–50%** of titles have **no `"for sleep"` suffix** (clean documentary titles + varied curiosity hooks).
   - Ban the top recurring clichés & 5-grams (`for centuries`, `welcome back to`, `beneath the surface`, `thousands of tiny pockets of`, `at the foot of the bed`, `at two in the morning`) and push sentence burstiness `CV > 0.52` while breaking out of the thermal-insulation physics loop!
   - Blend **real public-domain historical engravings, archival photographs, museum paintings, and antique maps** alongside bespoke illustrations for the opening 15–20 minutes (hybrid non-AI visual credibility!).
3. **[P2 — Multi-Platform Revenue]:**
   - Distribute `Frozen History for Sleep` episode audio to **Spotify Podcasts** (same audio, zero extra scripting, high extra RPM + off-platform authority!).
