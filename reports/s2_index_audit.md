# Hardcoded Numeric Item Index & Range Audit (`s2_index_audit`)

> **Goal**: Verify no `module_*.py`, `presentations`, or `scripts` hardcode numeric item indices (`875`, `953`, `1007`, etc.), TPE ranges, or loot pools that could break after inserting 78 new items.

## 1. Numeric Scan (`874, 875, 952, 953, 1006, 1007, 1008`)
- Zero hardcoded numeric item indices exist anywhere in the codebase.
- Every match in `c3_presentations.py` (line 1813: UI X-coordinate `875`), `ID_scripts.py`, `ID_scene_props.py`, and `ID_troops.py` is unrelated to item IDs.
- Only `ID_items.py` line 1008 (`itm_items_end = 1007`) reflects the expected shift of the sentinel terminator.

## 2. Item Loops & TPE
- Pure-numeric `try_for_range` loops over items: **0**.
- All item loops use symbolic bounds `all_items_begin` (`0`) to `all_items_end` (`"itm_items_end"`).
- `tournament_items.py` uses `list_find_first_match_i(orig_items, "items_end")` and injects 54 TPE items dynamically before `items_end`.

## 3. Shop Refresh & Random Loot
- Shop refresh (`module_scripts.py:1480`) iterates `all_items_begin..all_items_end` using `itp_type_*`, `itp_merchandise`, and faction lists—automatically picking up all 78 new items.
- All 29 `store_random_in_range` calls use symbolic item IDs inside `0..874`, unaffected by items appended at `875..952`.

## 4. Conclusion
**Zero overflow/offset risk** across the entire codebase.
