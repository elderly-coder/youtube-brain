# Hip-Hop Competitor List Audit (`data/competitors.json`)

**Date:** 2026-12-23  
**Applied To:** `Darius - rappers CNN/data/competitors.json` (`@rapcasebook`) & `Rap Redline Fox template/data/competitors.json` (`@rapredline`)  
**Tool:** `slop-detector-console` (30 videos/channel, live audit)  
**Original 15-Channel Backup:** [competitors_backup_2026-12-23.json](./competitors_backup_2026-12-23.json)

---

## Full 15-Channel Scorecard & Keep/Remove Decision

| # | Channel | Handle | Subs | Uploads (30d) | Slop Conf | Title | Visual | Cadence (`CV`) | Desc | Verdict |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | **ALL URBAN CENTRAL** | `@allurbancentral` | 2.9M | 128 | **`0.05`** | `0.09` | `0.01` | `0.34` (`0.40`) | `0.62` | **KEEP (GREEN)** |
| 2 | **SayCheeseTV** | `@saycheesetv` | 1.6M | 77 | **`0.05`** | `0.08` | `0.11` | `0.34` (`1.41`) | `0.85` | **KEEP (GREEN)** |
| 3 | **The Family** | `@thefamilytv_` | 458K | 24 | **`0.05`** | `0.09` | `0.01` | `0.25` (`0.41`) | `0.10` | **KEEP (GREEN)** |
| 4 | **VladTV** | `@vladtv` | 6.5M | 195 | **`0.05`** | `0.20` | `0.10` | `0.34` (`1.59`) | `0.10` | **KEEP (GREEN)** |
| 5 | **King Akademiks** | `@kingakademiks` | 1.1M | 86 | **`0.05`** | `0.12` | `0.02` | `0.34` (`0.63`) | `0.10` | **KEEP (GREEN)** |
| 6 | **No Jumper** | `@nojumper` | 5.0M | 127 | **`0.05`** | `0.10` | `0.03` | `0.34` (`1.46`) | `0.10` | **KEEP (GREEN)** |
| 7 | **RapAHolicz** | `@rapaholicz` | 216K | 7 | **`0.05`** | `0.08` | `0.10` | `0.43` (`0.07`) | `0.48` | **KEEP (GREEN)** |
| 8 | **The Art Of Dialogue** | `@theartofdialogue` | 1.2M | 76 | **`0.16`** | `0.10` | `0.39` | `0.34` (`1.75`) | `0.85` | **KEEP (GREEN)** |
| 9 | **1090 Jake** | `@endofsentence` | 1.2M | 15 | **`0.23`** | `0.70` | `0.07` | `0.25` (`0.21`) | `0.62` | **KEEP (GREEN)** |
| 10 | **Dripzine** | `@dripzine` | 26.1K | 30 | **`0.23`** | `0.70` | `0.14` | `0.46` (`0.22`) | `0.10` | **KEEP (GREEN)** |
| 11 | **Industry Beef** | `@industrybeef` | 36.8K | 43 | **`0.25`** | `0.69` | `0.03` | `0.34` (`0.59`) | `0.30` | **KEEP (GREEN)** |
| 12 | **Poetik Flakko** | `@poetikflakko` | 481K | 78 | `0.29` | `0.08` | **`0.58` RED** | **`0.69` RED** (`0.11`) | **`0.62` RED** | **REMOVED (3 RED sub-signals, >0.25 target)** |
| 13 | **Famezaar** | `@famezaar` | 9.2K | 44 | **`0.38` RED** | **`0.69` RED** | **`0.46` RED** | **`0.57` RED** (`0.17`) | `0.10` | **REMOVED (RED)** |
| 14 | **The Rap Plug** | `@therapplug-254` | 3.2K | 60 | **`0.40` RED** | **`0.70` RED** | `0.25` | `0.40` (`0.25`) | **`0.85` RED** | **REMOVED (RED)** |
| 15 | **Hip Hop News** | `@hiphopdailynewz` | 7.9K | **`0` (DEAD)** | `0.05` | `0.06` | `0.02` | `0.19` | `0.10` | **REMOVED (DEAD — 0 uploads/30d)** |

---

## Summary of Cleanup
- **Removed (4 channels):** `@therapplug-254` (`0.40` RED), `@famezaar` (`0.38` RED), `@poetikflakko` (`0.29` with Visual `0.58` RED + Cadence `0.69` RED + Desc `0.62` RED), and `@hiphopdailynewz` (`0` uploads in 30d — dead/inactive).
- **Kept (11 active GREEN channels, ALL `<= 0.25` Machine Confidence):** `@allurbancentral`, `@saycheesetv`, `@endofsentence` (1090 Jake), `@thefamilytv_`, `@rapaholicz`, `@industrybeef`, `@dripzine`, `@vladtv`, `@kingakademiks`, `@nojumper`, `@theartofdialogue`.
- **Important Packaging Note:** Even though `1090 Jake`, `Dripzine`, and `Industry Beef` are GREEN overall (`0.23–0.25`), their `Title Score` is `0.69–0.70` — use them strictly for **story/topic discovery and primary receipts**, NOT for copying ALL-CAPS title formulas (our v4.0 `packaging_guard.py` enforces `H1–H5` title diversity automatically!).
