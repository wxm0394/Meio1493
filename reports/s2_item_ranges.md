# S2 Item Range Constants & Injection Impact (`s2_item_ranges`)

## 1. Item Range Constants (`module_constants.py`)
| Constant | Start | End | Usage |
|---|---|---|---|
| `all_items_*` | `0` | `"itm_items_end"` | Auto-sell, campaign scans |
| `trade_goods_*` | `"itm_spice"` | `"itm_siege_supply"` | Trade goods & caravans |
| `food_*` | `"itm_smoked_fish"` | `"itm_siege_supply"` | Morale food & siege supply |
| `readable_books_*` | `"itm_book_tactics"` | `reference_books_begin` | Camp reading |
| `reference_books_*` | `"itm_book_wound_treatment_reference"` | `trade_goods_begin` | Party skill books |
| `horses_*` | `"itm_sumpter_horse"` | `"itm_arrows"` | Horses |
| `weapons_*` | `"itm_wooden_stick"` | `"itm_wooden_shield"` | Melee check |
| `ranged_weapons_*` | `"itm_darts"` | `"itm_torch"` | Ranged/ammo check |
| `armors_*` | `"itm_leather_gloves"` | `"itm_wooden_stick"` | Armor check |
| `shields_*` | `"itm_wooden_shield"` | `ranged_weapons_begin` | Shield check |

## 2. Impact Assessment
- **Trade goods, food, books, horses**: Zero impact (closed ranges in indices `~20–400`).
- **Weapons/armors**: Zero impact (shops filter by `itp_type_*` and `itp_merchandise`).
- **`all_items_end`**: Injecting new items **before** `"items_end"` keeps them inside `all_items_begin..all_items_end`.

## 3. Conclusion
Safe to proceed with zero breakage to existing item range constants.
