# 全库硬编码数字下标与物品范围审计报告 (s2_index_audit)

> **审计目的**：排查全工程所有 `module_*.py`、`presentations`、`scripts` 中是否存在非 `itm_` 符号的硬编码数字物品下标、range 常量（875、953、1007 等）、TPE 相关范围及商品池/战利品随机选取逻辑，评估 78 件新资产插入是否引发偏移或越界风险。

---

## 1. 关键数字下标全库检索 (874, 875, 952, 953, 1006, 1007, 1008)

对全工程所有 `.py` 文件进行单词边界（`\b`）精确扫描，结果如下：

| 文件 | 行号 | 匹配数值 | 所在代码片段 | 属性与受影响判定 |
|---|---|---|---|---|
| `c3_presentations.py` | 1813 | `875` | `(position_set_x, pos1, 875),` | **不受影响**（UI 绝对像素坐标） |
| `ID_scripts.py` | 875 | `874` | `script_wse_multiplayer_message_received = 874` | **不受影响**（编译生成的脚本 ID） |
| `ID_scripts.py` | 876 | `875` | `script_wse_window_opened = 875` | **不受影响**（编译生成的脚本 ID） |
| `ID_scripts.py` | 953 | `952` | `script_cstm_center_set_culture = 952` | **不受影响**（编译生成的脚本 ID） |
| `ID_scripts.py` | 954 | `953` | `script_cstm_get_items_array = 953` | **不受影响**（编译生成的脚本 ID） |
| `ID_scripts.py` | 1007 | `1006` | `script_kct_cf_troop_has_bow_or_crossbow = 1006` | **不受影响**（编译生成的脚本 ID） |
| `ID_scripts.py` | 1008 | `1007` | `script_kct_cf_troop_has_pistol_or_musket = 1007` | **不受影响**（编译生成的脚本 ID） |
| `ID_scripts.py` | 1009 | `1008` | `script_kct_apply_troop_class = 1008` | **不受影响**（编译生成的脚本 ID） |
| `ID_scene_props.py` | 875 | `874` | `spr_arabian_stable = 874` | **不受影响**（场景物体 ID） |
| `ID_scene_props.py` | 876 | `875` | `spr_arabian_tent = 875` | **不受影响**（场景物体 ID） |
| `ID_scene_props.py` | 953 | `952` | `spr_viking_keep_destroy_sally_door_right = 952` | **不受影响**（场景物体 ID） |
| `ID_scene_props.py` | 954 | `953` | `spr_viking_keep_destroy_sally_door_left = 953` | **不受影响**（场景物体 ID） |
| `ID_scene_props.py` | 1007 | `1006` | `spr_weavery_dye_pool_y = 1006` | **不受影响**（场景物体 ID） |
| `ID_scene_props.py` | 1008 | `1007` | `spr_weavery_dye_pool_b = 1007` | **不受影响**（场景物体 ID） |
| `ID_scene_props.py` | 1009 | `1008` | `spr_weavery_dye_pool_p = 1008` | **不受影响**（场景物体 ID） |
| `ID_troops.py` | 875 | `874` | `trp_village_95_elder = 874` | **不受影响**（兵种 ID） |
| `ID_troops.py` | 876 | `875` | `trp_village_96_elder = 875` | **不受影响**（兵种 ID） |
| `ID_troops.py` | 953 | `952` | `trp_swadian_crossbowman_multiplayer_ai = 952` | **不受影响**（兵种 ID） |
| `ID_troops.py` | 954 | `953` | `trp_swadian_infantry_multiplayer_ai = 953` | **不受影响**（兵种 ID） |
| `ID_troops.py` | 1007 | `1006` | `trp_quick_battle_troop_9 = 1006` | **不受影响**（兵种 ID） |
| `ID_troops.py` | 1008 | `1007` | `trp_quick_battle_troop_10 = 1007` | **不受影响**（兵种 ID） |
| `ID_troops.py` | 1009 | `1008` | `trp_quick_battle_troop_11 = 1008` | **不受影响**（兵种 ID） |
| `ID_items.py` | 1008 | `1007` | `itm_items_end = 1007` | **预期表现**（哨兵终点下标动态后移至 1007） |

> **排查结论 1**：全工程**不存在任何硬编码数字物品下标**。所有出现的 874~1008 均为 WRECK 自动生成的其他对象 ID 或 UI 像素位置。

---

## 2. 物品遍历循环与硬编码数字循环排查

对所有 `try_for_range` 语句进行正则检索（`try_for_range, :var, <int>, <int>`）：
- **全工程纯数字 `try_for_range` 数量**：0 个。
- **所有物品相关循环**：
  1. `(try_for_range, ":cur_item", all_items_begin, all_items_end)`（`module_scripts.py:1480` 等 9 处）
  2. `(try_for_range, ":horse", all_items_begin, all_items_end)`（`module_mission_templates.py:4558`）
  3. `(try_for_range, ":item_no", all_items_begin, all_items_end)`（`module_scripts.py:13485`, `56218`, `56243`）
- **常量定义**：
  - `module_constants.py:1688`：`all_items_end = "itm_items_end"`
  - `header_common.py`：`all_items_begin = 0`
- **动态解析机理**：WRECK 编译器在编译期将 `"itm_items_end"` 解析为列表末尾的实际数字（1007）。因此，无论是在前部、中部还是尾部插入装备，所有以 `all_items_begin ~ all_items_end` 驱动的循环**自动动态自适应**，完整覆盖包括 78 件新装备在内的所有物品。

---

## 3. 模组套件 TPE (Tournament Play Enhancements) 范围审计

TPE 在 Modmerger 机制下挂接：
- **定义文件**：`tournament_items.py`
- **注入实现**（第 109~111 行）：
  ```python
  def modmerge_items(orig_items):
      pos = list_find_first_match_i(orig_items, "items_end")
      OpBlockWrapper(orig_items).InsertBefore(pos, tournament_items)
  ```
- **依赖分析**：
  1. TPE **不依赖任何固定下标**，而是动态调用 `list_find_first_match_i(orig_items, "items_end")` 查找终点哨兵。
  2. 在 `module_items.py` 末尾，我们先插入 78 件和风装备至 `items_end` 之前；Modmerger 随后执行，再将 54 件 TPE 装备插入到 `items_end` 之前。
  3. TPE 比赛发装逻辑（`tournament_presentations.py:2802`）：
     `(try_for_range, ":slot_no", tpe_weapons_outfit, tpe_weapons_end_of_normal_items)`
     遍历的是 **装备槽位常量**（Slot ID），而非物品 ID。
- **受影响判定**：**完全不受影响**。

---

## 4. 商品池刷新与战利品随机选取机制审计

### 4.1 商品池刷新 (`script_refresh_center_weapons` / `armories`)
- **源码位置**：`module_scripts.py:1480`
- **机制**：
  ```python
  (try_for_range, ":cur_item", all_items_begin, all_items_end),
      (item_get_type, ":item_type", ":cur_item"),
      # 依据 itp_type_* 判定是否属于该商人
      # 依据 item_get_slot 与 factions 列表判定所属阵营与 abundance
      (troop_add_merchandise_with_faction, ":cur_merchant", ":cur_item", ":faction", 1),
  ```
- **判定**：由于我们在 `onr_items.py` 中为 78 件装备均明确配置了 `all_kingdoms` (`fac_kingdom_1` ~ `fac_kingdom_6`)、`abundance(100)` 与 `itp_merchandise`，商店刷新逻辑原生接纳并自然刷出。**不受任何下标变动影响**。

### 4.2 战利品随机选取 (`store_random_in_range`)
全库所有 29 处关于物品的 `store_random_in_range` 均采用具体的符号名称界定区间：
- `module_dialogs.py:4636`：`"itm_heraldic_mail_with_surcoat" ~ "itm_turret_hat_ruby"`
- `module_dialogs.py:4650`：`"itm_light_lance" ~ "itm_great_lance"`
- `module_dialogs.py:4654`：`"itm_arabian_horse_a" ~ "itm_charger"`
- `module_game_menus.py:1762`：`"itm_norman_shield_1" ~ "itm_tab_shield_round_a"`
- `module_game_menus.py:1764`：`"itm_gambeson" ~ "itm_tribal_warrior_outfit"`
- `module_game_menus.py:1776`：`"itm_dried_meat" ~ "itm_grain"`
这些区间均位于底座原生装备区（0 ~ 874），新装备（875 ~ 952）在其后追加，**绝不侵入或破坏任何战利品随机器的闭合区间**。

---

## 5. 综合审计结论

全工程关于物品的全部数据结构、逻辑流、循环和随机发生器**均 100% 架构在编译期符号解析之上**。
78 件新资产在 875 位的插入以及 TPE 装备的顺延后移，**在全库代码中引发的越界/偏移风险为 0**。
