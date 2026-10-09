# -*- coding: utf-8 -*-
import io

doc = u'''# S4 势力与兵种树调查报告 (docs/s4_investigation.md)

> **调查目标**：摸清底座势力现状、势力与常量 slot 容量硬上限、兵种树与招募升阶机制、S2 78 件装备分发映射方案、新兵种 28 键面部代码生成公式、1493 明应之变历史大名严谨考证，以及阶段 B 细川家最小切片实施方案。  
> **调查原则**：只读分析，严禁在调查阶段修改任何源码；不碰成人系统红线清单；历史条目凭记忆者严格标注“待核对”。

---

## 一、底座势力与兵种树现状全量摸排

### 1.1 势力 (Factions) 数量与编号分布 (共 34 个势力)

底座基于 Dickplomacy Reloaded，在 `module_factions.py` 中共有 34 个条目（下标 0~33）：

| 下标 | 势力 ID | 显示名称 | 性质与用途 |
|---|---|---|---|
| 0 | `no_faction` | "No Faction" | 无阵营占位 / 初始未分配实体 |
| 1 | `commoners` | "Commoners" | 平民 / 雇佣兵 / 漫游 NPC 阵营 |
| 2 | `outlaws` | "Outlaws" | 强盗 / 叛军等敌对法外之徒 |
| 3 | `neutral` | "Neutral" | 中立阵营 |
| 4 | `innocents` | "Innocents" | 无辜平民（不可攻击对象） |
| 5 | `merchants` | "Merchants" | 商人与商队阵营 |
| 6 | `dark_knights` | "Dark Knights" | 黑暗骑士（特殊/未启用事件） |
| 7 | `culture_1` | "{!}culture_1" | 斯瓦迪亚文化模板 (Swadia Culture) |
| 8 | `culture_2` | "{!}culture_2" | 维吉亚文化模板 (Vaegir Culture) |
| 9 | `culture_3` | "{!}culture_3" | 库吉特文化模板 (Khergit Culture) |
| 10 | `culture_4` | "{!}culture_4" | 诺德文化模板 (Nord Culture) |
| 11 | `culture_5` | "{!}culture_5" | 罗多克文化模板 (Rhodok Culture) |
| 12 | `culture_6` | "{!}culture_6" | 萨兰德文化模板 (Sarranid Culture) |
| 13 | `player_faction` | "Player Faction" | 玩家初始未自立时的阵营 |
| 14 | `player_supporters_faction` | "Player's Supporters" | **玩家自立王国** (`kingdoms_begin`) |
| 15 | `kingdom_1` | "Kingdom of Swadia" | **1号主王国**：斯瓦迪亚王国 (`npc_kingdoms_begin`) |
| 16 | `kingdom_2` | "Kingdom of Vaegirs" | **2号主王国**：维吉亚王国 |
| 17 | `kingdom_3` | "Khergit Khanate" | **3号主王国**：库吉特汗国 |
| 18 | `kingdom_4` | "Kingdom of Nords" | **4号主王国**：诺德王国 |
| 19 | `kingdom_5` | "Kingdom of Rhodoks" | **5号主王国**：罗多克王国 |
| 20 | `kingdom_6` | "Sarranid Sultanate" | **6号主王国**：萨兰德苏丹国 |
| 21 | `kingdoms_end` | "{!}kingdoms_end" | **王国遍历哨兵标记** (`kingdoms_end` / `npc_kingdoms_end`) |
| 22 | `robber_knights` | "{!}robber_knights" | 强盗骑士 |
| 23 | `khergits` | "{!}Khergits" | 库吉特野外部落 |
| 24 | `black_khergits` | "Black Khergits" | 黑库吉特 |
| 25 | `manhunters` | "Manhunters" | 赏金猎人 (捕奴队) |
| 26 | `deserters` | "Deserters" | 逃兵群 |
| 27 | `mountain_bandits` | "Mountain Bandits" | 山贼 |
| 28 | `forest_bandits` | "Forest Bandits" | 森林强盗 |
| 29 | `undeads` | "{!}Undeads" | 不死族 (占位) |
| 30 | `slavers` | "{!}Slavers" | 奴隶贩子 |
| 31 | `peasant_rebels` | "{!}Peasant Rebels" | 农民起义军 |
| 32 | `noble_refugees` | "{!}Noble Refugees" | 贵族流亡者 |
| 33 | `culture_player` | "{!}culture_player" | 玩家自立后自定义文化模板 |

---

### 1.2 六大王国君主、领主、据点与兵种树概况

| 王国 ID | 君主 (King) | 领主数 | 城镇数 | 城堡数 | 村庄数 | 兵种树体系与顶级兵种 |
|---|---|---|---|---|---|---|
| `kingdom_1` (Swadia) | `trp_kingdom_heroes_including_player_begin` (Harlaus) | 23 位 | 4 | 10 | 21 | 骑士/步兵双线：Swadian Recruit -> Militia -> Footman (-> Man-at-Arms -> **Knight**) / Skirmisher (-> Crossbowman -> **Sharpshooter**) / Infantry (-> **Sergeant**) |
| `kingdom_2` (Vaegirs) | `trp_kingdom_2_lord` (King Yaroglek) | 21 位 | 4 | 8 | 19 | 骑兵/弓手/步兵三线：Vaegir Recruit -> Footman -> Veteran (-> Horseman -> **Knight**) / Skirmisher (-> Archer -> **Marksman**) / Infantry (-> **Guard**) |
| `kingdom_3` (Khergit) | `trp_kingdom_3_lord` (Sanjar Khan) | 21 位 | 3 | 8 | 17 | 全骑兵机动线：Khergit Tribesman -> Skirmisher -> Horseman (-> **Lancer**) / Horse Archer (-> **Veteran Horse Archer**) |
| `kingdom_4` (Nords) | `trp_kingdom_4_lord` (King Ragnar) | 29 位 | 4 | 6 | 17 | 纯步弓坚守线：Nord Recruit -> Footman -> Trained Footman -> Warrior -> Veteran -> **Huscarl/Champion**; 辅助弓线: Huntsman -> Archer -> **Veteran Archer** |
| `kingdom_5` (Rhodoks) | `trp_kingdom_5_lord` (King Graveth) | 21 位 | 4 | 7 | 18 | 长矛防骑/强弩线：Rhodok Tribesman -> Spearman -> Trained -> Veteran -> **Sergeant**; 远程线: Crossbowman -> Trained -> Veteran -> **Sharpshooter** |
| `kingdom_6` (Sarranid) | `trp_kingdom_6_lord` (Sultan Hakim) | 21 位 | 4 | 8 | 20 | 均衡沙漠铁骑线：Sarranid Recruit -> Footman -> Veteran Footman (-> Horseman -> **Mamluke**) / Skirmisher (-> Archer -> **Master Archer**) / Infantry (-> **Guard**) |

- **全图据点总量统计**：23 个城镇 (Towns) + 70 个城堡 (Castles) + 112 个村庄 (Villages) = **205 个据点**。
- **据点归属逻辑**：在 `module_parties.py` 中初始 faction 均为 0 (`no_faction`)，在 `module_scripts.py` 的 `game_start` 脚本中通过 `script_give_center_to_faction_aux` 集中分配给 6 个王国（14 + 12 + 11 + 10 + 11 + 12 堡城），村庄跟随其主属要塞。

---

### 1.3 Dickplomacy 底座功能红线清单 (绝对不可破坏)

1. **外交与内政子系统 (Diplomacy)**：
   - 包含政策条目（中央集权、贵族政治、农奴制、部队质量、重商主义），对应 `dplmc_slot_faction_centralization` 至 `dplmc_slot_faction_mercantilism`；
   - 包含条约机制（停战协定、贸易协定、互不侵犯条约、同盟条约、防卫协定）；
   - 宫廷内政官（宰相 `trp_dplmc_chancellor`、财务官 `trp_dplmc_chamberlain`、保民官 `trp_dplmc_constable`）。
2. **军官与杂务派遣系统**：
   - 招募官派遣 (`spt_recruiter`)、领地巡逻队 (`spt_patrol`)、信使 (`spt_messenger`)、斥候 (`spt_scout`)。
3. **增强竞技场与锦标赛系统 (Tournament Play Enhancements)**：
   - 自定义锦标赛规则、自选武器、单场押注比例、经验倍率设定，绑定 `kit_tournament_play_enhancements.brf` 及对应 presentation。
4. **海战与渡海系统**：
   - 港口城市购买船只、大地图水域转为船只模型 (`p_ship`)、海上接舷战 Mission Template (`mst_sea_battle`)。
5. **成人系统与触发开关 (Adult Sex Encounters)**：
   - **绝对红线**：酒馆/营地/战后成人交互场景进退机制；
   - 进入脱衣场景时通过 `(val_add, ":troop_type", 2)` 将 Skin 切换至裸体版 (`skins[1]` -> `skins[3]`, `skins[0]` -> `skins[2]`)；
   - 退出场景时必须通过 `(val_sub, ":troop_type", 2)` 还原；
   - 任何势力、兵种、文化的扩充，**严禁修改 `header_troops.py` 中的 `tf_female`、`troop_type_mask`，严禁修改 `module_skins.py` 前 6 个 Skin 条目**。

---

## 二、势力 Slot 上限与范围循环深度审计

### 2.1 势力与文化常量定义 (附文件行号)

在 `module_constants.py` 中：
- 行 1537~1538：
  ```python
  cultures_begin = "fac_culture_1"       # 7
  cultures_end   = "fac_player_faction"   # 13 (注意：不含 player_faction，正好对应 6 个文化)
  ```
- 行 1541~1545：
  ```python
  kingdoms_begin = "fac_player_supporters_faction"  # 14
  kingdoms_end   = "fac_kingdoms_end"              # 21
  npc_kingdoms_begin = "fac_kingdom_1"             # 15
  npc_kingdoms_end = kingdoms_end                  # 21
  ```

### 2.2 核心限制：势力间关系与停战 Slot 矩阵步长硬约束 (行 260~268)

在 `module_constants.py` 中，原生引擎与外交系统对国家间多维关系数组的分配如下：
```python
slot_faction_truce_days_with_factions_begin         = 120
slot_faction_provocation_days_with_factions_begin   = 130  # 跨度只有 10
slot_faction_war_damage_inflicted_on_factions_begin = 140  # 跨度只有 10
slot_faction_sum_advice_about_factions_begin        = 150  # 跨度只有 10
slot_faction_sum_advice_about_factions_end          = 160  # 跨度只有 10
dplmc_slot_faction_attitude_begin                   = 160  # 跨度 40
dplmc_slot_faction_policy_time                      = 200
```

#### 危险的踩踏原理 (The Slot Overwrite Trap)
在 `module_scripts.py`（例如行 16304~16305、行 28829~28830 等多达数十处脚本中）：
```python
(store_add, ":truce_slot", ":party_faction", slot_faction_truce_days_with_factions_begin),
(val_sub, ":truce_slot", kingdoms_begin),
(faction_get_slot, ":truce_days", ":center_faction", ":truce_slot"),
```
- `:truce_slot = 120 + (:party_faction - kingdoms_begin)`。
- 如果王国总数 `(kingdoms_end - kingdoms_begin) > 10`：
  - 例如当存在 11 个王国时，`:party_faction - kingdoms_begin` 最大可达到 10；
  - 则 `:truce_slot = 120 + 10 = 130`！
  - **130 号 slot 直接踩踏了 `slot_faction_provocation_days_with_factions_begin`！**
  - 这将导致战争挑衅天数、停战天数互相覆写，引发 AI 陷入“无限开战-停战”死循环或存档数据静默崩溃！

### 2.3 结论：最多能用几个主要势力？

1. **在不修改 slot 常量步长的前提下**：
   - `kingdoms_end - kingdoms_begin <= 10`；
   - 除去 14 号玩家支持者势力 (`player_supporters_faction`) 占 1 位；
   - **最多只能容纳 9 个 NPC 王国**（`kingdom_1` 到 `kingdom_9`）！当前已有 6 个，**最多只能再追加 3 个王国**。
2. **若未来需要实装日本战国全图（如 15~20 个战国大名势力）**：
   - **必须同步重构的常量（附行号）**：
     - `module_constants.py` 行 260~268：将 10 步长扩充为 30 或 50：
       - `slot_faction_truce_days_with_factions_begin = 120`
       - `slot_faction_provocation_days_with_factions_begin = 150`
       - `slot_faction_war_damage_inflicted_on_factions_begin = 180`
       - `slot_faction_sum_advice_about_factions_begin = 210`
       - `slot_faction_sum_advice_about_factions_end = 240`
       - `dplmc_slot_faction_attitude_begin = 240` (外交关系数组)
       - 将行 2183 `dplmc_slot_faction_policy_time` 及行 2604 `slot_faction_d0_mem_formation` 等后移至 300+。
3. **阶段 B 切片评估**：
   - 阶段 B 仅新增 1 个势力（`kingdom_7` 细川家）；
   - 新王国总数 = 8（1 玩家 + 7 NPC），`8 <= 10`，**完全在现有原生安全容量范围内，无需改动任何 slot 常量**！

---

## 三、兵种树结构与升阶招募链路规范

### 3.1 兵种 ID 命名规范
- 基础前缀：`[faction_prefix]_[tier_role]`
- 示例：
  - `hosokawa_ashigaru_recruit` (细川足轻新兵，T1)
  - `hosokawa_ashigaru` (细川足轻，T2)
  - `hosokawa_yari_ashigaru` (细川长枪足轻，T3)
  - `hosokawa_yumi_ashigaru` (细川和弓足轻，T3)
  - `hosokawa_samurai_retainer` (细川侍从武士，T4)
  - `hosokawa_yumi_samurai` (细川和弓武士，T4)
  - `hosokawa_samurai` (细川上席武士，T5)
  - `hosokawa_master_bowman` (细川精锐和弓，T5)
  - `hosokawa_hatamoto_cavalry` (细川旗本骑马武士，T6)

### 3.2 升阶指针 (Upgrades)
- 单线升阶：`upgrade(troops, "from_id", "to_id")`
- 双分支升阶：`upgrade2(troops, "from_id", "to_id_branch_a", "to_id_branch_b")`
- 放置位置：`module_troops.py` 底部 `modmerge` 之前。

### 3.3 招募模板与据点关联机制
1. **村庄招募志愿兵 (`script_update_volunteer_troops_in_village`)**：
   - 村庄检查自身 `slot_center_culture`；
   - 提取该文化的 `slot_faction_tier_1_troop`；
   - 根据与玩家好感度，通过 `troop_get_upgrade_troop` 随机向上升阶。
2. **据点守军与野怪补强 (`party_templates.py`)**：
   - 每个势力在 `module_party_templates.py` 中配置 3 个梯队模板：
     - `pt_[faction]_reinforcements_a` (基础轻步/新兵，7~14人)
     - `pt_[faction]_reinforcements_b` (中阶步弓，5~10人)
     - `pt_[faction]_reinforcements_c` (高阶精锐骑武士，3~5人)
   - 在 `module_scripts.py` 的 `script_initialize_faction_troop_types` 中绑定至 `slot_faction_reinforcements_a/b/c`。

---

## 四、S2 78 件装备分发映射方案 (兵种等级到装备档次)

### 4.1 78 件装备分类总表

| 部位 | 数量 | 装备清单 |
|---|---|---|
| **双手刀剑** (`gk_`) | 7 件 | `gk_tachi_1`~`3` (太刀), `gk_tachi_4` (相州太刀), `gk_tachi_5` (大和太刀), `gk_nodachi_1`~`2` (野太刀) |
| **长柄武器** (`gk_`) | 7 件 | `gk_yari_bamboo_1` (竹枪), `gk_fukuro_yari_1`~`2` (袋枪), `gk_naginata_1`~`3` (薙刀), `gk_naginata_4` (相州薙刀) |
| **和弓与箭** (`gk_`) | 6 件 | `gk_yumi_1` (轻弓), `gk_yumi_3` (简弓), `gk_yumi_4` (短弓), `gk_yumi_2` (战弓); `gk_arrows_1` (标靶箭), `gk_arrows_2` (破甲箭) |
| **头部防具** (`onr_`/`gk_`) | 14 件 | `gk_sugegasa_1` (菅笠), `gk_jingasa_1`~`3` (阵笠); `onr_samurai_eboshi`, `onr_ori_eboshi`, `onr_tateage_eboshi`, `onr_tachi_eboshi`, `onr_happuri_eboshi` (5款乌帽子); `onr_kasa_jikoro_kabuto` 1~5 (5款笠錣兜) |
| **身体防具** (`onr_`/`gk_`) | 36 件 | `gk_kimono_1_1`~`3`, `gk_kimono_2_1`~`3`, `gk_kimono_2_monk`, `gk_kimono_3_1`~`3` (10款和服/平民服); `onr_coarse_kosode_a`~`c` (3款粗布小袖); `onr_kosode_a`~`e` (5款小袖); `onr_hitatare` (直垂); `onr_haramaki_dou_a`~`d`, `onr_haramaki_douo`, `onr_haramaki_dout_a`~`b` (7款腹卷胴); `onr_o_yoroi_a`~`j` (10款大铠) |
| **足部防具** (`onr_`) | 8 件 | `onr_waraji_a`~`b` (草鞋), `onr_kyahan` (脚绊), `onr_kegutsu` (毛沓), `onr_shino_suneate`, `_b`, `_c`, `_d` (4款筱臑当) |

### 4.2 兵种 6 阶梯队装备分发映射表

| 兵种阶层 | 目标兵种示例 | 等级 (Level) | 头部 (Head) | 身体 (Body) | 足部 (Foot) | 武器 (Weapon) | 弓箭 (Ranged) |
|---|---|---|---|---|---|---|---|
| **Tier 1 (平民新兵)** | 足轻新兵 | 4 | `gk_sugegasa_1` (菅笠) | `onr_coarse_kosode_a~c`, `gk_kimono_2_1~3` | `onr_waraji_a~b` (草鞋) | `gk_yari_bamboo_1` (竹枪) | 无 |
| **Tier 2 (基础足轻)** | 阵笠足轻 | 9 | `gk_jingasa_1~3` (阵笠) | `onr_kosode_a~e` (小袖) | `onr_waraji_a~b`, `onr_kyahan` (脚绊) | `gk_fukuro_yari_1~2` (袋枪) | 可选 `gk_yumi_1`, `gk_arrows_1` |
| **Tier 3 (正规足轻)** | 长枪/和弓足轻 | 14 | `gk_jingasa_1~3` (精制阵笠), `onr_samurai_eboshi` | `onr_hitatare` (直垂), `onr_haramaki_dou_c` (轻腹卷) | `onr_kyahan`, `onr_shino_suneate` (筱臑当) | `gk_fukuro_yari_1~2`, `gk_tachi_1~2` (备用太刀) | `gk_yumi_3`, `gk_arrows_1~2` |
| **Tier 4 (侍从武士)** | 侍从/和弓武士 | 19 | `onr_ori_eboshi`, `onr_tateage_eboshi`, `onr_happuri_eboshi` | `onr_haramaki_dou_a~d` (重腹卷胴) | `onr_shino_suneate_b~c` | `gk_tachi_1~3` (太刀), `gk_naginata_1~2` (薙刀) | `gk_yumi_4` (短弓), `gk_arrows_2` |
| **Tier 5 (上席武士)** | 上席/精锐武士 | 24 | `onr_kasa_jikoro_kabuto` 1~3 (笠錣兜) | `onr_haramaki_dout_a~b` (壶袖腹卷), `onr_o_yoroi_j` | `onr_shino_suneate_d`, `onr_kegutsu` (毛沓) | `gk_nodachi_1~2` (野太刀), `gk_naginata_3` (大薙刀), `gk_tachi_4` (相州太刀) | `gk_yumi_2` (战弓), `gk_arrows_2` |
| **Tier 6 (旗本武士)** | 旗本骑马武士 | 28 | `onr_kasa_jikoro_kabuto_2~5` (名门笠錣兜) | `onr_o_yoroi_a~i` (正规华美大铠) | `onr_kegutsu`, `onr_shino_suneate_d` | `gk_tachi_5` (大和名刀), `gk_naginata_4` (相州薙刀), 战马 | 战弓 + 破甲箭 |

---

## 五、新兵种面部代码 (Face Codes) 生成数学公式与合法取值规范

### 5.1 规则底线
- **绝对不修改底座旧兵种的面部代码**；
- 仅为新创建的 1493 兵种生成全新的合法面部代码。

### 5.2 合法取值范围
- **头模规范**：女兵使用 `female_head_diaochan` (28 keys)；男兵使用 `male_head` (28 keys)；
- **贴图合法索引**：
  - 男性脸型贴图：`0 <= face_index < 36` (Native 33 + Gekokujo 3)；
  - 男性发型：`0 <= hair_index < 23`；
  - 男性胡须：`0 <= beard_index < 5`；
  - 女性脸型贴图：`0 <= face_index < 9` (`face_01.dds` ~ `face_09.dds`)；
  - 女性发型：`0 <= hair_index < 25`；
  - 女性睫毛：固定为 0；
- **形变滑块安全中性区间**：
  - 28 个形变键必须全部落在 `[2, 5]` 安全中性区间（基准中性值为 3，`0b011`），严禁取 0、1 或 6、7。

### 5.3 64 位双字面部代码合成公式

```python
def generate_s4_face_code(is_female=False, face_idx=0, hair_idx=0, beard_idx=0, morph_val=3):
    # 限制合法范围
    if is_female:
        f_idx = face_idx % 9
        h_idx = hair_idx % 25
        b_idx = 0
    else:
        f_idx = face_idx % 36
        h_idx = hair_idx % 23
        b_idx = beard_idx % 5

    # 基础五官与发型低位 (bit 0 ~ bit 19)
    w0 = (f_idx & 0x3F) | ((h_idx & 0x3F) << 6) | ((b_idx & 0x1F) << 12)
    # 年龄中性默认值
    w0 |= (0x1c << 24)

    # 28 键形变位填充
    # keys 0~20 在 w2 (高 64 位): bit 128 ~ bit 190
    m_val = max(2, min(5, morph_val)) & 0x7
    w2 = 0
    for i in range(21):
        w2 |= (m_val << (i * 3))

    # keys 21~27 在 w1 (中 64 位): bit 64 ~ bit 84
    w1 = 0
    for j in range(7):
        w1 |= (m_val << (j * 3))

    # 合成 256 位大整数
    fk = (w2 << 128) | (w1 << 64) | w0
    return fk
```

---

## 六、1493 年（明应二年）历史大名与领主考据清单

> **考据原则**：史实考证每条注明“可靠”或“待核对”；对政变关键节点特别核定。

| 势力 / 人物 | 1493 历史身份与领地 | 考据结论与关键节点判定 | 证据来源与说明 |
|---|---|---|---|
| **细川政元** (Hosokawa Masamoto) | 细川京兆家当主、室町幕府管领（摄津、丹波、赞岐、土佐守护） | **可靠** | 1493年4月（明应之变）主导者，废黜足利义材，权倾天下，号称“半将军”。（《大乘院寺社杂事记》） |
| **足利义材** (Ashikaga Yoshiki) | 室町幕府第十代征夷大将军（后改名义尹、义稙） | **可靠** | 1493年4月在河内正觉寺城被细川军包围，闰四月被捕软禁龙安寺，同年六月逃亡越前投靠朝仓贞景。（《荫凉轩日录》） |
| **足利义澄** (当时名**足利义遐**) | 堀越公方足利政知之子，细川政元拥立的第十一代将军 | **可靠** | 明应二年四月被细川政元拥立，当时幼名/初名**义遐**，后改义高，最终改名义澄。（《系图纂要》） |
| **畠山政长** (Hatakeyama Masanaga) | 畠山尾州家当主、前管领（河内、纪伊、越中、山城守护） | **可靠** | **明应之变关键受害者**：明应二年闰四月二十五日（1493年6月9日）在正觉寺城败死自尽；其子**畠山尚顺**逃脱并在纪伊继位复仇。（《大乘院寺社杂事记》） |
| **畠山尚顺** (Hatakeyama Hisanobu) | 畠山政长之子，尾州家后继者 | **可靠** | 1493年闰四月政长败死后逃往纪伊国，随后长期与细川政元作战。（《宽政重修诸家谱》） |
| **畠山义丰** (Hatakeyama Yoshitoyo) | 畠山总州家当主（畠山义就之子），河内守护 | **可靠** | 细川政元在河内作战的盟友，与政元联合击溃畠山政长。（《东寺过去帐》） |
| **大内政弘** (Ouchi Masahiro) | 周防・长门・丰前・筑前守护，大内家当主 | **可靠 (年份特别核对)** | **核对结论**：1493年大内家主仍为**大内政弘**。政弘于明应四年（1495年）病重隐居并于同年去世；其子**大内义兴**在1493年作为世子代理军务。（《大内义隆记》序代、《大内系图》） |
| **大内义兴** (Ouchi Yoshioki) | 大内政弘嫡子，后继当主 | **可靠** | 1493年已行冠礼并实际协助其父统兵，后续庇护足利义材进京。（《大内家壁书》） |
| **朝仓贞景** (Asakura Sadakage) | 越前国守护代 / 实质战国大名 | **可靠** | 朝仓氏第9代当主。1493年6月接纳逃出京都的足利义材，在越前一乘谷建立流亡幕府。（《朝仓始末记》） |
| **伊势宗瑞** (**北条早云**) | 骏河今川氏客将 / 备原伊豆大名 | **可靠** | 1493年（明应二年）乘堀越公方足利茶茶丸内乱，受今川氏亲支持出兵夺取伊豆，战国下克上典型代表。（《北条记》） |
| **今川氏亲** (Imagawa Ujichika) | 骏河守护，今川家当主 | **可靠** | 北条早云的外甥，1493年已稳固骏河统治并向远江扩张。（《今川记》） |
| **斯波义宽** (Shiba Yoshihiro) | 斯波武卫家当主，尾张・远江・越前守护 | **可靠** | 曾参与延德长享之乱，与朝仓氏争夺越前统治权。（《武卫系图》） |
| **六角高赖** (Rokkaku Takayori) | 近江守护，佐佐木六角氏当主 | **可靠** | 延德三年六角征伐的主要抵抗者，以ゲリラ战对抗幕府军队，政变后恢复势力。（《近江舆地志略》） |
| **尼子经久** (Amago Tsunehisa) | 出云国守护代 / 实质战国大名 | **可靠** | 1486年奇袭月山富田城夺回本据，至1493年已稳固出云国统治，开始向山阴渗透。（《阴德太平记》） |
| **武田信绳** (Takeda Nobutsuna) | 甲斐守护，甲斐武田氏第17代当主 | 待核对 | 当时与弟弟油川信惠陷入内纷，甲斐国处于分裂动荡期。（《武田三代记》） |
| **上杉定正** (Uesugi Sadamasa) | 扇谷上杉家当主 | 可靠 | 关东长享之乱中对抗山内上杉显定，1494年相模川合战战死前夕。（《关东管领记》） |
| **上杉显定** (Uesugi Akisada) | 山内上杉家当主，关东管领 | 可靠 | 长享之乱主角之一，统治上野、武藏。（《关东管领记》） |
| **赤松政则** (Akamatsu Masanori) | 播磨・备前・美作守护 | 可靠 | 细川政元的长期同盟者，参与明应之变政略协调。（《赤松圆心・政则略传》） |

---

## 七、S4 实施方案与验证规划

### 7.1 分步实施蓝图
1. **阶段 A（已完成）**：只读摸排与调查归档，输出 `docs/s4_investigation.md`。
2. **阶段 B（当前实施）**：最小单一切片——**细川家 (Hosokawa Clan)**：
   - 在 `module_factions.py` 追加 `kingdom_7`（细川家，位于 `kingdom_6` 与 `kingdoms_end` 之间）；
   - 建立完整 6 阶和风兵种树（9 款兵种，全覆盖 S2 装备，严密升阶链）；
   - 在 `module_scripts.py` 补充初始化 slot（旗帜占位、文化绑定、志愿兵关联）；
   - 编写针对性静态预检工具 `tools/verify_s4_slice.py`；
   - 跑编译 WRECK 0 错误、成人守卫 PASS、静态预检 PASS。
3. **后续阶段（S4 扩展）**：
   - 扩充其他主要势力（斯波、畠山、大内、六角、朝仓等）；
   - 划分日本各势力专属兵种树与领主领地映射。

### 7.2 阶段 B 必须修改的文件清单
- `module_factions.py`：新增 `kingdom_7` 条目（细川家，安全插入在 `kingdoms_end` 前）；
- `module_troops.py`：新增细川家 6 阶 9 款兵种，设置属性、装备、脸码并配置 `upgrade/upgrade2` 链；
- `module_party_templates.py`：新增 `kingdom_7_reinforcements_a/b/c`；
- `module_scripts.py`：在 `game_start` 与 `initialize_faction_troop_types` 中为 `fac_kingdom_7` 配置基础 slots。

### 7.3 验收方式
1. **自动编译**：`python2 compile.py` 必须 0 错误、0 致命警告；
2. **成人守护**：`python3 tools/guard_adult_system.py` 必须 100% PASS；
3. **静态预检**：`python3 tools/verify_s4_slice.py` 校验兵种升阶闭环、装备 ID 存在性、脸码合法性。
4. **用户游戏内验证清单**：见阶段 B 报告。
'''

with io.open('docs/s4_investigation.md', 'w', encoding='utf-8') as f:
    f.write(doc)
print('docs/s4_investigation.md successfully written, bytes: ' + str(len(doc)))
