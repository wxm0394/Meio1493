# 1493 Current Status & Asset Audit Report (docs/s5_status_audit.md)

## 1. Kingdom Center Ownership (Towns / Castles / Villages)

| Kingdom ID | Faction | Static `parties.txt` | `game_start` Script | Analysis |
|---|---|---|---|---|
| `fac_kingdom_1` | Rokkaku | 0 / 0 / 0 | 2 / 6 / **0** | All villages neutral (ordering bug) |
| `fac_kingdom_2` | Etchu Kubo | 0 / 0 / 0 | 4 / 8 / **0** | Same |
| `fac_kingdom_3` | Hatakeyama Bishu | 0 / 0 / 0 | 4 / 7 / **0** | Same |
| `fac_kingdom_4` | Asakura | 0 / 0 / 0 | 3 / 7 / **0** | Same |
| `fac_kingdom_5` | Ouchi | 0 / 0 / 0 | 3 / 8 / **0** | Same |
| `fac_kingdom_6` | Yamana | 0 / 0 / 0 | 4 / 8 / **0** | Same |
| `fac_kingdom_7` | **Hosokawa Keicho** | 0 / 0 / 0 | **2 / 4 / 0** | 2 towns, 4 castles, 0 villages |
| `fac_kingdom_8` | Hatakeyama Soshu | 0 / 0 / 0 | 0 / 0 / 0 | Reserved shell |
| `fac_kingdom_9` | Amago | 0 / 0 / 0 | 0 / 0 / 0 | Reserved shell |

### Root Cause of Zero Villages & Minimal Fix
`module_scripts.py` lines 365–397 (`fill_village_bound_centers`) runs before castles/towns receive factions (lines 661–739), so all 110 villages inherit `fac_neutral`. Fix (insert after line 740):
```python
(try_for_range, ":cur_village", villages_begin, villages_end),
  (party_get_slot, ":bound_center", ":cur_village", slot_village_bound_center),
  (store_faction_of_party, ":center_fac", ":bound_center"),
  (call_script, "script_give_center_to_faction_aux", ":cur_village", ":center_fac"),
(try_end),
```

## 2. Lord Counts & Hosokawa Inner Retainers
- Rokkaku: 14 | Etchu Kubo: 21 | Hatakeyama Bishu: 21 | Asakura: 21 | Ouchi: 21 | Yamana: 21 | **Hosokawa: 8** (`kingdom_7_lord` Masamoto + `knight_1_8`–`1_14`: Kozai Motonaga, Yakushiji Motoichi, Miyoshi Yukinaga, Yasutomi Motoie, Hosokawa Masakata, Ashikaga Yoshizumi, Ueno Naonaga) | K8/K9: 0.
- Masamoto is statically assigned `town_6` (Kyoto Muromachi) at line 749; the 7 retainers are assigned dynamically via `script_assign_lords_to_empty_centers` (line 808).

## 3. Japanese Warhorse BRF & Engine Log Check
- `Resource/onr_items1.brf`: **36 textures**, **35 materials**, **268 meshes**.
- `samurai_horse` and `deer_horse` share identical geometry (35,864 bytes) with different material/texture slots; `dragon_horse` is a distinct mesh. All three have Flags = `0x00000000`.
- `rgl_log.txt` (stale from `2026-10-10 18:31:14`): 7 total "Unable to find" lines; **0** `samurai_horse` warnings (resolved).
