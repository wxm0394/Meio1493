# S5 Skeleton Survey Part 1: Entry Locations for K8/K9

**Branch**: `nine-skeleton` | **Date**: 2026-10-11 | **Type**: Read-only survey
**ID Mapping**: `docs/id_mapping.md` (K1 Rokkaku, K2 Akamatsu, K3 Hatakeyama Bishu, K4 Asakura, K5 Ouchi, K6 Yamana, K7 Hosokawa/Shogunate, K8 Hatakeyama Soshu, K9 Amago).

## 1. Factions & Cultures (`module_factions.py`)
- Add `kingdom_8` / `kingdom_9` before `kingdoms_end`. Check `default_kingdom_relations` (L20) and outlaw/deserter relation lists (L24, 31, 65, 70–72).
- Add `culture_7/8/9`. Note: `culture_2` displays "Ashikaga" and `culture_3` displays "Hatakeyama" — align names to `id_mapping.md` (K2 Akamatsu / K3 Bishu) in Phase B.

## 2. Troops (`module_troops.py`, red-line file)
- Monarchs: `kings_begin = "trp_kingdom_1_lord"` (L1561), `kings_end = lords_begin` (L1562).
- Pretenders: `tf_hero|tf_unmoveable_in_party_window` (add `tf_female` for female only; L1414, 1435).
- Lords: `lords_begin = "trp_knight_1_1"` (L1558), `lords_end = pretenders_begin` (L1559). Use `knight_8_*` / `knight_9_*`; equip via `d2026_troops.py` `troop_equipment_overrides` (already handles 67 lords).
- Ladies: `kingdom_ladies_begin = "trp_knight_1_1_wife"` (L1550), `kingdom_ladies_end = "trp_heroes_end"` (L1551). Name consistently as `kingdom_8_lady_*` / `kingdom_9_lady_*`.

## 3. Strings, Banners, Reinforcements & Scripts
- `module_strings.py`: titles & adjectives (`str_kingdom_8_adjective`, `str_kingdom_9_adjective`, L2258–2264 pattern), wired in `module_scripts.py:1225-1230`.
- `module_scene_props.py` (L1263–1268): CTF banner props, wired in `module_scripts.py:564-570`.
- `module_party_templates.py`: `reinforcements_a/b/c` (can live in `d2026_party_templates.py` `modmerge`), wired in `initialize_faction_troop_types` (`module_scripts.py:7536+`).
- Placeholder guards/messengers/deserters: blank gear per D14, labeled "TBD".
- `module_scripts.py:321`: flip Hosokawa `fac_culture_1` -> `fac_culture_7`; insert K8/K9 after L323.
- `module_scripts.py:7638`: insert K8/K9 `initialize_faction_troop_types` branches before `(try_end),`.
- `module_constants.py` (L1537–1568): all range constants stay unchanged.

## 4. Appendix Notes
- **K2 `vaegir_*` troops**: keep IDs in place; edit display name/gear/text only (respecting D3).
- **"288 items"**: `len(incoming_items)` in `incoming_items.py` = 288.
- **"91 items"**: `incoming/item_categories.md` heuristic sum (armor 10 + helmets 7 + boots 3 + blades 54 + polearms 17).
