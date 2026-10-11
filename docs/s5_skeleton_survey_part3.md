# S5 骨架调查 · Part 3：K2 兵种现状与 d2026/modmerger 机制

> 分支：nine-skeleton ｜ 日期：2026-10-11 ｜ 只读调查，未修改任何文件
> 本文件回答母任务 A.4、A.5、A.6

---

## A.4 K2 原兵种 vaegir_* 真实条数

### 命令输出（原样）

```
$ grep -c '"vaegir_' module_troops.py
31
```

```
$ grep -c '^\s*\["vaegir_' module_troops.py
21
```

```
$ grep -c 'vaegir_' module_troops.py
118
```

### 解读

| 口径 | 条数 | 说明 |
|------|------|------|
| 含 `"vaegir_` 的行数 | 31 | 含定义行 + 同文件内引用行（如 upgrade 链） |
| 以 `["vaegir_` 开头的**定义行** | **21** | **真实兵种定义条数** |
| 含 `vaegir_` 子串的总行数 | 118 | 含注释、他处引用 |

21 个定义的 ID 清单（`grep -o '"vaegir_[a-z_0-9]*"' module_troops.py | sort -u`，23 个唯一引用中 2 个无定义）：

```
vaegir_archer, vaegir_archer_multiplayer, vaegir_archer_multiplayer_ai,
vaegir_castle_guard, vaegir_deserter, vaegir_footman, vaegir_guard,
vaegir_horseman, vaegir_horseman_multiplayer, vaegir_horseman_multiplayer_ai,
vaegir_infantry, vaegir_knight, vaegir_marksman, vaegir_merchant,
vaegir_messenger, vaegir_prison_guard, vaegir_recruit, vaegir_skirmisher,
vaegir_spearman_multiplayer, vaegir_spearman_multiplayer_ai, vaegir_veteran
```

- 只引用、未在 module_troops.py 定义：`vaegir_farmer`、`vaegir_woman`（疑似 Native 残留引用，需核实）
- d2026_troops.py 的 `new_troops` 中有 6 个 `trp_vaegir_*`（archer/horseman/messenger/recruit/skirmisher/veteran），但因 module_troops.py 已定义同 ID，modmerge 逻辑会跳过插入（见 A.5），实际未生效

### K2（fac_kingdom_2）80 条的构成

`grep -o 'fac_kingdom_2' module_troops.py | wc -l` → 80。其中 ID 前缀分布（定义行内 faction 与 ID 同行，71 条可解析）：

- vaegir_*：19（战斗兵种主体）
- knight_2_*：20（领主）
- kingdom_2_*：22（君主/僭称者/贵妇：kingdom_2_lord、kingdom_2_pretender、kingdom_2_lady_1~20）
- tutorial_*：8（教程兵种，fac 挂 K2）
- nord_merchant、relative_of_merchant：各 1（挂 K2 的特殊兵种）

> 结论：K2 置换为赤松时，"vaegir_*" 主体兵种为 **21 个定义**；若只动战斗兵种树，范围是 19 个（含 multiplayer 变体则 21 个）。

### vaegir 升级链（module_troops.py:2774-2780，原样）

```
upgrade2(troops,"vaegir_recruit","vaegir_footman","vaegir_skirmisher")
upgrade2(troops,"vaegir_footman","vaegir_veteran","vaegir_infantry")
upgrade(troops,"vaegir_skirmisher","vaegir_archer")
upgrade(troops,"vaegir_veteran","vaegir_horseman")
upgrade(troops,"vaegir_infantry","vaegir_guard")
upgrade(troops,"vaegir_archer","vaegir_marksman")
upgrade(troops,"vaegir_horseman","vaegir_knight")
```

升级链使用**字符串 ID**（非 trp_ 常量），由 header_troops.py:261 的 `upgrade()` 解析。

---

## "原地改写，不删除"最小方案

目标：保留全部 `trp_vaegir_*` ID，只改显示名与装备（K2 套皮赤松）。

### 兵种定义字段位置（module_troops.py:458-459，vaegir_recruit 原样）

```python
["vaegir_recruit", "Jinbo Ashigaru Recruit", "Jinbo Ashigaru Recruits",tf_guarantee_armor,0,0,fac_kingdom_2,
 [itm_gk_yari_bamboo_1,itm_hatchet,itm_onr_coarse_kosode_b,itm_onr_coarse_kosode_c,itm_gk_sugegasa_1,itm_onr_waraji_a],
 def_attrib|level(4),wp(40),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
```

| index | 字段 | 是否需改 |
|-------|------|----------|
| 0 | id（"vaegir_recruit"） | ❌ 保留 |
| 1 | 单数显示名 | ✅ 改（如 "Akamatsu Ashigaru Recruit"） |
| 2 | 复数显示名 | ✅ 改 |
| 3-6 | flags/杂项/faction | ❌ 保留（fac_kingdom_2 不变，红线 tf 标志不动） |
| 7 | 装备列表 | ✅ 改 |
| 8-12 | 属性/熟练/脸 | ❌ 保留 |

### 需改动的位置清单（最小）

1. **兵种定义本身**：21 个 `["vaegir_*", ...]` 定义的 index 1、2、7。
   - 合规做法：走 d2026_troops.py modmerger（见下），**不碰红线 module_troops.py**。
   - 装备已有现成机制：`troop_equipment_overrides`（改 index 7）。
   - 显示名需新增同类机制（如 `troop_name_overrides` 改 index 1/2）——d2026_troops.py 目前没有，需新增。
2. **升级链**（module_troops.py:2774-2780）：❌ 不用改——用字符串 ID，ID 不变则链不断。
3. **跨文件引用**：❌ 不用改——已验证全部走 `trp_vaegir_*` 常量：
   - module_scripts.py：143 行引用，全为 `trp_vaegir_*` 形式，无裸字符串（`grep '"vaegir_' module_scripts.py | grep -v 'trp_vaegir_'` 输出为空）
   - module_game_menus.py：53 行；module_party_templates.py：11 行；module_dialogs.py：1 行；module_mission_templates.py：5 行——均为 `trp_` 前缀引用
4. **显示名硬编码**：❌ 无——`grep -rn "Jinbo Ashigaru\|Hojozu Retainer" --include='module_*.py'` 在 module_troops.py 之外输出为空。

### ⚠️ 范围外风险（提醒母任务）

- module_scripts.py:69671 `(is_between, ":troop_no", "trp_vaegir_recruit", "trp_khergit_tribesman")` —— 按 ID **连续区间**判断 vaegir 兵种。若将来 K2 兵种 ID 改名或区间被新兵种打断，此逻辑失效。**原地改写（ID 不变）则无影响**。
- module_scripts.py:216 `(faction_set_slot, "fac_culture_2", slot_faction_tier_1_troop, "trp_vaegir_recruit")` —— 文化-兵种槽位绑定，ID 不变则无影响。

---

## A.5 d2026_*.py 与 modmerger

### 文件清单

```
d2026_dialogs.py  d2026_game_menus.py  d2026_items.py      d2026_parties.py
d2026_party_templates.py  d2026_presentations.py  d2026_scenes.py  d2026_scripts.py
d2026_simple_triggers.py  d2026_strings.py  d2026_triggers.py  d2026_troops.py
```

全部 12 个文件均含 `def modmerge`。**没有 d2026_factions.py**（faction/culture 新增无现成 modmerger 载体）。

### 新增条目应放哪个文件

| 新增内容 | 目标文件 | 说明 |
|----------|----------|------|
| 新兵种（含领主） | `d2026_troops.py` | `new_troops` dict + `target_troop_ids` 排序 |
| 新 party 模板（援军 a/b/c） | `d2026_party_templates.py` | 有 modmerge |
| 新字符串（称号/形容词） | `d2026_strings.py` | 有 modmerge |
| 新 faction（kingdom_8/9） | ⚠️ 需新建 `d2026_factions.py` | module_factions.py 尾部有 modmerger（component `"factions"`，var_set 含 `factions` + `default_kingdom_relations`），但无对应 d2026 文件 |
| 新 culture（culture_7~9） | 同上（culture 定义在 module_factions.py:33-38 的 factions 列表内） | culture 与 faction 同文件，`("culture_7", ...)` 直接追加到 factions 列表 |
| 守卫/传令/逃兵/狱卒兵种 | `d2026_troops.py` | 同新兵种 |

> 注意：module_factions.py **不在红线清单**（红线：header_troops/module_skins/module_mission_templates/module_scripts/module_troops/animations 503~514），直接编辑 module_factions.py 亦合规；但按项目惯例（d2026_* 定制层），新建 d2026_factions.py 更一致。

### 兵种/领主 ID 顺序约束（d2026_troops.py:681 modmerge，原样）

```python
def modmerge(var_set):
    orig_troops = var_set["troops"]
    curr_id_map = {("trp_" + t[0]): idx for idx, t in enumerate(orig_troops)}

    # === MEIO1493: 装备覆盖（不碰红线 module_troops.py，用 modmerger 修改）===
    # troop 定义 index 7 是装备列表
    for troop_id, new_equipment in troop_equipment_overrides.items():
        if troop_id in curr_id_map:
            idx = curr_id_map[troop_id]
            orig_troops[idx][7] = new_equipment
    # === END 装备覆盖 ===

    curr_idx = -1
    for full_tid in target_troop_ids:
        if full_tid in curr_id_map:
            curr_idx = curr_id_map[full_tid]
        elif full_tid in new_troops:
            troop_obj = new_troops[full_tid]
            curr_idx += 1
            orig_troops.insert(curr_idx, troop_obj)
            for k, v in curr_id_map.items():
                if v >= curr_idx:
                    curr_id_map[k] = v + 1
            curr_id_map[full_tid] = curr_idx
```

机制要点：

1. **`target_troop_ids`（共 1712 个）定义最终顺序**。遍历该表：
   - ID 已存在于 module_troops.py → 仅作为位置锚点（更新 curr_idx），不插入；
   - ID 不存在但在 `new_troops` dict 中 → 插入到 `curr_idx + 1`（即上一个已匹配锚点的后面），后续 ID 的 index 全部 +1。
2. **新兵种 ID 必须同时出现在两处**：`new_troops`（定义）+ `target_troop_ids`（期望位置）。只在 `new_troops` 中但不在 `target_troop_ids` → 永远不会被插入（如当前 6 个 `trp_vaegir_*` 条目，实际被跳过）。
3. **`trp_` 常量按最终列表位置分配**：编译器按 `troops` 列表顺序生成 `trp_xxx` 编号。因此**新兵种插入会将其后所有兵种的 trp_ 编号后移**——存档不兼容（D10 已接受老存档不兼容）。
4. **已有"原地改写"先例**：`troop_equipment_overrides` dict（d2026_troops.py）在 modmerge 开头按 ID 查表，直接改写 `orig_troops[idx][7]`（装备列表），不改变顺序、不碰 module_troops.py。显示名改写可仿此模式（index 1/2），目前尚未实现。

---

## A.6 "288件" / "91件" 出处

### "288件" —— 有出处

```
$ python3 -c "from incoming_items import incoming_items; print('len(incoming_items) =', len(incoming_items))"
len(incoming_items) = 288
```

- 文件：`incoming_items.py`（源码根目录），`incoming_items` 列表共 288 个物品定义。
- 生成方式：2026-10-11 由子代理从 22 个装备类 BRF 批量提取 mesh 名后生成（见 `incoming/CHANGELOG_20261011_test_import.md`）。

### "91件" —— 有出处

`incoming/item_categories.md` 合计行（原样）：

```
| **合计** | 91 | 174 | 0 | 10 | 13 | **288** |
```

列为 类型 | 日式 | 中式 | 朝鲜 | 火器 | 通用 | 小计。日式 91 = 盔甲 10 + 头盔 7 + 靴 3 + 刀剑 54 + 长杆 17（10+7+3+54+17=91 ✓）。

- 分类方法（item_categories.md:4 原样）："按 `itp_` 标志判类型；按 ID/显示名关键词判风格（拼音 `kui=盔/jia=甲/qiang=枪/dao=刀` 归中式；`samurai/yari/nodachi/ronin/日本` 归日式）"
- ⚠️ 该文件自述"风格为启发式判断，个别可能误判，分配前请实机核对"。
