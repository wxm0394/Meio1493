# S5 Skeleton Survey Report (`docs/s5_skeleton_survey.md`)

**Branch**: `nine-skeleton`
**Date**: 2026-10-11
**Type**: Read-only survey (zero source edits)
**ID Mapping Basis**: `docs/id_mapping.md`
**Sub-reports**: `part1` (entry locations), `part2` (culture ID impact), `part3` (K2 troops & modmerger).

---

## A.1 Required Entries to Add/Modify for K8 & K9
- **Faction (`module_factions.py`)**: add `kingdom_8` (Hatakeyama Soshu) and `kingdom_9` (Amago) before `kingdoms_end`. Update `default_kingdom_relations` and outlaw/deserter relation lists if needed.
- **Culture (`module_factions.py`)**: add `culture_7` (Hosokawa), `culture_8` (Hatakeyama Soshu), `culture_9` (Amago); rename `culture_2` (Akamatsu) and `culture_3` (Hatakeyama Bishu) to match `docs/id_mapping.md`.
- **Monarchs / Pretenders / Lords / Ladies (`module_troops.py`, red-line file)**: place `kingdom_8_lord` / `kingdom_9_lord` within `[kings_begin, kings_end)`; lords as `knight_8_*` / `knight_9_*` within `[lords_begin, lords_end)`; ladies as `kingdom_8_lady_*` / `kingdom_9_lady_*` within `[kingdom_ladies_begin, kingdom_ladies_end)`. Preserve `tf_male`/`tf_female` flags only.
- **Strings (`module_strings.py`)**: `str_faction_title_male_8/9`, `str_faction_leader_title_male_8/9`, `str_kingdom_8_adjective`, `str_kingdom_9_adjective`.
- **Banners (`module_scene_props.py`)**: `spr_ctf_flag_kingdom_8`, `spr_ctf_flag_kingdom_9`.
- **Reinforcements (`module_party_templates.py`)**: `pt_kingdom_8_reinforcements_a/b/c`, `pt_kingdom_9_reinforcements_a/b/c`.
- **Guards / Messengers / Deserters / Prison Guards**: bound in `initialize_faction_troop_types` (`module_scripts.py:7536+`).
- **Range constants (`module_constants.py`)**: all `begin`/`end` sentinels stay unchanged; new entries placed inside existing ranges are included automatically.

## A.2 ID Shift Impact of Adding `culture_7`–`culture_9`
- **No hard-coded numeric ID risk** detected.
- **Must fix 1 modulo array (`trees_scripts.py:160`)**: `(val_mod, ":num", 6)` collides `culture_7/8/9` onto `1/2/3` (`7 % 6 = 1`). Fix: change to `mod 9` and add 3 `pic_arms_*` meshes.

## A.3 Hosokawa `culture_1` -> `culture_7` (4 Locations)
1. `module_scripts.py:321` (`game_start`)
2. `module_scripts.py:7554-7609` (`initialize_faction_troop_types` — add branches for `culture_7/8/9`)
3. `d2026_scripts.py:20194` (`kct_restore_native_guards` — add branches for `culture_7/8/9`)
4. `trees_scripts.py:160` (`mod 6` -> `mod 9`)

*Note*: Troop definitions carry no direct culture field (resolved via faction slot).

## A.4 K2 `vaegir_*` Troop Count & Minimal In-Place Plan
- Keep `vaegir_*` IDs in place; update display names/gear/text via `troop_equipment_overrides` (`d2026_troops.py`) and an analogous `troop_name_overrides` helper (not yet written).

## A.5 `d2026_*.py` & `modmerger`
- Prefer putting new templates/overrides in `d2026_*` files with `def modmerge` while keeping troop/lord ID order constraints intact.

## A.6 Provenance of "288 items" and "91 items"
- **"288 items"**: verified from `incoming_items.py` (`len(incoming_items) == 288`).
- **"91 items"**: sum of heuristic "Japanese" column in `incoming/item_categories.md` (not a code constant).

## Deferred / Out of Scope This Turn
Troop trees, diplomacy pairings, Amago side selection, new centers, town names, banner textures, character biographies.
