# S5 骨架调查 Part 1：新增 K8/K9 必须新增或修改的条目位置

**分支**: nine-skeleton
**日期**: 2026-10-11
**性质**: 只读调查，未修改任何文件
**ID 映射依据**: `docs/id_mapping.md`（K1六角/K2赤松/K3畠山尾州家/K4朝仓/K5大内/K6山名/K7细川·幕府/K8畠山总州家/K9尼子；culture_N 与 kingdom_N 同序）

---

## 1. Faction 定义

**文件**: `module_factions.py`

| 条目 | 行号 | 说明 |
|------|------|------|
| `kingdom_1`~`kingdom_6` | 45–50 | 六角/足利/畠山/朝仓/大内/山名（注意：当前 K2=足利幕府、K3=畠山氏，与 id_mapping 的 K2=赤松/K3=畠山尾州家不一致，B 阶段需改名） |
| `kingdom_7` | 58 | 细川氏（在注释掉的 rebels 55–56 行之后） |
| `kingdoms_end` | 60 | 结束标记 |
| **K8/K9 插入点** | 58 行之后、60 行之前 | 必须在 `kingdoms_end` 之前，因为 `npc_kingdoms_end = kingdoms_end` |

**注意**: `default_kingdom_relations`（第 20 行）及 outlaws/dark_knights/deserters 等 faction 的关系列表（24、31、65、70–72 行）中硬编码了 `kingdom_1`~`kingdom_6`，K7 之后的新势力不在这些列表中（K7 亦无）。B 阶段如需外交关系，需评估是否追加。

---

## 2. Culture 定义

**文件**: `module_factions.py`

| 条目 | 行号 | 说明 |
|------|------|------|
| `culture_1`~`culture_6` | 33–38 | Rokkaku/Ashikaga/Hatakeyama/Asakura/Ouchi/Yamana |
| `player_faction` | 43 | `cultures_end = "fac_player_faction"`（module_constants.py:1538），新 culture 必须在此行之前 |
| **culture_7~9 插入点** | 38 行之后、43 行之前 | 细川当前用 `fac_culture_1`（见第 12 节），B 阶段需新建 `culture_7`（细川）/`culture_8`（总州家）/`culture_9`（尼子） |

**注意**: `culture_2` 显示名为 "Ashikaga"、`culture_3` 为 "Hatakeyama"，与 id_mapping（K2=赤松/K3=尾州家）不一致，B 阶段需同步改名。

---

## 3. 君主（King）

**文件**: `module_troops.py`（红线文件，仅调查）

| 条目 | 行号 | 说明 |
|------|------|------|
| `kingdom_1_lord` | 1110 | Rokkaku Takayori，fac_kingdom_1 |
| `kingdom_2_lord` | 1111 | Ashikaga Yoshiki，fac_kingdom_2 |
| `kingdom_3_lord` | 1112–1113 | Hatakeyama Hisanobu（跨 2 行） |
| `kingdom_4_lord` | 1115 | Asakura Sadakage |
| `kingdom_5_lord` | 1116 | Ouchi Masahiro |
| `kingdom_6_lord` | 1117 | Yamana Masatoyo |
| `kingdom_7_lord` | 1118 | Hosokawa Masamoto，fac_kingdom_7（唯一日式装备的君主） |
| `knight_1_1`（lords 起点） | 1129 | 君主区结束标记 |
| **K8/K9 君主插入点** | 1118 行之后、1129 行之前 | `kings_begin="trp_kingdom_1_lord"` → `kings_end=lords_begin`（module_constants.py:1561–1562），必须保持连续 |

**范围常量**: `kings_begin = "trp_kingdom_1_lord"`（1561），`kings_end = lords_begin`（1562）。新增君主自动纳入，无需改常量。

---

## 4. 僭称者（Pretender）

**文件**: `module_troops.py`（红线文件，仅调查）

| 条目 | 行号 | 说明 |
|------|------|------|
| `kingdom_1_pretender` | 1414 | Rokkaku Jiro（女性） |
| `kingdom_2_pretender` | 1417 | Ashikaga Yoshizumi |
| `kingdom_3_pretender` | 1422 | Hatakeyama Motonaga |
| `kingdom_4_pretender` | 1427 | Shiba Yoshihiro |
| `kingdom_5_pretender` | 1432 | Ouchi Shigehiro |
| `kingdom_6_pretender` | 1435 | Yamana Toshitoyo（女性） |
| `kingdom_7_pretender` | — | **不存在**（K7 无僭称者） |
| `knight_1_1_wife`（ladies 起点） | 1489 | 僭称者区结束标记 |
| **K7/K8/K9 僭称者插入点** | 1435 行之后、1489 行之前 | `pretenders_begin="trp_kingdom_1_pretender"` → `pretenders_end=kingdom_ladies_begin`（1554–1556），必须保持连续 |

**性别标志**: 僭称者用 `tf_hero|tf_unmoveable_in_party_window`，女性加 `tf_female`（1414、1435 行示例）。B 阶段新增时只用 `tf_male`/`tf_female`（红线要求）。

---

## 5. 领主（knight_* 系列）

**文件**: `module_troops.py`（红线文件，仅调查）

| 势力 | ID 前缀 | 数量 | 备注 |
|------|----------|------|------|
| K1 六角 | `knight_1_*` | 25 | 含 K7 的 7 个领主（`knight_1_8`~`knight_1_14` 实为 fac_kingdom_7，ID 命名残留） |
| K2 | `knight_2_*` | 20 | fac_kingdom_2 |
| K3 | `knight_3_*` | 20 | fac_kingdom_3 |
| K4 朝仓 | `knight_4_*` | 28 | fac_kingdom_4（含 d2026 equipment override 目标） |
| K5 大内 | `knight_5_*` | 20 | fac_kingdom_5 |
| K6 山名 | `knight_6_*` | 20 | fac_kingdom_6 |
| K7 细川 | （无独立前缀） | 7 | 挂在 `knight_1_8`~`knight_1_14` 下，fac_kingdom_7（1142–1151 行） |

**范围常量**: `lords_begin = "trp_knight_1_1"`（1558），`lords_end = pretenders_begin`（1559）。K8/K9 领主 ID 建议用 `knight_8_*` / `knight_9_*`，插在现有 knight 区末尾（僭称者区之前），保持 `lords_begin`→`lords_end` 连续。

**d2026 覆盖**: `d2026_troops.py` 的 `troop_equipment_overrides`（modmerger 改 index 7）已用于 67 领主换装，K8/K9 领主装备可沿用此机制。

---

## 6. 贵妇（Lady 系列）

**文件**: `module_troops.py`（红线文件，仅调查）

| 势力 | ID 模式 | 数量 | 起始行 |
|------|----------|------|--------|
| K1 | `kingdom_1_lady_*` | 18 | 1493 |
| K2 | `kingdom_2_lady_*` | 22 | （1493 之后） |
| K3 | `kingdom_3_lady_*` | 22 | — |
| K4 | `kingdom_4_lady_*` | 14 | — |
| K5 | `kingdom_5_lady_*` | 6 | — |
| K6 | `kingdom_6_lady_*` | 20 | — |
| K7 | — | 0 | 无 |
| K8/K9 | — | 0 | 待新增 |

**范围常量**: `kingdom_ladies_begin = "trp_knight_1_1_wife"`（1550），`kingdom_ladies_end = "trp_heroes_end"`（1551）。K8/K9 贵妇插在现有 ladies 区末尾（`heroes_end` 1748 行之前）。

**注意**: K1 的 lady 命名混杂 `kingdom_1_lady_*` 与 `knight_1_lady_*`（1497、1499 行），B 阶段新建时统一用 `kingdom_8_lady_*` / `kingdom_9_lady_*`。

---

## 7. 称号字符串

**文件**: `module_strings.py`

| 条目 | 行号 | 说明 |
|------|------|------|
| `faction_title_male_player` | 3939 | 偏移基准（`kingdom_titles_male_begin`，module_constants.py:1533） |
| `faction_title_male_1`~`_7` | 3940–3946 | 按 `title_index = faction_no - kingdoms_begin` 偏移取值（module_scripts.py:23518） |
| `faction_title_female_player` | 3948 | 偏移基准（`kingdom_titles_female_begin`，1534） |
| `faction_title_female_1`~`_7` | 3949–3955 | 同上 |
| `faction_leader_title_male_player` | 3957 | 君主称号基准 |
| `faction_leader_title_male_1`~`_7` | 3958–3964 | Daimyo/Shogun/Daimyo…/Kanrei（K7=Kanrei） |
| `faction_leader_title_female_1`~`_7` | 3967–3973 | |
| **K8/K9 需新增** | 3946/3955/3964/3973 行之后 | `faction_title_male_8/9`、`faction_title_female_8/9`、`faction_leader_title_male_8/9`、female_8/9，必须紧接 _7 之后（偏移取值要求连续） |

**CSV**: 本仓库无 csv（`ls *.csv` 为空），中文显示由 `spaced()` 生成器处理（D16），B 阶段沿用。

---

## 8. 形容词

**文件**: `module_strings.py` 2258–2264 行

```
("kingdom_1_adjective", "Rokkaku"),
("kingdom_2_adjective", "Ashikaga"),   ← 与 id_mapping K2=赤松不一致，B 阶段改
("kingdom_3_adjective", "Hatakeyama"), ← 与 id_mapping K3=尾州家不一致，B 阶段改
("kingdom_4_adjective", "Asakura"),
("kingdom_5_adjective", "Ouchi"),
("kingdom_6_adjective", "Yamana"),
("kingdom_7_adjective", "Hosokawa"),
```

**装配点**: `module_scripts.py` 1225–1230 行（game_start）：
```
(faction_set_slot, "fac_kingdom_1", slot_faction_adjective, "str_kingdom_1_adjective"),
...
(faction_set_slot, "fac_kingdom_7", slot_faction_adjective, "str_kingdom_7_adjective"),
```
K8/K9 需在 1230 行后追加两行，并新增 `kingdom_8/9_adjective` 字符串。

---

## 9. 旗帜

**定义文件**: `module_scene_props.py` 1263–1268 行
```
("banner_kingdom_a", ...),  # 1263
("banner_kingdom_b", ...),  # 1264
("banner_kingdom_c", ...),  # 1265
("banner_kingdom_d", ...),  # 1266
("banner_kingdom_e", ...),  # 1267
("banner_kingdom_f", ...),  # 1268
```
仅 6 面（a–f），K8/K9 需新增 `banner_kingdom_g`、`banner_kingdom_h`（或复用，B 阶段定）。

**装配点**: `module_scripts.py` 564–570 行（game_start）：
```
(faction_set_slot, "fac_kingdom_1", slot_faction_banner, "mesh_banner_kingdom_f"),
(faction_set_slot, "fac_kingdom_2", slot_faction_banner, "mesh_banner_kingdom_b"),
(faction_set_slot, "fac_kingdom_3", slot_faction_banner, "mesh_banner_kingdom_c"),
(faction_set_slot, "fac_kingdom_4", slot_faction_banner, "mesh_banner_kingdom_a"),
(faction_set_slot, "fac_kingdom_5", slot_faction_banner, "mesh_banner_kingdom_d"),
(faction_set_slot, "fac_kingdom_6", slot_faction_banner, "mesh_banner_kingdom_e"),
(faction_set_slot, "fac_kingdom_7", slot_faction_banner, "mesh_banner_kingdom_f"),
```
K8/K9 在 570 行后追加。另 1501 行有重复的 K7 banner 设置（待 B 阶段确认是否冗余）。

---

## 10. 援军模板 a/b/c

**文件**: `module_party_templates.py`

| 势力 | a 行 | b 行 | c 行 |
|------|------|------|------|
| K1 | 105 | 106 | 107 |
| K2 | （108–110 待确认） | | |
| K7 | 129 | 130 | 131 |
| **K8/K9** | **131 行之后** | | |

K7 示例（129–131）：
```
("kingdom_7_reinforcements_a", ..., [("trp_hosokawa_ashigaru_recruit",5,10),("trp_hosokawa_ashigaru",2,4)]),
("kingdom_7_reinforcements_b", ..., [("trp_hosokawa_yari_ashigaru",3,6),("trp_hosokawa_yumi_ashigaru",2,4)]),
("kingdom_7_reinforcements_c", ..., [("trp_hosokawa_samurai_retainer",2,4),("trp_hosokawa_samurai",1,3)]),
```

**装配点**: `initialize_faction_troop_types`（module_scripts.py:7536 起）按 culture 或 faction 直接设置 `slot_faction_reinforcements_a/b/c`。K7 用独立 `fac_kingdom_7` 分支（7623–7638 行），K8/K9 参照此模式在 7638 行后追加。

**d2026**: `d2026_party_templates.py` 有 `def modmerge`，新增模板可走此文件。

---

## 11. 守卫/传令/逃兵/狱卒兵种

**文件**: `module_troops.py`（红线文件，仅调查）

命名模式 `<culture>_messenger` / `<culture>_deserter` / `<culture>_prison_guard` / `<culture>_castle_guard`：

| 文化 | messenger | deserter | prison_guard | castle_guard | 行号（示例） |
|------|-----------|----------|--------------|--------------|--------------|
| swadian（K1） | 440 | 443 | 446 | 449 | 440–449 |
| vaegir（K2） | — | — | 504 | 507 | 504–507 |
| khergit（K3） | — | — | 546 | 549 | 546–549 |
| nord（K4） | — | — | 600 | — | 600 起 |

**装配点**: `initialize_faction_troop_types` 按 `slot_faction_culture` 分支设置（module_scripts.py:7554–7620）：
```
slot_faction_deserter_troop / slot_faction_guard_troop / slot_faction_messenger_troop /
slot_faction_prison_guard_troop / slot_faction_castle_guard_troop
```
K7 用独立分支（7623–7638 行）直接指定 `trp_hosokawa_*`。K8/K9 参照：新建占位兵种（B 阶段）+ 独立分支。

**注意**: B 阶段"装备留空（D14）"，占位兵种名称用"待实装"。

---

## 12. game_start 与 initialize_faction_troop_types 的 slot 设置

**文件**: `module_scripts.py`（红线文件，仅调查；B 阶段修改需避开红线逻辑——性别判断/成人触发器）

### game_start（约 295–323 行）
```
295: (faction_set_slot, "fac_kingdom_1", slot_faction_culture, "fac_culture_1"),
296: (faction_set_slot, "fac_kingdom_1", slot_faction_leader, "trp_kingdom_1_lord"),
...
321: (faction_set_slot, "fac_kingdom_7", slot_faction_culture, "fac_culture_1"),  ← 当前 culture_1
322: (faction_set_slot, "fac_kingdom_7", slot_faction_leader, "trp_kingdom_7_lord"),
323: (troop_set_slot, "trp_kingdom_7_lord", slot_troop_renown, 1200),
```
**K8/K9 插入点**: 323 行之后。**细川改 culture_7**: 改 321 行 `fac_culture_1` → `fac_culture_7`。

### initialize_faction_troop_types（7536 行起）
- 7540: 按 `slot_faction_culture` 取 culture
- 7554–7620: `fac_culture_1`~`fac_culture_6` 分支（deserter/guard/messenger/prison_guard/castle_guard + reinforcements_a/b/c）
- 7623–7638: `# S4: Hosokawa Clan` 独立分支（`eq :faction_no fac_kingdom_7`），直接指定 tier_1~5 + 各守卫 + reinforcements
- **K8/K9 插入点**: 7638 行之后（`(try_end),` 之前），参照 Hosokawa 模式写独立分支

### 其他 slot 装配点（game_start 内）
| slot | 行号 | K8/K9 动作 |
|------|------|------------|
| `slot_faction_adjective` | 1225–1230 | 1230 行后追加 2 行 |
| `slot_faction_banner` | 564–570（及 1501） | 570 行后追加 2 行 |
| quick battle troops | 1446–1451（K7） | 按需追加（本轮可跳过，不在 B 范围） |
| 据点分配 `script_give_center_to_faction_aux` | 665–724 | **D17：本轮不新增据点**，仅临时分配脚本（单独提交） |

---

## 13. 范围常量与偏移取值位置

**文件**: `module_constants.py` 1537–1568 行

```
1537: cultures_begin = "fac_culture_1"
1538: cultures_end   = "fac_player_faction"
1541: kingdoms_begin = "fac_player_supporters_faction"
1542: kingdoms_end = "fac_kingdoms_end"
1544: npc_kingdoms_begin = "fac_kingdom_1"
1545: npc_kingdoms_end = kingdoms_end
1550: kingdom_ladies_begin = "trp_knight_1_1_wife"
1551: kingdom_ladies_end = "trp_heroes_end"
1554: pretenders_begin = "trp_kingdom_1_pretender"
1556: pretenders_end = kingdom_ladies_begin
1558: lords_begin = "trp_knight_1_1"
1559: lords_end = pretenders_begin
1561: kings_begin = "trp_kingdom_1_lord"
1562: kings_end = lords_begin
1565: companions_end = kings_begin
1568: active_npcs_end = kingdom_ladies_begin
1533: kingdom_titles_male_begin = "str_faction_title_male_player"
1534: kingdom_titles_female_begin = "str_faction_title_female_player"
```

**常量本身无需修改**（均为起止标记，新条目插在范围内即自动纳入）。

**按偏移取值的位置**（`module_scripts.py`）：

| 行号 | 代码 | 说明 |
|------|------|------|
| 1508 | `(store_sub, ":faction_index", ":cur_faction", npc_kingdoms_begin)` | faction 序号 = ID - npc_kingdoms_begin；K8/K9 自动得 index 7/8 |
| 1513–1523 | swadian/vaegir/…_price_slot | 物价槽按 kingdom_1~6 硬编码（legacy 命名），K7/K8/K9 无，需评估是否追加 |
| 13243 | `(store_sub, ":faction_slot", ":faction_no", npc_kingdoms_begin)` | 同上 |
| 23518 | `(store_sub, ":title_index", ":faction_no", kingdoms_begin)` | 称号偏移；**要求** `faction_title_*_8/9` 紧接 `_7`（见第 7 节） |

**culture 偏移数组**: 未发现按文化序号做偏移的数组（culture 相关均走 `slot_faction_culture` 显式分支或直接指定）。`initialize_faction_troop_types` 的 culture_1~6 分支是 `try_begin` 链，非数组偏移。

---

## 附：K2 vaegir_* 兵种真实条数（A.4 命令输出）

```
$ grep -c '^\s*\["vaegir_' module_troops.py
21
```
21 条含 multiplayer（`vaegir_archer_multiplayer_ai` 等 6 条）与 `vaegir_merchant`。其中 `fac_kingdom_2` 的为 19 条（不含 merchant 等）。

**"原地改写，不删除"最小方案**: K2 置换为赤松时，19 条 vaegir_* 战斗兵种保留 ID 位置，仅改显示名/装备/文本（D3: id 不改名——但此处 id 含 vaegir 文化前缀，与"零卡拉迪亚"D11 冲突，需用户定夺是否破例改 ID；最小方案是改名+换装，ID 保留）。

---

## 附："288 件"/"91 件"出处（A.6）

```
$ python3 -c "import ast; ... len(node.value.elts)"
incoming_items 条数: 288
```
- **"288 件"**: `incoming_items.py` 的 `incoming_items` 列表实测 288 条（命令输出如上）。出处：`incoming/CHANGELOG_20261011_test_import.md` 第 28 行"288 个物品定义，覆盖 278 个唯一 mesh"。
- **"91 件"**: `incoming/item_categories.md` 总览表"日式"列合计 91（盔甲10+头盔7+靴3+刀剑54+长杆17）。该分类为子代理启发式（拼音关键词）统计，**非代码常量**，文档已标注"分配前请实机核对"。
