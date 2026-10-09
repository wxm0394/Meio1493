# S4 细川家最小切片实装与验证报告

## 1. 概述与切片范围
本阶段（S4 阶段 B）在阶段 A 详细调查报告（`docs/s4_investigation.md`）的基础上，执行了**细川家（Hosokawa Clan）最小切片**的实装。

### 零破坏原则遵守情况
- **未改动原有势力**：斯瓦迪亚等 Calradia 6 势力、强盗、中立势力全部完好保留。
- **未打乱地图据点与领主**：所有原有城镇、城堡、村庄归属保持原样；原有国王与领主未做迁移。
- **成人系统红线 100% 遵守**：未触动 `header_troops.py`、`module_skins.py` 种族列表、`start_fucking` 及其它性爱相关脚本；`guard_adult_system.py` 校验全部 PASS。
- **10 势力 Slot 安全上限遵守**：当前有效王国总数为 8（玩家支持者 + 6 Calradia 王国 + 细川家），严格位于 10 个安全上限内，未发生阵营槽覆盖冲突。

---

## 2. 切片具体实装清单

### 2.1 势力定义与槽位初始化
- `module_factions.py`:
  - 在 `kingdoms_end` 紧邻前插入 `kingdom_7`（Hosokawa Clan，颜色 `0x2C4C38` 细川九曜墨绿，初始阵营关系 `0.9`）。
- `module_strings.py`:
  - 增加 `str_kingdom_7_adjective` = `"Hosokawa"`。
- `module_scripts.py`:
  - `game_start`: 为 `fac_kingdom_7` 配置文化为 `fac_culture_1`（复用过渡）、旗帜为 `mesh_banner_kingdom_f`、形容词为 `str_kingdom_7_adjective`。
  - `initialize_faction_troop_types`: 针对 `fac_kingdom_7` 覆写其 5 阶主力兵种、守卫、逃兵、信使及三阶援军模板 (`pt_kingdom_7_reinforcements_a/b/c`)。
  - 快速战斗兵种分配槽位配置完成。

### 2.2 援军模板 (`module_party_templates.py`)
- `pt_kingdom_7_reinforcements_a`: 5-10 新兵 + 2-4 足轻。
- `pt_kingdom_7_reinforcements_b`: 3-6 枪足轻 + 2-4 弓足轻。
- `pt_kingdom_7_reinforcements_c`: 2-4 武士侍从 + 1-3 细川武士。

### 2.3 细川家 6 阶 9 兵种树 (`module_troops.py`)
全部兵种基于 S2 实装的 78 件和风装备与标准战团底座数值规范配置：

| 兵种 ID | 兵种名 | 阶级 | 等级 | 主要装备 | 升级去向 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `hosokawa_ashigaru_recruit` | 细川足轻新兵 | T1 | 4 | 竹枪、粗布小袖、菅笠/阵笠、草鞋 | `hosokawa_ashigaru` |
| `hosokawa_ashigaru` | 细川足轻 | T2 | 9 | 袋枪、太刀、小袖、铁阵笠、脚绊 | 枪足轻 / 弓足轻 |
| `hosokawa_yari_ashigaru` | 细川枪足轻 | T3 | 14 | 菊池枪、野太刀、足轻腹卷胴、阵笠 | `hosokawa_samurai_retainer` |
| `hosokawa_yumi_ashigaru` | 细川弓足轻 | T3 | 14 | 和弓、竹矢、腰刀、足轻腹卷胴、阵笠 | `hosokawa_yumi_samurai` |
| `hosokawa_samurai_retainer` | 细川武士侍从 | T4 | 19 | 备前长船、大身枪、胸当甲、星兜、臑当 | `hosokawa_samurai` |
| `hosokawa_yumi_samurai` | 细川弓武士 | T4 | 19 | 重和弓、重竹矢、太刀、胸当甲、筋兜 | `hosokawa_master_bowman` |
| `hosokawa_samurai` | 细川武士 | T5 | 24 | 村正/兼定、素枪、胴丸/最上胴、阿古陀形兜 | `hosokawa_hatamoto_cavalry` |
| `hosokawa_master_bowman` | 细川弓名人 | T5 | 24 | 重和弓、强竹矢、长刀、二枚胴、筋兜 | (终级步弓) |
| `hosokawa_hatamoto_cavalry` | 细川旗本骑兵 | T6 | 28 | 蜻蛉切、正宗、当世具足/大铠、战马、重兜 | (终级具装骑兵) |

### 2.4 安全面容形变键实现
- 定义了中立面容码 `japanese_man_face_1` 与 `japanese_man_face_2`。
- 经由位运算构造，确保 28 个形变键严格位于 `[2, 5]`（基准为 3 与 4），彻底杜绝边界极值（0 与 7）引发的面部网格穿模或撕裂。
- 性别维持男性标志（未设置 `tf_female`），防止触发女性皮肤分支或成人动画错乱。

### 2.5 扎营测试菜单 (`module_game_menus.py`)
- 在营地菜单（`camp`）中添加作弊测试项：
  - 选项名：`CHEAT: Recruit 5 Hosokawa Ashigaru Recruits.`
  - 条件：开启作弊模式时显示（`$cheat_mode >= 1`）。
  - 执行：直接向玩家部队加入 5 名细川足轻新兵，并输出系统提示。

---

## 3. 静态校验与编译结果

1. **WRECK 编译器 (`python2 compile.py`)**:
   - 结果：`COMPILATION SUCCESSFUL`。
   - 0 语法错误、0 致命异常，成功导出全部 `.txt` 至游戏模组目录。
2. **成人系统守卫 (`python3 tools/guard_adult_system.py`)**:
   - 结果：`所有红线校验 100% 通过！`
   - `header_troops.py` 零改动、`module_skins.py` 种族总数与成对性一致、`start_fucking` 脚本哈希与 baseline 严格一致。
3. **S4 专有切片校验器 (`python3 tools/verify_s4_slice.py`)**:
   - [PASS] 9 个兵种全部完整编译进 `troops.txt`。
   - [PASS] `fac_kingdom_7` 完整存在于 `factions.txt`。
   - [PASS] 升级链 100% 匹配预期拓扑（无孤立无死循环）。
   - [PASS] 全部 68 处装备项均合法存在于 `item_kinds1.txt`。
   - [PASS] 全部 9 个兵种 28 个形变键严格处于 `[2, 5]` 安全中立区间。

---

## 4. 用户游戏内验证清单 (In-Game Checklist)

用户进入游戏后，请按照以下步骤快速核验最小切片：

1. **启动与进入游戏**：
   - 启动游戏（或载入既有测试存档，亦可开启全新测试档）。
   - 开启作弊模式（启动器勾选 Enable Cheats，或游戏内按 Ctrl+~ 输入 `cheatmode 1`）。
2. **招募细川兵种**：
   - 在大地图上点击“扎营”（Camp）。
   - 点击选项：“`CHEAT: Recruit 5 Hosokawa Ashigaru Recruits.`”。
   - 查看队伍面板（Party），确认 5 名“细川足轻新兵”已加入队伍。
3. **升级链测试**：
   - 使用 Ctrl+X 为部队增加经验，逐步测试升级树的各条分支：
     - T1 细川足轻新兵 -> T2 细川足轻。
     - T2 细川足轻 -> 二选一分支：T3 枪足轻 / T3 弓足轻。
     - T3 枪足轻 -> T4 武士侍从 -> T5 细川武士 -> T6 细川旗本骑兵。
     - T3 弓足轻 -> T4 弓武士 -> T5 细川弓名人。
4. **战场实机视觉核验**：
   - 进入一场战斗（如野怪劫匪或竞技场），观察细川兵种的 3D 模型：
     - 面部与五官无撕裂、反白或畸变。
     - 身上小袖、腹卷、具足、阵笠贴图正常，无白模。
     - 武器拿持与挥动动画正常（枪系刺击、野太刀挥斩、和弓射击）。
5. **回归测试（成人系统）**：
   - 在营地菜单点击“Fuck Test”或酒馆招募同伴触发成人互动，核验性爱场景动画、脱衣换装、退场恢复依然 100% 正常。
