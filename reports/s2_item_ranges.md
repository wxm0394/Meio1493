# S2 物品范围常量分析与注入影响报告 (s2_item_ranges)

## 1. `module_constants.py` 中所有物品范围常量全景

在战团及底座 Dickplomacy Reloaded 体系中，与物品相关的区间常量定义如下：

| 常量名称 | 起始界限 | 结束界限 | 用途与作用域 |
|---|---|---|---|
| **全量物品区间** | `all_items_begin = 0` | `all_items_end = "itm_items_end"` | 外交自动售卖 (`script_dplmc_auto_sell`)、战役物品巡检 |
| **贸易商品区间** | `trade_goods_begin = "itm_spice"` | `trade_goods_end = "itm_siege_supply"` | 城镇特产生产、商队贸易进销存、价格变动 |
| **食物补给区间** | `food_begin = "itm_smoked_fish"` | `food_end = "itm_siege_supply"` | 部队士气消耗、城镇围城粮草储备 |
| **可读书籍区间** | `readable_books_begin = "itm_book_tactics"` | `readable_books_end = reference_books_begin` | 扎营阅读领悟属性与技能点 |
| **参考书籍区间** | `reference_books_begin = "itm_book_wound_treatment_reference"` | `reference_books_end = trade_goods_begin` | 放在背包提供队伍技能加成 |
| **战马坐骑区间** | `horses_begin = "itm_sumpter_horse"` | `horses_end = "itm_arrows"` | 坐骑与马商刷新 |
| **近战武器区间** | `weapons_begin = "itm_wooden_stick"` | `weapons_end = "itm_wooden_shield"` | 原生竞技场/AI初始给装条件判断 |
| **远程武器区间** | `ranged_weapons_begin = "itm_darts"` | `ranged_weapons_end = "itm_torch"` | 远程弹药与投掷武器判断 |
| **防具装备区间** | `armors_begin = "itm_leather_gloves"` | `armors_end = "itm_wooden_stick"` | 原生防具判定 |
| **盾牌防具区间** | `shields_begin = "itm_wooden_shield"` | `shields_end = ranged_weapons_begin` | 盾牌判定 |

---

## 2. 追加新物品对区间常量的影响深度评估

### 2.1 贸易商品、食物、书籍、战马区间：【绝对零影响】
- **评估结论**：以上 4 类区间均为写死在物品表前半段（索引约 20 至 400 之间）的闭合区间（closed intervals）。
- **理由**：新物品以独立文件追加在表尾，完全位于这些闭合区间之外，既不会改变它们的前后相对顺序，也不会撑大其跨度，因此贸易、商队进销存、食物消耗系统 100% 不受影响。

### 2.2 近战/远程武器与防具区间 (`weapons_*` / `armors_*`)：【无影响】
- **评估结论**：原生代码仅在个别早期 Native 逻辑中使用了 `is_between` 判断。现代战团武器商与防具商的商品刷新机制是通过引擎底层操作 `(troop_add_merchandise_with_faction, ":merchant", ":faction", itp_type_body_armor, 10)` 实现的，其核心依据是物品的类型标志 (`itp_type_*`) 以及商品流通标志 (`itp_merchandise`)。
- **措施**：新物品全部配置 `itp_merchandise` 及正确的 `itp_type_*`，商店即可按类型天然刷新。

### 2.3 全局结束标记 `all_items_end`：【核心关注点与安全设计】
- **技术要点**：
  - `all_items_end` 绑定了标识符 `"itm_items_end"`。
  - 在 `module_scripts.py` 中有 10 余处逻辑使用 `(try_for_range, ":cur_item", all_items_begin, all_items_end)` 循环遍历全量物品（如 Diplomacy 的自动变卖战利品）。
  - 若将新物品直接 `items.extend(...)` 追加在 `"items_end"` 之后，会导致 `itm_items_end` 的数值小于新物品 ID，从而使自动售卖等循环无法触达新物品。
- **规避与规范方案**：
  - 在 `module_items.py` 中，将新物品列表 `onr_items` 注入在哨兵项 `"items_end"` 的**前一位**（或将 `"items_end"` 保持在最末尾）。
  - 这样既保证了新物品 ID 均位于 `all_items_begin` 与 `all_items_end` 之间，又保证了所有核心机制循环的完备覆盖。

---

## 3. 最终结论
追加新物品在末尾（保持 `items_end` 为哨兵终点）不会破坏任何现有玩法逻辑和范围常量，满足推进条件。
