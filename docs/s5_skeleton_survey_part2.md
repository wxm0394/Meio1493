# S5 骨架调查 Part 2：文化 ID 扩展影响

**日期**: 2026-10-11
**分支**: nine-skeleton
**范围**: 只读调查，未修改任何文件
**依据**: 用户映射（K1六角/K2赤松/K3畠山尾州家/K4朝仓/K5大内/K6山名/K7细川/K8畠山总州家/K9尼子；culture_N 与 kingdom_N 同序）

---

## 1. fac_culture_1~6 定义位置

**文件**: `module_factions.py`

| 行号 | 定义 |
|------|------|
| 33 | `("culture_1", "Rokkaku", 0, 0.9, [], [])` |
| 34 | `("culture_2", "Ashikaga", 0, 0.9, [], [])` |
| 35 | `("culture_3", "Hatakeyama", 0, 0.9, [], [])` |
| 36 | `("culture_4", "Asakura", 0, 0.9, [], [])` |
| 37 | `("culture_5", "Ouchi", 0, 0.9, [], [])` |
| 38 | `("culture_6", "Yamana", 0, 0.9, [], [])` |

**说明**: 
- 文化 faction 紧随 `dark_knights` 之后、`player_faction` 之前
- 新增的 culture_7/8/9 应插在第 38 行之后（culture_6 与 player_faction 之间），以保持 `cultures_begin`/`cultures_end` 范围连续
- 文化名称需按新映射改名：culture_2 "Ashikaga"→"Akamatsu"、culture_3 "Hatakeyama"→"Hatakeyama Bishu"（或按用户定夺）

---

## 2. 新增 culture_7/8/9 的 ID 后移影响

### 当前 ID 分配（`ID_factions.py`，自动生成）

| Faction | 当前 ID |
|---------|---------|
| fac_culture_1 | 7 |
| fac_culture_2 | 8 |
| fac_culture_3 | 9 |
| fac_culture_4 | 10 |
| fac_culture_5 | 11 |
| fac_culture_6 | 12 |
| fac_player_faction | 13 |
| fac_player_supporters_faction | 14 |
| fac_kingdom_1 | 15 |
| fac_kingdom_2 | 16 |
| fac_kingdom_3 | 17 |
| fac_kingdom_4 | 18 |
| fac_kingdom_5 | 19 |
| fac_kingdom_6 | 20 |
| fac_kingdom_7 | 21 |
| fac_kingdoms_end | 22 |
| fac_robber_knights | 23 |
| fac_khergits | 24 |
| fac_black_khergits | 25 |
| fac_manhunters | 26 |
| fac_deserters | 27 |
| fac_mountain_bandits | 28 |
| fac_forest_bandits | 29 |
| fac_undeads | 30 |
| fac_slavers | 31 |
| fac_peasant_rebels | 32 |
| fac_noble_refugees | 33 |
| fac_culture_player | 34 |

### 后移影响

在 culture_6（ID 12）后插入 culture_7/8/9，则 **ID 13~34 全部 +3**：

| Faction | 新 ID | 变化 |
|---------|-------|------|
| fac_culture_7 | 13 | 新增 |
| fac_culture_8 | 14 | 新增 |
| fac_culture_9 | 15 | 新增 |
| fac_player_faction | 16 | +3 |
| fac_player_supporters_faction | 17 | +3 |
| fac_kingdom_1~7 | 18~24 | +3 |
| fac_kingdoms_end | 25 | +3 |
| fac_robber_knights ~ fac_culture_player | 26~37 | +3 |

**风险评估**: 
- ✅ 代码中均使用符号名（`fac_kingdom_1` 等），编译器自动重算 ID，无需手动改数字
- ✅ `ID_factions.py` 为自动生成文件，编译时重建
- ⚠️ 需检查是否有硬编码数字 ID（见第 3 节，已查无硬编码）

---

## 3. 按文化序号做偏移的数组/计算

### 3.1 发现一处：`trees_scripts.py:160` ⚠️ 必须改

**文件**: `trees_scripts.py`
**行号**: 160

```python
(store_sub, ":num", ":culture", fac_culture_1), (val_mod, ":num", 6),
```

**上下文**（第 158-162 行）:
```python
("prsnt_culture_troop_tree",
 [(store_script_param_1, ":culture"),
  (store_sub, ":num", ":culture", fac_culture_1), (val_mod, ":num", 6),
  (store_add, ":slot",  ":num","mesh_pic_arms_swadian"),
```

**问题**:
- 计算 `num = (culture - fac_culture_1) % 6`，用于选择 6 种文化徽章 mesh（`mesh_pic_arms_swadian` + 0~5）
- 新增 3 个文化后：culture_7→0、culture_8→1、culture_9→2，**与 culture_1/2/3 碰撞**
- 需改为 `(val_mod, ":num", 9)`，并补充 3 个新 mesh（`pic_arms_*` 系列）

**同文件第 21 行**为注释掉的相同代码，无需处理。

### 3.2 `is_between` 检查：无需改动 ✅

以下位置使用符号常量，范围自动扩展：

| 文件 | 行号 | 代码 |
|------|------|------|
| module_game_menus.py | 6087 | `(is_between, ":players_culture", cultures_begin, cultures_end)` |
| module_game_menus.py | 6103 | `(is_between, ":players_culture", cultures_begin, cultures_end)` |

**说明**: `cultures_begin = "fac_culture_1"`，`cultures_end = "fac_player_faction"`，新文化插在二者之间后自动被包含。

### 3.3 硬编码数字 ID：无 ✅

- `ID_factions.py` 为自动生成，不手动改
- 游戏逻辑代码中未发现硬编码的文化数字 ID（如 `7`、`12` 等指代文化）

---

## 4. 细川 culture_1 → culture_7：需改位置清单

### 4.1 `module_scripts.py:321`（game_start 初始化）⚠️ 必须改

**文件**: `module_scripts.py`
**行号**: 321

```python
(faction_set_slot, "fac_kingdom_7",  slot_faction_culture, "fac_culture_1"),
```

**改为**:
```python
(faction_set_slot, "fac_kingdom_7",  slot_faction_culture, "fac_culture_7"),
```

**上下文**（第 318-323 行）:
```python
# S4: Hosokawa Clan
(faction_set_slot, "fac_kingdom_7",  slot_faction_culture, "fac_culture_1"),  # ← 改这里
(faction_set_slot, "fac_kingdom_7",  slot_faction_leader, "trp_kingdom_7_lord"),
(troop_set_slot, "trp_kingdom_7_lord", slot_troop_renown, 1200),
```

### 4.2 `module_scripts.py:7554-7609`（initialize_faction_troop_types）⚠️ 需加分支

**文件**: `module_scripts.py`
**行号**: 7554, 7565, 7576, 7587, 7598, 7609

当前为 6 个 `else_try` 分支，分别处理 culture_1~6：
- 7554: `(faction_slot_eq, ":faction_no", slot_faction_culture, "fac_culture_1")`
- 7565: `(faction_slot_eq, ":faction_no", slot_faction_culture, "fac_culture_2")`
- 7576: `(faction_slot_eq, ":faction_no", slot_faction_culture, "fac_culture_3")`
- 7587: `(faction_slot_eq, ":faction_no", slot_faction_culture, "fac_culture_4")`
- 7598: `(faction_slot_eq, ":faction_no", slot_faction_culture, "fac_culture_5")`
- 7609: `(faction_slot_eq, ":faction_no", slot_faction_culture, "fac_culture_6")`

**需新增**: culture_7、culture_8、culture_9 的分支（在 7609 之后、`try_end` 之前）。

**注意**: 
- 细川（kingdom_7）在第 7621 行有 S4 覆盖段（`# S4: Hosokawa Clan`），会重设全部兵种 slot，因此即使不加 culture_7 分支也不会崩溃
- 但为完整性仍建议加分支；K8/K9 则**必须**加分支（无 S4 覆盖）

### 4.3 `d2026_scripts.py:20194`（kct_restore_native_guards）⚠️ 需加分支

**文件**: `d2026_scripts.py`
**行号**: 20194 起（至约 20230）

当前 6 个分支处理 culture_1~6 的守卫兵种指派。循环范围为 `fac_kingdom_1` 到 `fac_kingdoms_end`，新增 K8/K9 后会自动包含。

**需新增**: culture_7、culture_8、culture_9 的分支（仿照现有格式）。

### 4.4 `trees_scripts.py:160`（见 3.1）⚠️ 必须改

mod 6 → mod 9（与 4.2/4.3 独立，此处是 UI 显示）。

### 4.5 兵种文化字段：无 ✅

- `module_troops.py` 的兵种定义中**无**直接的文化字段
- 兵种文化通过所属 faction 的 `slot_faction_culture` 间接确定
- 因此无需逐个改兵种，只需改 faction 的 culture slot（即 4.1）

### 4.6 其他引用：无需改动

| 文件 | 行号 | 说明 |
|------|------|------|
| tools/apply_cns_japan.py:28 | `"fac_culture_1": "六角文化"` | 构建工具的中日文映射，与游戏逻辑无关 |
| tools/build_s4_investigation.py:99 | 注释 | 调查工具，非游戏代码 |
| tools/update_troops_and_scripts.py:232,236 | 历史修改脚本 | 已执行过的工具，非游戏代码 |
| module_game_menus.py:6104 | 注释掉的代码 | `# (neq, ":players_culture", "fac_culture_1")`，已禁用 |

---

## 5. module_constants.py 文化常量

**文件**: `module_constants.py`

| 行号 | 常量 | 值 |
|------|------|-----|
| 153 | `slot_faction_culture` | 10 |
| 1537 | `cultures_begin` | `"fac_culture_1"` |
| 1538 | `cultures_end` | `"fac_player_faction"` |

**说明**:
- `cultures_begin`/`cultures_end` 为符号引用，新文化插在二者之间后**无需修改**常量本身
- `slot_faction_culture = 10` 为 slot 索引，与文化数量无关，无需改动

**相关常量**（供参考，无需改动）:
- `module_constants.py:1541`: `kingdoms_begin = "fac_player_supporters_faction"`
- `module_constants.py:1542`: `kingdoms_end = "fac_kingdoms_end"`
- `module_constants.py:1544`: `npc_kingdoms_begin = "fac_kingdom_1"`
- `module_constants.py:1545`: `npc_kingdoms_end = kingdoms_end`

---

## 6. 汇总：实施时必须改动的位置

| # | 文件 | 行号 | 改动内容 | 优先级 |
|---|------|------|----------|--------|
| 1 | module_factions.py | 38 后 | 新增 culture_7/8/9 定义 | P0 |
| 2 | module_factions.py | 34-35 | culture_2/3 改名（Ashikaga→Akamatsu 等，按用户定） | P1 |
| 3 | module_scripts.py | 321 | kingdom_7 的 culture_1 → culture_7 | P0 |
| 4 | module_scripts.py | 7609 后 | initialize_faction_troop_types 加 culture_7/8/9 分支 | P0 |
| 5 | d2026_scripts.py | ~20230 | kct_restore_native_guards 加 culture_7/8/9 分支 | P0 |
| 6 | trees_scripts.py | 160 | `val_mod 6` → `val_mod 9`，并补 3 个 mesh | P1（UI） |
| 7 | module_scripts.py | 7621 后 | 为 K8/K9 加 S4 式兵种覆盖段（仿细川） | P0（B阶段） |

**注**: 
- 本表仅列与文化 ID 扩展直接相关的位置
- 完整的 K8/K9 新增条目清单（君主/领主/贵妇/援军模板等）见 `docs/s5_skeleton_survey.md`（主调查文档）
- P0 = 不改会导致崩溃或逻辑错误；P1 = 影响显示或需用户定夺
