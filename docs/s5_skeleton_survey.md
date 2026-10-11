# S5 骨架调查报告（docs/s5_skeleton_survey.md）

**分支**: nine-skeleton
**日期**: 2026-10-11
**性质**: 只读调查，未修改任何源码
**ID 映射依据**: `docs/id_mapping.md`
（K1六角/K2赤松/K3畠山尾州家/K4朝仓/K5大内/K6山名/K7细川·幕府/K8畠山总州家/K9尼子；culture_N 与 kingdom_N 同序）

**分报告**: part1（条目位置）/ part2（文化ID影响）/ part3（K2兵种与modmerger）存于同目录。

---

## A.1 新增 K8、K9 必须新增或修改的全部条目

### Faction（`module_factions.py`）
| 条目 | 行号 | 说明 |
|------|------|------|
| `kingdom_7` | 58 | 细川氏 |
| `kingdoms_end` | 60 | 结束标记 |
| **K8/K9 插入点** | 58行之后、60行之前 | 必须在 `kingdoms_end` 之前 |

### Culture（`module_factions.py`）
| 条目 | 行号 | 说明 |
|------|------|------|
| `culture_1`~`culture_6` | 33–38 | 现有6文化 |
| `player_faction` | 43 | `cultures_end` 在此 |
| **culture_7~9 插入点** | 38行之后、43行之前 | culture_7=细川、culture_8=总州家、culture_9=尼子 |

### 君主（`module_troops.py`，红线，仅调查）
| 条目 | 行号 |
|------|------|
| `kingdom_7_lord` | 1118 |
| **K8/K9 插入点** | 1118行之后、1129行（knight_1_1）之前 |

### 僭称者（`module_troops.py`）
| 条目 | 行号 | 说明 |
|------|------|------|
| `kingdom_6_pretender` | 1435 | 最后一个僭称者 |
| **K8/K9 插入点** | 1435行之后、1489行之前 | **注意：K7 僭称者不存在，需补** |

### 领主（`module_troops.py`）
- K1: 25（含 K7 的 knight_1_8~14，1136–1154行）
- K2: 20，K3: 20，K4: 28，K5: 20，K6: 20
- **K8/K9**: 建议 `knight_8_*` / `knight_9_*`，插在 knight 区

### 贵妇（`module_troops.py`）
- 模式：`kingdom_N_lady_*`
- K1:18、K2:22、K3:22、K4:14、K5:6、K6:20、K7:0
- 插入点：`heroes_end`（1748行）之前

### 称号字符串（`module_strings.py`）
- 3946/3955/3964/3973行后追加 `_8`/`_9`（偏移取值要求紧接 `_7`）

### 形容词（`module_strings.py`）
- 2264行后加 `kingdom_8/9_adjective`；装配点 `module_scripts.py` 1230行后

### 旗帜（`module_scene_props.py`）
- 仅6面（a–f，1263–1268行），K8/K9 需新增 g/h；装配点 `module_scripts.py` 570行后

### 援军模板（`module_party_templates.py`）
- 131行后追加；`initialize_faction_troop_types` 中 K7 用独立分支（7623–7638行），K8/K9 参照

### 守卫/传令/逃兵/狱卒
- `<culture>_*` 命名模式；走独立分支 + 占位兵种

### Slot 设置
- `game_start`：295–323行（K7 在 321–323，**当前 culture_1**）
- `initialize_faction_troop_types`：7536行起

### 范围常量（`module_constants.py`）
- 1537–1568行，**本身无需改**（符号引用）
- 偏移取值点：`module_scripts.py:1508`、`13243`、`23518`

---

## A.2 新增 culture_7~9 的 ID 影响

### ID 后移
- 插入3个文化后，ID 13~34 全部 +3（player_faction、kingdom_1~7、kingdoms_end 及之后）
- 代码全用符号名，编译器自动重算；`ID_factions.py` 为自动生成
- **无硬编码数字 ID 风险**

### 按文化序号偏移的数组（1处必须改）
- **`trees_scripts.py:160`**: `(val_mod, ":num", 6)` 会使 culture_7/8/9 与 1/2/3 碰撞（7%6=1）
- **修复**: 改 mod 9，并补 3 个 `pic_arms_*` mesh
- `is_between` 检查均用符号常量，自动扩展，无需改

---

## A.3 细川 culture_1 → culture_7 需改位置（4处）

| # | 文件:行号 | 内容 | 优先级 |
|---|-----------|------|--------|
| 1 | `module_scripts.py:321` | `game_start` 的 `(faction_set_slot, "fac_kingdom_7", slot_faction_culture, "fac_culture_1")` → `"fac_culture_7"` | P0 |
| 2 | `module_scripts.py:7609` 后 | `initialize_faction_troop_types` 加 culture_7/8/9 分支 | P0 |
| 3 | `d2026_scripts.py:~20230` | `kct_restore_native_guards` 加 culture_7/8/9 分支 | P0 |
| 4 | `trees_scripts.py:160` | 同 A.2（mod 6→9） | P1 |

**注**: 兵种定义中无直接文化字段（文化经 faction slot 间接确定），无需逐个改兵种。

---

## A.4 K2 原兵种（vaegir_*）真实条数

### 命令输出
```
$ grep -c '"vaegir_' module_troops.py
31

$ grep -c '^\s*\["vaegir_' module_troops.py
21
```

### 构成
- 以 `["vaegir_` 开头的**真实定义：21 条**
- K2 的 80 个 `fac_kingdom_2` 由：19 vaegir_ 战斗兵种 + 20 knight_2_ 领主 + 22 kingdom_2_（君主/僭称者/贵妇）+ 8 tutorial + 2 杂项构成
- 2 个只引用未定义：`vaegir_farmer`、`vaegir_woman`（疑似 Native 残留）

### "原地改写，不删除"最小方案
保留全部 `trp_vaegir_*` ID，只改：
1. index 1（单数名）：vaegir → akamatsu 主题名
2. index 2（复数名）：同上
3. index 7（装备）：换赤松主题装备

**无需改动**：
- 升级链（module_troops.py:2774-2780）：用字符串 ID，不受影响
- 跨文件引用：全部走 `trp_` 常量（scripts 143行、menus 53行等），无裸字符串
- 显示名：无他处硬编码

**装备改写机制**：已有 `troop_equipment_overrides`（d2026_troops.py）；显示名需仿写 `troop_name_overrides`（目前没有）。

⚠️ **范围外风险**：`module_scripts.py:69671` 用 `is_between trp_vaegir_recruit → trp_khergit_tribesman` 做区间判断，ID 不变则安全。

---

## A.5 d2026_*.py 与 modmerger

### 新增条目位置
| 类型 | 文件 |
|------|------|
| 新兵种 | `d2026_troops.py`（`new_troops` dict + `target_troop_ids` 定序） |
| 新 party 模板 | `d2026_party_templates.py` |
| 新字符串 | `d2026_strings.py` |
| faction/culture | **无 d2026_factions.py**；culture 定义在 `module_factions.py:33-38`；该文件尾部有 modmerger component `"factions"`，且**不在红线内** |

### ID 顺序约束
- `target_troop_ids`（1712项）定义最终顺序
- 新兵种插在锚点之后，`trp_` 编号按位置分配
- 存档不兼容（D10 已接受）
- `new_troops` 有但不在 `target_troop_ids` 的条目会被静默跳过（现有6个 `trp_vaegir_*` 就是实例）

---

## A.6 "288件""91件"出处

### "288件"
```
$ python3 -c "from incoming_items import incoming_items; print(len(incoming_items))"
288
```
**有出处**：`incoming_items.py`，`len(incoming_items)` = 288

### "91件"
`incoming/item_categories.md` 合计行日式列 = 91（10+7+3+54+17）
**有出处**，但该文件自述分类为启发式、个别可能误判，非代码常量。

---

## 待用户确认后实施（B部分）

- [ ] kingdom_8、9 与 culture_7~9（细川改用 culture_7）
- [ ] 君主、僭称者、占位领主与贵妇（tf_male/tf_female）
- [ ] 称号、形容词字符串（csv 汉字间空格，沿用 spaced()）
- [ ] 援军模板与配套兵种占位（名称"待实装"，装备留空 D14）
- [ ] 不新增据点（D17）；临时分配脚本单独提交

**不在本轮**：兵种树、外交配对、尼子站队、据点新增、城名、旗帜贴图、人物列传。

---

## 测试单（C部分，用户执行）

1. `python2 compile.py` → 结果：**未编译**（本机无 python2）
2. `python3 tools/guard_adult_system.py` → 结果：**未运行**（待用户）
3. 新开档 → 测试菜单休息30天 → 贴 rgl_log 末尾
4. 最终结果写：**待用户实测**
