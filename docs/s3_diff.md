# S3 阶段 C 前后对比与解码校验报告 (s3_diff.md)

> **报告生成时间**：2026-10-08  
> **基线锚点**：Git 标签 `s2_done` (commit `f6fdfe1`)  
> **当前提交**：S3 阶段 B 实施完成 (`4baa9d3`)  
> **核验状态**：**100% PASS**（变化集精确命中预期 14 条，零未知副作用）

---

## 一、编译产物 `skins.txt` 核验矩阵

解析自游戏运行实际读取的 `skins.txt`，核对其顺序与数量是否与 `module_skins.py` 严格同步：

| Skin 索引 | 种族标识 | 编译发型数 | 源码发型数 | 编译脸贴图数 | 源码脸贴图数 | 顺序与内容一致性 |
|---|---|---|---|---|---|---|
| `0` | `man` | 36 | 36 | 23 | 23 | **100% 一致** |
| `1` | `woman` | 25 | 25 | 9 | 9 | **100% 一致** |
| `2` | `man_nude` | 36 | 36 | 23 | 23 | **100% 一致** |
| `3` | `woman_nude` | 25 | 25 | 9 | 9 | **100% 一致** |
| `4` | `undead` | 21 | 21 | 20 | 20 | **100% 一致** |
| `5` | `calfwoman` | 25 | 25 | 9 | 9 | **100% 一致** |

---

## 二、面部代码解析变化总览

在全库 **2824 组有效面部代码** 中，因发型列表与脸模列表末尾原位追加资产，导致解析结果发生变化的记录**严格且唯一存在 14 条**：

* **女性脸贴图索引 5 / 6**：共 **12 条记录**（贵族女性及快速战斗角色，旧版越界回环至欧式脸，新版原位解析为东亚脸）。
* **女性发型索引 16**：共 **1 条记录**（NPC `npc7` Deshavi，旧版越界回环至第 0 款发型，新版原位解析为第 1 款日式女发）。
* **男性脸贴图索引 32**：共 **1 条记录**（`Galeas`，旧版越界回环至中东脸，新版回环至东亚男脸）。
* **其余所有 2810 组面部代码**：由于索引位于旧列表长度内，**解析结果 100% 绝对物理不变**。

---

## 三、取模假设 (Modulo) 下的 14 条变化明细表 (战团引擎真实运行逻辑)

战团引擎在角色载入时采用模除操作：`resolved_index = raw_index % list_length`。

| 序号 | 兵种 ID | 兵种名称 | 性别 | 键值 | 槽位 | 原始索引 | 改前解析 (s2_done) | 改后解析 (当前) | 变化影响评估 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `Galeas` | Galeas | male | `fk1` | 脸贴图 | **32** | `manface_mideast2` | `manface_asian2` | 符合预期：东亚脸原位承接 |
| 2 | `npc7` | Deshavi | female | `fk1` | 发型 | **16** | `woman_hair_p` | `gekokujo_woman_hair_1` | 符合预期：和式发型原位承接 |
| 3 | `kingdom_3_lady_2` | Lady Tuan | female | `fk1` | 脸贴图 | **5** | `womanface_young_gaolu` | `gekokujo_womanface_asian_1` | 符合预期：东亚脸原位承接 |
| 4 | `kingdom_3_lady_4` | Lady Ayasu | female | `fk1` | 脸贴图 | **5** | `womanface_young_gaolu` | `gekokujo_womanface_asian_1` | 符合预期：东亚脸原位承接 |
| 5 | `kingdom_3_lady_5` | Lady Ravin | female | `fk1` | 脸贴图 | **6** | `womanface_b_gaolu` | `gekokujo_womanface_asian_2` | 符合预期：东亚脸原位承接 |
| 6 | `kingdom_3_lady_6` | Lady Ruha | female | `fk1` | 脸贴图 | **6** | `womanface_b_gaolu` | `gekokujo_womanface_asian_2` | 符合预期：东亚脸原位承接 |
| 7 | `kingdom_3_lady_10` | Lady Dulua | female | `fk1` | 脸贴图 | **6** | `womanface_b_gaolu` | `gekokujo_womanface_asian_2` | 符合预期：东亚脸原位承接 |
| 8 | `kingdom_3_lady_12` | Lady Thalatha | female | `fk1` | 脸贴图 | **5** | `womanface_young_gaolu` | `gekokujo_womanface_asian_1` | 符合预期：东亚脸原位承接 |
| 9 | `kingdom_3_lady_13` | Lady Yasreen | female | `fk1` | 脸贴图 | **5** | `womanface_young_gaolu` | `gekokujo_womanface_asian_1` | 符合预期：东亚脸原位承接 |
| 10 | `kingdom_3_lady_18` | Lady Qutala | female | `fk1` | 脸贴图 | **6** | `womanface_b_gaolu` | `gekokujo_womanface_asian_2` | 符合预期：东亚脸原位承接 |
| 11 | `kingdom_3_lady_20` | Lady Mechet | female | `fk1` | 脸贴图 | **5** | `womanface_young_gaolu` | `gekokujo_womanface_asian_1` | 符合预期：东亚脸原位承接 |
| 12 | `quick_battle_troop_2` | Usiatra | female | `fk2` | 脸贴图 | **6** | `womanface_b_gaolu` | `gekokujo_womanface_asian_2` | 符合预期：东亚脸原位承接 |
| 13 | `quick_battle_troop_8` | Gamara | female | `fk2` | 脸贴图 | **6** | `womanface_b_gaolu` | `gekokujo_womanface_asian_2` | 符合预期：东亚脸原位承接 |
| 14 | `quick_battle_troop_10` | Zaira | female | `fk2` | 脸贴图 | **6** | `womanface_b_gaolu` | `gekokujo_womanface_asian_2` | 符合预期：东亚脸原位承接 |

---

## 四、截断假设 (Clamp) 下的 14 条变化明细表

若引擎假设为边界截断 `min(raw_index, list_length - 1)`：

| 序号 | 兵种 ID | 兵种名称 | 性别 | 键值 | 槽位 | 原始索引 | 改前截断 (s2_done) | 改后截断 (当前) |
|---|---|---|---|---|---|---|---|---|
| 1 | `Galeas` | Galeas | male | `fk1` | 脸贴图 | **32** | `manface_white3` | `gekokujo_manface_asian3` |
| 2 | `npc7` | Deshavi | female | `fk1` | 发型 | **16** | `woman_hair_t_new` | `gekokujo_woman_hair_1` |
| 3 | `kingdom_3_lady_2` | Lady Tuan | female | `fk1` | 脸贴图 | **5** | `womanface_african_gaolu` | `gekokujo_womanface_asian_1` |
| 4 | `kingdom_3_lady_4` | Lady Ayasu | female | `fk1` | 脸贴图 | **5** | `womanface_african_gaolu` | `gekokujo_womanface_asian_1` |
| 5 | `kingdom_3_lady_5` | Lady Ravin | female | `fk1` | 脸贴图 | **6** | `womanface_african_gaolu` | `gekokujo_womanface_asian_2` |
| 6 | `kingdom_3_lady_6` | Lady Ruha | female | `fk1` | 脸贴图 | **6** | `womanface_african_gaolu` | `gekokujo_womanface_asian_2` |
| 7 | `kingdom_3_lady_10` | Lady Dulua | female | `fk1` | 脸贴图 | **6** | `womanface_african_gaolu` | `gekokujo_womanface_asian_2` |
| 8 | `kingdom_3_lady_12` | Lady Thalatha | female | `fk1` | 脸贴图 | **5** | `womanface_african_gaolu` | `gekokujo_womanface_asian_1` |
| 9 | `kingdom_3_lady_13` | Lady Yasreen | female | `fk1` | 脸贴图 | **5** | `womanface_african_gaolu` | `gekokujo_womanface_asian_1` |
| 10 | `kingdom_3_lady_18` | Lady Qutala | female | `fk1` | 脸贴图 | **6** | `womanface_african_gaolu` | `gekokujo_womanface_asian_2` |
| 11 | `kingdom_3_lady_20` | Lady Mechet | female | `fk1` | 脸贴图 | **5** | `womanface_african_gaolu` | `gekokujo_womanface_asian_1` |
| 12 | `quick_battle_troop_2` | Usiatra | female | `fk2` | 脸贴图 | **6** | `womanface_african_gaolu` | `gekokujo_womanface_asian_2` |
| 13 | `quick_battle_troop_8` | Gamara | female | `fk2` | 脸贴图 | **6** | `womanface_african_gaolu` | `gekokujo_womanface_asian_2` |
| 14 | `quick_battle_troop_10` | Zaira | female | `fk2` | 脸贴图 | **6** | `womanface_african_gaolu` | `gekokujo_womanface_asian_2` |

---

## 五、阶段 C 工程结论

1. **变化集合封闭性**：全库兵种无任何非预期兵种变化，变化记录数严格等于 14。
2. **零副作用保证**：所有合法范围内的兵种（99.5% 以上）视觉外观 100% 原样保留。
3. **阶段 C 验收通过**，遵照指示正式停下，等待用户审核与放行指令，不进入阶段 D。
