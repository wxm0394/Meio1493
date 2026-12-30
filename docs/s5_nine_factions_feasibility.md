# S5 Nine-Factions Feasibility Deep-Dive Report

**Base Branch**: `master` (test branch `temp_kingdom89_test` verified and switched back)
**Date**: 2026-10-10
**Red-Line Status**: Adult system guard & animation slots 503–514: 100% PASS

---

## 1. Recruit Source & Culture Slot Mechanism
- `module_scripts.py:321`: Hosokawa was assigned `fac_culture_1`, whose `slot_faction_tier_1_troop` (line 210) is `trp_swadian_recruit` (Rokkaku recruit).
- Village recruitment reads `slot_center_culture` -> `slot_faction_tier_1_troop` (lines 813–814, 38118, 38208).
- **Minimal fix**: expand cultures to `culture_1`–`culture_9` mapped 1:1 to `kingdom_1`–`kingdom_9`, binding each culture's `slot_faction_tier_1_troop` to its own T1 recruit.

## 2. Wiring `kingdom_8` / `kingdom_9` & Hosokawa Vassals
Files touched: `module_factions.py` (`kingdom_8` Akamatsu / `kingdom_9` Amago in draft; later finalized in `docs/id_mapping.md`), `module_troops.py`, `module_party_templates.py`, `module_strings.py`, `module_scripts.py`, `module_scene_props.py`.
Hosokawa (`module_troops.py:1118-1154`) keeps 1 monarch (`trp_kingdom_7_lord` Hosokawa Masamoto) + 7 inner retainers (`trp_knight_1_8`–`1_14`: Kozai Motonaga, Yakushiji Motoichi, Miyoshi Yukinaga, Yasutomi Motoie, Hosokawa Masakata, Ashikaga Yoshizumi, Ueno Naonaga).

## 3. Slot Hard-Limit & `temp_kingdom89_test` Verification
- `module_constants.py:260-268`: diplomacy slot stride = 10 (`120, 130, 140, 150`); `dplmc_slot_faction_attitude_begin = 160` (stride 40 to 199); `dplmc_slot_faction_policy_time = 200`.
- Total kingdoms capped at **10** (`player_supporters` = 14, `kingdom_1`–`9` = 15–23). Exactly full, zero overflow; an 11th kingdom would corrupt slot 160.
- `temp_kingdom89_test` build: WRECK `COMPILATION SUCCESSFUL` (0 errors), adult guard 100% PASS, game ran cleanly through frame 387 with zero errors (inactive shells safely skipped by `sfs_active` checks in `module_simple_triggers.py:988, 1975`).

## 4. Diplomacy Compatibility
- Core AI war/peace script: `script_randomly_start_war_peace_new` (`module_scripts.py:29902`), called daily (`module_simple_triggers.py:954`) and 70x at startup (`module_scripts.py:895-901`).
- Never force raw negative relations (breaks Dickplomacy truce/trade/alliance timers). Always call `script_diplomacy_start_war_between_kingdoms` (`module_scripts.py:29155`).

## 5. Historical Events & 1493 Year Display
- Daily triggers use `(store_current_day, ":cur_day")` (`module_simple_triggers.py:499`).
- Year display hook: `script_game_get_date_text` (`module_scripts.py:5461`) — change `(assign, ":cur_year", 1257)` at line 5468 to `1493`.

## 6. Equipment Gaps & Licensed Mod Sources
| Missing Gear | Faction | Temp Placeholder | Licensed Source | Asset / BRF / Texture |
|---|---|---|---|---|
| **Kanabo** | Asakura | `itm_club_with_spike_head` | *Life50-Furinkazan* | `dou_kanabo` (`sjwlgxinjia.brf`) |
| **Horoku-hiya** (grenade) | Ouchi | javelin/throwing knife | *Life50-Furinkazan* | `bombaaa` / `bombaaa_s` (`euro_armor.brf`) |
| **Ishimokko** (sling stones) | Ouchi | `itm_stones` | *Life50-Furinkazan* | `dou_stone_mokko`, `dou_stone_fly` (`gedandao.brf`, `dou_stones.dds`) |
| **Nodachi** | Yamana | `gk_nodachi_1`–`2` | *Gekokujo - Jouraku* | `gekokujo_weapons.brf` |
| **Hioki-ryu Yumi** | Rokkaku | `gk_yumi_1`–`4` | *Gekokujo - Jouraku* | `shcherbyna.brf` |

## 7. Face/Hair Coverage & Banners
- 5 East Asian male face textures + 15 male hairs; 9 female faces + 9 female hairs — sufficient per finalized rule (`docs/nine_factions.md`: distinguish soldiers by equipment/color palette, not faces).
- Banner 4-tuple (`module_constants.py:1812-1840`): `mesh_banner_*` -> `mesh_arms_*` -> `icon_banner_*` -> `spr_banner_*`; sources `50_banners.brf` and `gekokujo_banners.brf`.

## 8. Candidate Map Vertex Counts & Center Capacity
| Map Source | Vertices | X Range | Y Range | Z Range | Span (W × H) |
|---|---|---|---|---|---|
| **Meio1493 Base** | 20,791 | [-404.5, 409.6] | [-396.9, 399.7] | [-0.6, 16.0] | 814.1 × 796.6 |
| **Life50-Furinkazan** | 40,921 | [-483.3, 483.3] | [-286.7, 283.3] | [1.0, 6.9] | 966.7 × 570.0 |
| **Gekokujo - Jouraku** | 20,549 | [-516.7, 516.7] | [-516.7, 516.7] | [-0.7, 5.5] | 1033.3 × 1033.3 |
| **Onin no Ran** | 49,947 | [-192.9, 196.1] | [-197.8, 196.1] | [0.0, 16.5] | 389.1 × 393.9 |

Top-down renders saved in `docs/map_renders/`.

## 9. 1493 Historical Existence Check for Current Towns
All towns verified existing in 1493 (`town_01`–`town_09`, `town_11`–`town_12`, `town_14`–`town_15`, `town_17`–`town_22`), with one caveat: **`town_10` Wakayama** castle was built in 1585 (historical 1493 regional centers were Koyasan or Ota Castle).

## 10. Jouraku vs. Base `actions.txt` & Adult Slot Guard
- Two-handed overswing: base 0.61s vs. Jouraku `katana_overswing_version3` 0.44s (faster).
- Slash left: base 0.61s vs. `katana_slashleft_current` 0.50s.
- Slash right: base 0.61s vs. `katana_slashright_a` 0.39s.
- Ready bow: base 1.50s vs. `shcherbyna_yumi` 2.10s.
- Adult slots **503–514** (`female_fucker` to `female_cum`) are now protected by `tools/guard_actions.py` (SHA256 hash check), integrated into `tools/guard_adult_system.py`.
