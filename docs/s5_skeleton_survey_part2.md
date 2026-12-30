# S5 Skeleton Survey Part 2: Culture ID Expansion Impact

**Date**: 2026-10-11 | **Branch**: `nine-skeleton` | **Type**: Read-only survey
**Mapping**: K1 Rokkaku, K2 Akamatsu, K3 Hatakeyama Bishu, K4 Asakura, K5 Ouchi, K6 Yamana, K7 Hosokawa, K8 Hatakeyama Soshu, K9 Amago (`culture_N` 1:1 with `kingdom_N`).

## 1. Culture ID Shift Impact (`ID_factions.py`)
- Adding `culture_7`, `culture_8`, `culture_9` between `culture_6` and `player_faction` shifts downstream auto-generated IDs cleanly.
- `is_between` checks (`cultures_begin = "fac_culture_1"`, `cultures_end = "fac_player_faction"`) automatically include the new cultures.
- Zero hard-coded numeric culture IDs found.

## 2. Culture-Indexed Array Collision (MUST FIX)
- **`trees_scripts.py:160`**: `(val_mod, ":num", 6)` causes `culture_7/8/9` to collide with `1/2/3` (`7 % 6 = 1`). Fix to `mod 9` and supply 3 `pic_arms_*` meshes. (Line 21 is a commented-out copy — ignore.)

## 3. Exact Edit List for Hosokawa `culture_1` -> `culture_7`
1. `module_scripts.py:321` (`game_start`): change `fac_culture_1` -> `fac_culture_7`.
2. `module_scripts.py:7554-7609` (`initialize_faction_troop_types`): add `culture_7`, `culture_8`, `culture_9` branches after L7609 before `try_end`.
3. `d2026_scripts.py:20194-20230` (`kct_restore_native_guards`): add `culture_7`, `culture_8`, `culture_9` branches.
4. `trees_scripts.py:160`: change `mod 6` -> `mod 9`.

No troop-level culture field exists; no `module_constants.py` edits required.
