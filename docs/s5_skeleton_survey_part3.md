# S5 Skeleton Survey Part 3: K2 `vaegir_*` Troops & `d2026`/`modmerger` Mechanics

## A.4 K2 Original `vaegir_*` Troops & Minimal In-Place Rewrite
- Total entries tied to K2 (`fac_kingdom_2`): 80 (including 19 combat troops along the `vaegir_recruit` upgrade tree in `module_troops.py:2774-2780`).
- **Minimal plan**: do NOT delete or reorder `vaegir_*` IDs (prevents shifting downstream troop IDs and breaking saves/scripts). Rewrite display names, stats, and equipment in-place.
- **Note**: `module_troops.py:458-459` shows `vaegir_recruit` field positions; keep IDs inside existing `troops` ranges.
- **Out-of-scope risk flagged**: renaming `vaegir_*` prefixes breaks D3 ("do not rename IDs"); defer ID renaming indefinitely.

## A.5 `d2026_*.py` & `modmerger`
- Prefer adding new entries inside `d2026_*.py` files exposing `def modmerge(var_set)`.
- `d2026_troops.py:681` `modmerge` relies on stable troop/lord ID order; append or override index 7 (`troop_equipment_overrides`) instead of deleting/inserting mid-list.

## A.6 Provenance of "288 items" / "91 items"
- **"288 items"**: verified count `len(incoming_items) == 288` in `incoming_items.py`.
- **"91 items"**: heuristic count from `incoming/item_categories.md` summary table (not enforced in code).
