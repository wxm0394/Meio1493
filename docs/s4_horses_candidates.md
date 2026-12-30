# S4 Japanese Warhorse & Tack Asset Candidates

> **Note**: Investigation & stat design only (no imports or registrations).

---

## 1. Source Mod Comparison
| Source Mod | Fit | Assets | Rating |
| :--- | :--- | :--- | :--- |
| **Onin no Ran** | **Very high** (1467–1477) | Japanese saddles, breastplates, dragon/antler chamfrons, barding | **S-tier**: already physically imported into Meio1493 in S2 |
| **Gekokujo** | **High** (1560s) | Native-rigged renamed horses + Daimyo `sugoroku.brf` barded horses | **A-tier** (check sub-author notes for `sugoroku.brf`) |
| **East1135** | **Low** (12th c. China) | Song/Jin/Mongol iron cataphract barding | **C-tier**: style mismatch |

## 2. Already-Imported Onin no Ran Warhorses (Zero-Risk)
Present in `Meio1493/Resource/onr_items1.brf` with DDS textures in `Meio1493/Textures/`:
1. `dragon_horse` (`Textures/dragon_horse.dds`)
2. `deer_horse` (`Textures/deer_horse.dds`)
3. `samurai_horse` (`Textures/samurai_horse.dds`)

## 3. Candidate List & Proposed Stats
*(Baseline Native: `itm_hunter` 810g / 160 HP / 18 Armor / Req 3 / Spd 43 / Man 44 / Chg 24 / Scale 108; `itm_warhorse` 1224g / 165 HP / 40 Armor / Req 4 / Spd 40 / Man 41 / Chg 28 / Scale 110)*

| Planned Item ID | Source | BRF | Texture | Status | Price | HP | Armor | Req | Spd | Man | Chg | Scale |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `itm_onr_samurai_horse` | Onin no Ran | `onr_items1.brf` | `samurai_horse.dds` | In repo (inactive) | 880 | 155 | 22 | 3 | 42 | 45 | 22 | 102 |
| `itm_onr_dragon_warhorse` | Onin no Ran | `onr_items1.brf` | `dragon_horse.dds` | In repo (inactive) | 1350 | 170 | 46 | 4 | 39 | 42 | 27 | 104 |
| `itm_onr_deer_warhorse` | Onin no Ran | `onr_items1.brf` | `deer_horse.dds` | In repo (inactive) | 1500 | 175 | 48 | 4 | 40 | 43 | 28 | 105 |
| `itm_gk_kiso_horse` | Gekokujo | `sugoroku.brf`/native | `Kiso_horse.dds` | Not imported | 920 | 160 | 25 | 3 | 41 | 46 | 23 | 100 |
| `itm_gk_nanbu_horse` | Gekokujo | `sugoroku.brf`/native | `huangma.dds` | Not imported | 960 | 150 | 20 | 3 | 44 | 43 | 21 | 103 |
| `itm_gk_taishu_horse` | Gekokujo | Native mesh | Native tex | Not imported | 420 | 130 | 14 | 2 | 41 | 42 | 16 | 98 |
| `itm_gk_dosanko_horse` | Gekokujo | Native mesh | Native tex | Not imported | — | — | — | — | — | — | — | — |
| `itm_gk_hujiama` | Gekokujo Reimagined | `sugoroku.brf` | `hujiama.dds` | License TBD | — | — | — | — | — | — | — | — |

## 4. Rollout
- **Batch 1 (zero risk)**: register `samurai_horse`, `dragon_horse`, and `deer_horse` directly from `onr_items1.brf` in `module_items.py` and equip `hosokawa_hatamoto_cavalry`.
- **Batch 2 (optional)**: import Kiso/Nanbu horses from Gekokujo OSP to expand merchant variety.
