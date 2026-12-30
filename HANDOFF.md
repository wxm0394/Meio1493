# HANDOFF

## Project
1493 Meio Coup mod, built on Dickplomacy Reloaded (*Onin no Ran Reforged*).

## Current Status (Updated 2026-12-18; `main` @ `00880f4` / branch `feat/s5-s6-wrapup` @ `5ea3ae5`)

### 2026-12-14 / 12-15 Progress
- **2026-12-14 four commits to `main` (pushed directly by Antigravity)**: `8c2c87a` P0–P2 stability, K8 Hatakeyama Soshu / K9 Amago troops & reinforcement templates, Simplified Chinese localization, Sengoku land/naval AI (`sengoku_ai_mission_templates.py` / `sengoku_naval_mission_templates.py` injected via ModMerger); `4f71bec` Kyoto `town_6` scene, prop table, cherry-blossom particles; `fce014d` preserve `choose_scenes` menu and regenerate IDs; `f3d2506` fix coordinates for 52 settlements.
- **2026-12-15 s5 batched salvage (never merge the entire branch directly)**: `antigravity/s5-yamana-troops` has 75 commits; cherry-picked final states by topic: Batch 1 `05b1f26` (Yamana 6 + Hosokawa 13 troops, dual-root troop tree, K6/K7 reinforcements, 49 equipped items); Batch 2 `60e3798` (animations final state; entries 503–514 match prior `main` byte-for-byte); Batch 3 `b8a31e0` (full item catalog import, dedup, localization); Batch 4 `f53d9d0` (scene test bench, UI, music, tools — PR #13). Minimal local fix `c179f83` restored 18 NPCs for `town_26..28` and split a mistyped tuple on Yamana Lv21 Odachi troop; merged locally with regenerated IDs (`85ed42b`, PR #13 merged).
- **Local verification (Antigravity, 2026-12-15, Kali)**: Full backup at `Meio1493_source_bak_20261215`; 3 rounds of `python2 compile.py` succeeded with 0 errors and 0 ghost IDs; `item_kinds1.txt` has 2,802 items and 0 duplicates (23 `scene_props` duplicate warnings are pre-existing on `main`); 397 BRFs 0 missing; 131 K6–K9 meshes/materials/DDS complete; test-bench & Kyoto `town_6` `.sco` complete; 675 animations, 87 music tracks complete.
- **Yamana Lv14 black armor: none exists**. All 4 Lv14 cuirasses verified via BRF mesh + DDS render to be vermilion-lacquer red (`yamana_lv14_armor_proof.png`, not an in-game screenshot). The issue cited by the 2026-10-20 halt order is resolved, though **the user has not formally lifted the halt order**.
- **2026-12-16 `dfd11f2` (S5 Lords + S6 1493 Nine-Faction Western Japan Overhaul)**:
  - Repositioned all 203 settlements/points on real `map.txt` (`x∈[-764, 198.7], y∈[-398.2, 330.2]`): 25 towns, 48 castles, 110 villages, 7 ports, 5 training grounds, 8 bandit lairs; 0 bad terrain, 0 cross-sea bindings.
  - Changed `kingdom_2` from out-of-bounds Ecchu-Kubo to **Akamatsu Clan (`赤 松 家`)**, taking Harima/Bizen/Mimasaka/Bitchu (Okishio, Himeji, Okayama, Innosho + 8 castles, 20 villages).
  - Added full **Shikoku + Awaji Island** (Shozui, Oko, Sumoto, Hiketa, Amagiri, Yuzuki, Itajima, Nakamura + 18 villages under Hosokawa Keicho), **Northern Kyushu** (Hakata, Moji, Kokura, Tachibanayama, Dazaifu, Bungo Funai + 12 villages under Ouchi), and **mid-Sanyodo**.
  - Added 13 historical 1493 retainers for **Hosokawa Keicho (`kingdom_7`)** (`trp_knight_7_1..13`), bringing Hosokawa to **21 lords**, matching Ouchi (21).
  - WRECK compile passed, 12 `tools/guard_adult_system.py` checks passed, and 20,682-line D16 Chinese spacing check passed 100%.
- **2026-12-18 `feat/s5-s6-wrapup` (`1e25b88` → `91ee61f` → `5ea3ae5`)**:
  - `1e25b88`: Replaced `kingdom_2` Akamatsu with 21 historical 1493 lords and fixed 18 anachronistic noblewomen (`module_troops.py` + `languages/cns/troops.csv`).
  - `91ee61f`: Disabled 23 Calradia ghost settlements (`town_23`, `castle_49..70`) via `pf_disabled`; bound 7 historical 1493 seaports (`port_1/2/6/12/13/15/19` ↔ `town_1/2/28/14/11/15/17`) and cleared stale inland port bindings.
  - `5ea3ae5`: Cleaned 315 residual Calradia Chinese strings across 7 `languages/cns/*.csv` files to 0 hits (10,341 lines D16 clean); removed `itp_merchandise` from `srp_lute` so missing-texture lute doesn't spawn in shops.
- **2026-12-18 `feat/s7-public-bathhouse` (S7 Scene 1: Tainted Paths Public Bathhouse / Sento)**:
  - Added zero-red-line ModMerger module `tp_bath` (`tp_bath_scene_props.py`, `tp_bath_scenes.py`, `tp_bath_mission_templates.py`, `tp_bath_game_menus.py`).
  - Added 4 missing props (`5_stand_cloth`, `5_grate`, `5_mill_flour_sack_desk_a`, `0_3_h_2`), registered `scn_public_bath` and `mt_tp_public_bath_visit` (EPs 0–31, adults only, zero `trp_kidnapped_girl`).
  - Added town menu entry & camp test-bench teleport; created `tools/import_tp_bathhouse.py` for automated asset extraction and Linux `cwe_*` shader downgrade.
- **2026-12-19 `feat/s8-regional-japanese-scenes` (S8 Scene 2: 5 Regional Western Japan Cultures)**:
  - Bound 25 unique Japanese halls, 15 town streets, 14 inns, 5 shop tiers, 23 dojos, and 5 prison tiers across **25 towns** (preserving Kyoto `p_town_6`), plus 22 regional keeps/prisons across **48 castles**, with `tools/verify_s8_scenes.py`.
- **2026-12-19 `feat/s9-adult-scene-redirect` (S9 Adult Scene Redirect & Localization)**:
  - Redirected `town_brothel` from `scn_tavern` to `scn_public_bath` via ModMerger while keeping `script_start_fucking` / `mt_fucking` bed EPs 1–5 untouched.
  - Added 24 D16-compliant Japanese translations in `game_menus.csv` / `quick_strings.csv` / `troops.csv` and `tools/verify_s9_adult_scenes.py`.
- **2026-12-19 `feat/s10-meio-coup-event` (S10 1493 Meio Coup & Ashikaga Yoshiki Restoration Line)**:
  - Set `trp_kingdom_7_pretender` to **Ashikaga Yoshiki** (placed at Yamaguchi `p_town_5`) and `trp_kingdom_2_pretender` to **Akamatsu Masahide**.
  - Configured April 1493 diplomacy (Hosokawa/Soshu vs Bishu, Akamatsu vs Yamana wars; alliances; Ouchi vs Hosokawa/Amago `-25`).
  - Added ModMerger module `meio1493_coup` with Day-1 coup choice popup and `tools/verify_s10_meio_coup.py`.
- **Stage status**: S5/S6 wrap-up code complete on branch pending merge & compile; **live in-game new-save smoke test not yet run**—do not mark fully complete.

### Open / Pending Items
1. **10 live in-game smoke checks unverified** (machine was running `SnS_remake`): startup, Yamana/Hosokawa upgrade chains, dual-root troop tree UI, reinforcements, animations, camp test bench + `choose_scenes` + Kyoto `town_6`, music/UI/faces, Sengoku AI regression, new-save save/load. Old saves are incompatible.
2. **Merge `feat/s5-s6-wrapup`** into `main`, recompile locally with `python2 compile.py`, run `guard_adult_system.py`, and smoke-test map/pathfinding.
3. **Catalog asset gaps**: 14 non-loadout catalog items lack materials/textures (2 missing material: `gekokujo_white_rice`, `sg_china_weapon`; 11 missing 5 DDS; 1 case mismatch `lute_diff.dds` vs `Lute_diff.dds`); `required_gde_textures_list.txt` flags 10 missing DDS. Does not affect K6–K9 loadouts.
4. **Incoming binaries** (~62.9 MB BRF/DDS/tar.gz) are local-only (not in git); keep `antigravity/s5-yamana-troops` until salvage is fully verified.

### Local Paths & Push Workflow
- `Meio1493_source` on Kali is not a git repo; push to `main` via `~/Meio1493-push` after copying regenerated `ID_*.py`.
- `Resource/`, `Textures/`, `SceneObj/`, `map.txt` are local-only.
- `ID_*.py` are generated artifacts: never hand-merge or hand-edit.

### Earlier History (Pre-2026-12-15, Kept for Reference)
- **Active female face system**: East1135 28-key `female_head_diaochan` (9 face textures `face_01`–`face_09`, 25 hairs, 0 eyelashes; males use `male_head`, 28 keys, 36 textures, 23 hairs, 5 beards).
- **Shader downgrade**: 84 `faceshader_high_specular` references across 6 BRFs downgraded to `faceshader`.
- **S2 accepted**: 78 Japanese equipment items verified (`s2_done` tag).
- **Abandoned approaches**: D9 token-quota rush (voided), Jouraku FCO head (modern/glossy, white eyelash bug on Linux OpenGL), Native female head (low poly, Western features).

## External Asset Registry
| Prefix / Asset | Source Mod | License Status | Reference |
|---|---|---|---|
| `onr_` | Onin no Ran | **Open-source OSP** | `docs/licenses/osp_licenses.md` |
| `gk_` (weapons/armor/kasa) | Gekokujo | **Open-source** | `docs/licenses/osp_licenses.md` |
| `gk_gekokujo_hair` (15M / 9F) | Gekokujo | **Open-source** | `docs/licenses/osp_licenses.md` |
| `meshes_face_gen2.brf` (`female_head_diaochan`) | East1135 v1.3 | **Authorized** | 石锤部落; `docs/licenses/permission_record.md` |
| `face_01.dds`–`face_09.dds` (9) | East1135 v1.3 | **Authorized** | 石锤部落; `docs/licenses/permission_record.md` |
| Japanese props/textures/scenes/SFX | Life50-Furinkazan | **Authorized** | `docs/licenses/permission_record.md` |
| `shcherbyna_yumi`, `psiphoon_katana` | Jouraku / OSP | **Open-source OSP** | `docs/licenses/osp_licenses.md`, `docs/s4_anim_plan.md` |

## Adult-System Manual Regression Checklist (Pending User Verification)
| # | Check | Trigger | Expected | Status |
|---|---|---|---|---|
| 1 | Tavern waitress adult entry/exit | Tavern NPC adult interaction | Clean undress/entry, no errors/crash | `[ ] Pending` |
| 2 | Post-battle captive adult trigger | Capture female hero/prisoner | Correct nude mesh, no missing textures | `[ ] Pending` |
| 3 | Undress morph consistency (`type += 2`) | `skins[1]` → `skins[3]` | Hair, face, morphs 100% preserved | `[ ] Pending` |
| 4 | Dress restore consistency (`type -= 2`) | `skins[3]` → `skins[1]` | Outfit/face/hair restored cleanly | `[ ] Pending` |
| 5 | `calfwoman` (`skins[5]`) | Unequip boots / dressing | Clean skinning, no tearing | `[ ] Pending` |
| 6 | Male entry/exit (`type += 2` / `-= 2`) | `skins[0]` ↔ `skins[2]` | Clean male face, beard & hair preserved | `[ ] Pending` |

## General Rules
1. Base is Dickplomacy Reloaded—swap data/assets, not core gameplay mechanics.
2. Read `HANDOFF.md` at session start; update and commit at session end.
3. Prefix all external assets (`gk_`, `onr_`, `tp_`); never overwrite existing IDs.
4. Keep shaders Linux OpenGL-compatible; never introduce Windows-only shaders.
5. Every session must end compiling cleanly.
6. Set `ONR_DEBUG_MENUS = 0` in `module_constants.py` before release.

## Adult-System Red-Line Files
| File | Level | Rule |
|---|---|---|
| `header_troops.py` | **Do not touch** | Never alter `tf_` flags or `troop_type_mask` (`0x0F`) |
| `module_skins.py` | **No add/remove skins** | Keep exact 6 skins (`0–5`); never add indices `6/7` |
| `module_mission_templates.py` | **No undress/exit edits** | Never touch `type += 2` / `type -= 2` blocks |
| `module_scripts.py` | **No gender-check edits** | Never alter `script_cf_dplmc_troop_is_female` parity mod |
| `module_troops.py` | **Controlled troop types** | Use only `tf_male` (`0`) or `tf_female` (`1`) |

## Boundary-Bend Log (2026-12-15)
- With user authorization on 2026-12-15, S5 touched `module_animations.py`, `module_mission_templates.py`, and `module_scripts.py`; adult-system red-line logic (`type += 2` / `type -= 2`, gender checks) and animations 503–514 remained untouched. `module_troops.py`, `header_troops.py`, and `module_skins.py` were not modified.
