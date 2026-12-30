# S3 Game Log Audit Report (`rgl_log.txt` Deep Inspection)

> **Source**: `/home/wxm/GOG Games/Mount Blade Warband/game/rgl_log.txt` (2026-10-09 test run, exited cleanly at Frame# 2196).
> **Scope**: Read-only audit tracing each warning to its BRF/mesh and checking S2 78-item white-texture risk.

## 1. Missing Materials Audit
All 7 warnings are **pre-existing base/harmless** (no S2/S3 runtime regressions):
1. `gekokujo_womanface_asian_4` on `female_head_ref3`, `female_head_ref2`, `female_head_ref`, `female_head_ref.lod3` (`Resource/gk_gekokujo_hair.brf`): editor alignment reference meshes; load order puts `gk_gekokujo_hair` (entry 30) before `gk_gekokujo_faces` (entry 32).
2. `gekokujo_manface_asian1` on `male_head_ref` (`Resource/gk_gekokujo_hair.brf`): same alignment reference mesh.
3. `cloth` on `saburo_bondaje.1` (`Resource/gk_new_faces_n_things.brf`): unused legacy mesh.
4. `eyepatch` on `saburo_bondaje_jap.1` (`Resource/gk_new_faces_n_things.brf`): unused legacy mesh.

## 2. Missing Textures Audit — S2 78-Item White-Texture Risk
- **`gekokujo_weapons` & `gekokujo_weapons_specular`** (`Resource/gk_gekokujo_weapons.brf`): come from unused legacy material `gekokujo_weapons_old`. Both `.dds` files exist on disk, and all 18 S2 Japanese weapons bind `gekokujo_weapons_1` or `gekokujo_weapons_2` (fully intact). **Zero impact on S2 items (0 white meshes)**.
- **`min_itm_armor_arena_*`** (11 warnings from `Resource/armours.brf`): pre-existing base arena armor warnings, unrelated to S2 Japanese items.
