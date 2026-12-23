# Internal Workflow Compliance Audit: <Workflow / Channel Folder Name>

- **Audit Date:** YYYY-MM-DD
- **Workflow Path:** `I:\Youtube Work\<Workflow Folder>`
- **Linked YouTube Channel(s):** <Channel Name / @handle>
- **Overall Risk Verdict:** `SAFE` / `NEEDS REFACTORING` / `HIGH RISK OF DEMONETIZATION`

---

## 1. Workflow Pipeline Inventory
*(Document every stage: Ideation -> Research -> Scripting -> Voiceover -> Visuals/B-Roll -> Editing -> Thumbnails -> Titles/Metadata -> Upload/Cadence -> Archiving.)*

---

## 2. Vulnerability Breakdown (Policy + Anti-Slop Detector Mapping)

| Pipeline Stage | What Is Currently Wrong | YouTube Policy / Detector Triggered | Severity |
| :--- | :--- | :--- | :---: |
| Script / Prompt Templates | | Inauthentic Content / `script_structure.py` | CRITICAL/HIGH/MED |
| Title Generation | | Inauthentic Content / `title_patterns.py` | |
| Thumbnail Templates | | Inauthentic Content / `visual_templates.py` | |
| Footage / Voice / Assets | | Reused Content / Copyright / AI Disclosure / Likeness | |
| Runtime & Upload Schedule | | S-CTS `Psi_A` / `cadence_and_account.py` | |
| Evidence Archive | | YPP Video Appeal Readiness | |

---

## 3. Drop-In Compliant Workflow Refactors
*(Exact prompt rewrites, title rotation matrices, 4+ thumbnail archetype rules, runtime ranges, licensing & appeal-archive steps.)*

1. **Fix 1:**
2. **Fix 2:**
3. **Fix 3:**

---

## 4. Verification Status
- [ ] Local scripts tested against `detection/check_local_scripts.py` (`score < 0.25`, 0 banned clichés)
- [ ] Titles tested against `title_patterns.py` (`score < 0.25`)
- [ ] Thumbnails tested against `visual_templates.py` (`score < 0.30`)
- [ ] Appeal evidence archive enabled for every new episode
