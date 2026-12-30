# 1493 Meio Coup Mod Asset Inventory and Gap Report (GAP_REPORT)

## 1. Target Era Baseline & Background
- **Era Positioning**: Late Muromachi shogunate Japan (around the 1493 Meio Incident).
- **Historical Characteristics**:
  - **Strictly no firearms (teppo)**: The Portuguese did not introduce matchlocks to Japan until 1543 (Tanegashima), a full 50 years later.
  - **Strictly no multi-tiered/watchtower-style high tenshu**: Large castle keeps only emerged in the Azuchi-Momoyama period (1570s Azuchi Castle). Late Muromachi fortifications were earthen-and-timber mountain castles (*yamajiro*) built around earthworks, dry moats, wooden palisades, and simple watchtowers, or flatland clan mansions (*yashiki*).
  - **Armor dominated by kozane-based domaru, haramaki, classical o-yoroi, and hara-ate**: Late-period forged iron-plate *tosei-gusoku* (such as okegawa-do, yukinoshita-do, nanban-do) had not yet appeared or were extremely rare.
  - **Strong court noble (kuge) culture**: The shogunate sat in Muromachi, Kyoto; political struggles among the Ashikaga shoguns and court nobles such as Hosokawa, Hino, and Sanjo were frequent, requiring court/aristocratic attire.

---

## 2. Six Core Asset Categories Comparison Table

| Category | Subcategory | Gekokujo Status | Tainted Paths Status | 1493 Era Verdict | Rationale & Recommendation |
|---|---|---|---|---|---|
| **Weapons** | Tachi / Nodachi | Yes (21) | Missing (European/misc) | **Fully suitable** | Primary sword for late Muromachi cavalry and elite samurai. Keep all, import with `gk_` prefix. |
| | Naginata | Yes (11) | Missing | **Fully suitable** | Primary polearm for warrior monks and samurai. Keep all. |
| | Yari (Spears) | Yes (25) | Missing | **Fully suitable** | Su-yari, fukuro-yari, bamboo spears match intensive infantry combat trend. Keep. |
| | Yumi (Bows) | Yes (15) | Missing | **Fully suitable** | Heavy bows and bamboo bows, main ranged weapon. Keep. |
| | Katana / Wakizashi / Tanto | Yes (11 katana + multiple tanto) | Missing | **Fully suitable** | Infantry draw-cut techniques spread widely, fitting mid-to-late Muromachi development. Keep. |
| | Teppo / Matchlock | Yes (5 firearms + 2 ammo) | Missing (some European muskets) | **Severely anachronistic** | 50 years too late. **Strictly do not import**; exclude from module. |
| **Armor & Helmets** | Tatami-gusoku / Haramaki | Yes (9) | Missing | **Fully suitable** | Typical armor for foot soldiers and lower-to-mid samurai. Keep. |
| | Kozane / Kebiki-odoshi Domaru | Yes (21 `gekokujo_kebiki_*`) | Missing | **Fully suitable** | Typical high-ranking Muromachi samurai armor. High-priority import. |
| | Okegawa-do / Plate-laced gusoku | Yes (30+) | Missing | **Anachronistic** | Mid-16th-century mass-produced plate armor developed against firearms. Recommendation: drop Oda/Tokugawa/Date clan-crest variants; keep only 2–3 plain variants renamed as ashigaru torso armor as temporary filler. |
| | Nanban Armor | Yes (6) | Missing | **Severely anachronistic** | Adapted from Western cuirasses, appeared after the 1570s. **Strictly delete / do not import**. |
| | Eboshi Kabuto | Yes (multiple) | Missing | **Fully suitable** | Folded and standing eboshi-shaped helmets, classic Muromachi style. Keep. |
| | Suji-Bachi Kabuto | Yes (multiple) | Missing | **Fully suitable** | Classic Muromachi helmet. Keep. |
| | Jingasa / Sugegasa | Yes (30+) | Missing | **Partially suitable** | Plain conical hats fit; late Sengoku clan-crest jingasa are anachronistic and must have crests removed. |
| | Momonari Kabuto | Yes (12) | Missing | **Severely anachronistic** | Derived from Portuguese helmets; late-period item. **Strictly delete / do not import**. |
| **Court Noble Attire** | Kuge court robes (sokutai / ikan / noshi / kariginu) | **Missing** | Missing | **Severely missing** | Gekokujo only has samurai hakama/haori and commoner kimono, lacking court robes. Before S5, source externally or temporarily use high-tier monk robes / hitatare. |
| | Court female attire (junihitoe / uchiki) | **Missing** | Missing | **Severely missing** | Gekokujo only has standard female kosode kimono (`gekokujo_kimono_3_*`). Needs gap filling. |
| **Everyday Clothing** | Samurai daily wear (hitatare / hakama / haori) | Yes (18) | Missing | **Fully suitable** | Fits everyday samurai dress. Keep. |
| | Townsperson / laborer wear (kosode / noragi) | Yes (6) | Missing | **Fully suitable** | Fits commoners and merchants. Keep. |
| | Monk / yamabushi / miko robes | Yes (4) | Missing | **Fully suitable** | Essential for Ikko-ikki, Tendai, etc. Keep. |
| | Female townsperson casual wear | Yes (6) | Missing | **Fully suitable** | Usable for urban female NPCs. Keep. |
| **Scenes** | Town scenes | Yes (262 scenes) | Missing | **Fully suitable** | Wooden machiya, shops, and nagaya structures, zero anachronism. Selected in S8. |
| | Mansion / samurai residence | Yes (multiple props & scenes) | Missing | **Fully suitable** | Tatami, shoji, and folding screens present, fitting 1493 lord residences. Selected in S8. |
| | Mountain castles (*yamajiro*) | Yes (257 castle scenes) | Missing | **Fully suitable** | Gekokujo castles are medieval earthwork/watchtower/wood-gate mountain forts with no modern tenshu. Excellent match. |
| | Temples | Scarce (props exist, few standalone scenes) | Missing | **Partially missing** | Build Enryaku-ji / Hongan-ji by assembling mansion/castle props. |
| | Public bathhouse / sento | Missing | **Yes** (`scn_public_bath.sco`) | **Fully suitable** | Tainted Paths includes a complete bathhouse scene with lightweight props; core S7 import target. |
| **Banners / Sashimono** | Back-mounted sashimono | Yes (45) | Missing | **Partially suitable** | Plain sashimono usable; Oda/Tokugawa/Date late-period crests are **anachronistic/wrong-faction** and must be replaced with Hosokawa, Hatakeyama, Ouchi, Yamana, etc. |
| | Overworld banners / battle standards | Keep native | Missing | **Pending replacement** | Create 1493 major daimyo banners (Hosokawa nine-stars/two-bars, Ouchi diamond, etc.). |

---

## 3. Deep Analysis of Tainted Paths Assets & Bathhouse Scene
- **Inspection Method**: Tainted Paths has no Module System source; analyzed directly from compiled `scenes.txt`, `scene_props.txt`, and binary scene mesh `SceneObj/scn_public_bath.sco`.
- **Bathhouse scene (`scn_public_bath.sco`) dependencies**:
  - File size: 14,204 bytes.
  - Contains only **19 prop types, 37 total placed instances** — far simpler than expected.
  - **Native props (no external import needed)**:
    - `spr_arena_barrier_b` (14)
    - `spr_barrier_4m` (2), `spr_barrier_8m` (1), `spr_ramp_12m` (1)
    - `spr_table_round_b` (1), `spr_cup` (2), `spr_bowl` (1), `spr_jug` (1), `spr_candle_b` (1)
  - **Tainted Paths exclusive custom props (must port or replace in S7)**:
    - `spr_carpet_with_pillows_a`, `spr_carpet_with_pillows_b` (carpets and cushions)
    - `spr_5_stand_cloth` (cloth drying/hanging rack)
    - `spr_5_grate` (floor/drain grate)
    - `spr_5_mill_flour_sack_desk_a` (bathhouse storage counter)
    - `spr_0_3_h_2` (bath water surface / tub body, key model)
    - `spr_light_red`, `spr_city_fly_day`, `spr_city_fire_fly_night` (lighting / ambient insect particles)
  - **Unreadable / attention items**:
    - Lacks scene-specific entry point script logic; S7 must properly register entry points (0, 1, 2...) in `module_scenes.py`.

---

## 4. Adult Content & Female Character Audit
### 4.1 Character List & Age Assessment
- **Gekokujo female characters**:
  - 100+ noblewomen (`kingdom_*_lady_*`): all adult ladies. Names mostly come from late Sengoku (Lady Matsu, Lady Gracia, Lady Yodo); must be revised in S5.
  - Sengoku female warriors: Kaihime, Sen, Tsuruhime, Ii Naotora — none were born by 1493; listed as anachronistic.
  - Female companions: includes Touhou Project easter-egg characters (Youmu, Meiling, etc.); statted as adults, but break historical immersion.
  - **Minor character block**: `trp_kidnapped_girl` — **strictly prohibited** from attaching any adult interactions.
- **Tainted Paths female characters**:
  - Includes `trp_prostitute_1` through `trp_prostitute_48` (48 adult courtesan/attendant NPCs).
  - Various female townsfolk, travelers, and female fighters.
  - Strictly ensure every NPC attached to bathhouse/inn interactions is a compliant adult female character.
