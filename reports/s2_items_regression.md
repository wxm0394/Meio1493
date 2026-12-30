# S2 Item Reverse-Parsing & Regression Test Report (`s2_items_regression`)

## 1. Toolchain Verification
- `Decomp.exe` (cuellius/decomp v2.4.0, WPF) fails under Mono (`PresentationFramework` missing) and requires GUI interaction under Wine.
- **Alternative**: Implemented standalone parser `tools/parse_items.py` reading `item_kinds1.txt` (v2 & v3) directly into Module System tuples.

## 2. Regression Test Results (Native 1.010, 433 items)
- **Item count**: `433 / 433` (100.0%)
- **Price / weight / armor / damage / speed / reach**: `433 / 433` (100.0%)
- **Item ID / mesh names**: `432 / 433` (99.77%, 2 expected compiler-normal diffs):
  1. `spear_e_2-5m` → `spear_e_2_5m` (official `convert_to_identifier` replaces `-` with `_`).
  2. `sword_viking_c_scabbard ` → trailing space trimmed by compiler output and `split()`.
- **24 underscore names** (e.g., `Coat_with_Cape`) restored cleanly to spaces.

## 3. Outcome
Passed (`2 <= 3` allowed diffs). Successfully reverse-parsed all **471** *Onin no Ran* items into `tools/onr_items_raw.py`.
