# 1493 现状核对与资源审计报告 (docs/s5_status_audit.md)

## 1. 王国据点拥有量统计表 (城镇 / 城堡 / 村庄)

| 王国编号 | 势力中文名 | parties.txt 静态表 (城/堡/村) | game_start 脚本分配 (城/堡/村) | 细川与村庄归属分析结论 |
|---|---|---|---|---|
| `fac_kingdom_1` | 六角家 | 0 / 0 / 0 (全中立) | 2 / 6 / **0** | 村庄全地图无主 (时序 BUG) |
| `fac_kingdom_2` | 越中公方 | 0 / 0 / 0 (全中立) | 4 / 8 / **0** | 同上 |
| `fac_kingdom_3` | 畠山尾州家 | 0 / 0 / 0 (全中立) | 4 / 7 / **0** | 同上 |
| `fac_kingdom_4` | 朝仓家 | 0 / 0 / 0 (全中立) | 3 / 7 / **0** | 同上 |
| `fac_kingdom_5` | 大内家 | 0 / 0 / 0 (全中立) | 3 / 8 / **0** | 同上 |
| `fac_kingdom_6` | 山名家 | 0 / 0 / 0 (全中立) | 4 / 8 / **0** | 同上 |
| `fac_kingdom_7` | **细川京兆家** | **0 / 0 / 0** (全中立) | **2 / 4 / 0** | **城镇 2，城堡 4，村庄 0** |
| `fac_kingdom_8` | 畠山总州家 | 0 / 0 / 0 | 0 / 0 / 0 | 空壳预留 |
| `fac_kingdom_9` | 尼子家 | 0 / 0 / 0 | 0 / 0 / 0 | 空壳预留 |

### 细川村庄为 0 之技术成因与最小修复方案
- **成因定位**：`module_scripts.py` 内部执行时序颠倒。第 365~397 行的 `fill_village_bound_centers` 循环按坐标将村庄就近绑定给城堡和城镇，并立即提取母城的 faction 赋予村庄。然而在第 365 行时，全部城堡城镇尚未初始化势力（皆为 `fac_neutral` = 3），导致全地图 110 个村庄全被赋予中立！而后文第 661~739 行对城镇城堡分封势力后，再无任何脚本对村庄重新刷新势力，导致全图所有王国的开局村庄数实际上全为 0。
- **最小修复方案（待用户批准后实施，本轮只读不改）**：
  在 `module_scripts.py` 第 740 行（城堡城镇分配完毕后），插入一段轻量修正块：
  ```python
  (try_for_range, ":cur_village", villages_begin, villages_end),
    (party_get_slot, ":bound_center", ":cur_village", slot_village_bound_center),
    (store_faction_of_party, ":center_fac", ":bound_center"),
    (call_script, "script_give_center_to_faction_aux", ":cur_village", ":center_fac"),
  (try_end),
  ```

---

## 2. 王国领主数量与细川内众核对

- **各王国领主总数 (含君主)**:
  - 六角: 14 位 (`kingdom_1_lord` + 13 位家臣: `knight_1_1`~`1_7`, `knight_1_15`~`1_20`)
  - 越中公方: 21 位 (`kingdom_2_lord` + 20 位家臣)
  - 畠山尾州: 21 位 (`kingdom_3_lord` + 20 位家臣)
  - 朝仓: 21 位 (`kingdom_4_lord` + 20 位家臣)
  - 大内: 21 位 (`kingdom_5_lord` + 20 位家臣)
  - 山名: 21 位 (`kingdom_6_lord` + 20 位家臣)
  - **细川**: **8 位** (`kingdom_7_lord` 细川政元 + 7 位家臣: `knight_1_8`~`knight_1_14`)
  - 畠山总州 / 尼子: 0 位

- **`knight_1_8` ~ `knight_1_14` 详细档案**:
  - `trp_knight_1_8`: 香西元长 | `fac_kingdom_7` | 动态分封
  - `trp_knight_1_9`: 药师寺元一 | `fac_kingdom_7` | 动态分封
  - `trp_knight_1_10`: 三好之长 | `fac_kingdom_7` | 动态分封
  - `trp_knight_1_11`: 安富元家 | `fac_kingdom_7` | 动态分封
  - `trp_knight_1_12`: 细川政贤 | `fac_kingdom_7` | 动态分封
  - `trp_knight_1_13`: 足利义澄 | `fac_kingdom_7` | 动态分封
  - `trp_knight_1_14`: 上野尚长 | `fac_kingdom_7` | 动态分封
  - 说明：7 人在静态脚本中未写死封地，开局由 `script_assign_lords_to_empty_centers` (行 808) 自动在细川 6 座城邑 (`town_4`, `town_6`, `castle_20`, `castle_26`, `castle_27`, `castle_35`) 中分配。君主细川政元于第 749 行静态固定领有 `town_6` (京都·室町第)。

---

## 3. 日本战马 BRF 流式解析与引擎日志核验

- **BRF 声明数与实际结构 (`Resource/onr_items1.brf`)**:
  - Texture 声明数: **36**
  - Material 声明数: **35**
  - Mesh 声明数: **268**
- **三款战马网格与 Flags 状态**:
  - `samurai_horse`: Flags = `0x00000000` (0), 绑定材质 `samurai_horse`
  - `deer_horse`: Flags = `0x00000000` (0), 绑定材质 `deer_horse`
  - `dragon_horse`: Flags = `0x00000000` (0), 绑定材质 `dragon_horse`
  - **网格异同结论**：`samurai_horse` 与 `deer_horse` 具有完全一致的顶点与几何体数据 (字节长度 35,864 完全相同，由 S4 阶段修补时复用)，二者属于**同一套 3D 网格模型，分别绑定不同的材质槽与贴图**；`dragon_horse` 则为**另一套完全不同的独立网格模型**。
- **`rgl_log.txt` 核查结果**:
  - 最后修改时间: `2026-10-10 18:31:14` (**昨日留存日志，非本轮新启动产生**)
  - "Unable to find" 报警总数: **7 行**
  - `Unable to find mesh samurai_horse` 报警数: **0 行** (已彻底解决)。

