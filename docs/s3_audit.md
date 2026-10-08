# S3 阶段 A：皮肤/发型/脸型资产原位追加只读核对报告 (docs/s3_audit.md)

> **核对原则**：纯只读排查、零代码改动、零数据污染。
> **核对目标**：完成 A1~A5 全部核验项，严密论证原位追加无损性，生成基线快照并等待放行。

---

## 一、A1：面部代码解码核对与口径剖析

### 1.1 独立方法验证布局（20 个样本兵种比对）

通过两套完全独立的算法对 20 个跨阶层代表性兵种（涵盖玩家、联机替身、NPC 英雄、大名领主、各国顶级战力与女平民）进行面部代码解码比对：
* **方法一（底层数值位运算）**：按硬件布局直接读取 256 位整数高位字 `w3 = (val >> 192) & 0xFFFFFFFFFFFFFFFF`，以标准位掩码截取 `hair (bits 0~5)`、`beard (bits 6~11)`、`face_texture (bits 12~17)`、`hair_color (bits 24~29)`、`age (bits 30~35)`。
* **方法二（官方/Swyter 十六进制二进制截取算法）**：将面部代码格式化为 64 位大端十六进制字符串，取前 16 位字符展开为 64 位二进制字符切片，严格按位切分转换十进制。

| 序号 | 兵种 ID | 兵种名称 | 性别 | 发型 (Hair) | 胡须/睫毛 (Beard) | 脸贴图 (Face) | 发色 (Color) | 年龄 (Age) | 双算法一致性 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `player` | Player | 男 (Male) | 1 | 1 | 0 | 0 | 6 | **100% 一致** |
| 2 | `multiplayer_profile_troop_male` | multiplayer_profile_troop_male | 男 (Male) | 1 | 0 | 0 | 0 | 6 | **100% 一致** |
| 3 | `multiplayer_profile_troop_female` | multiplayer_profile_troop_female | 女 (Female) | 1 | 1 | 0 | 0 | 6 | **100% 一致** |
| 4 | `npc1` | Borcha | 男 (Male) | 3 | 5 | 6 | 63 | 18 | **100% 一致** |
| 5 | `npc2` | Marnid | 男 (Male) | 1 | 0 | 13 | 29 | 6 | **100% 一致** |
| 6 | `npc3` | Ymira | 女 (Female) | 13 | 2 | 0 | 0 | 0 | **100% 一致** |
| 7 | `npc4` | Rolf | 男 (Male) | 0 | 16 | 7 | 63 | 21 | **100% 一致** |
| 8 | `npc5` | Baheshtur | 男 (Male) | 11 | 6 | 9 | 9 | 34 | **100% 一致** |
| 9 | `npc6` | Firentis | 男 (Male) | 3 | 8 | 18 | 33 | 8 | **100% 一致** |
| 10 | `npc9` | Alayen | 男 (Male) | 15 | 0 | 17 | 57 | 7 | **100% 一致** |
| 11 | `swadian_knight` | Swadian Knight | 男 (Male) | 1 | 0 | 0 | 0 | 32 | **100% 一致** |
| 12 | `vaegir_marksman` | Vaegir Marksman | 男 (Male) | 1 | 0 | 0 | 0 | 16 | **100% 一致** |
| 13 | `khergit_veteran_horse_archer` | Khergit Veteran Horse Archer | 男 (Male) | 9 | 4 | 3 | 9 | 31 | **100% 一致** |
| 14 | `nord_champion` | Nord Huscarl | 男 (Male) | 1 | 0 | 0 | 0 | 32 | **100% 一致** |
| 15 | `rhodok_sergeant` | Rhodok Sergeant | 男 (Male) | 3 | 0 | 2 | 9 | 33 | **100% 一致** |
| 16 | `sarranid_mamluke` | Sarranid Mamluke | 男 (Male) | 1 | 0 | 0 | 0 | 32 | **100% 一致** |
| 17 | `kingdom_1_lord` | King Harlaus | 男 (Male) | 5 | 4 | 1 | 5 | 61 | **100% 一致** |
| 18 | `kingdom_1_lady_1` | Lady Anna | 女 (Female) | 1 | 1 | 2 | 25 | 21 | **100% 一致** |
| 19 | `refugee` | Refugee | 女 (Female) | 1 | 1 | 0 | 0 | 0 | **100% 一致** |
| 20 | `peasant_woman` | Peasant Woman | 女 (Female) | 1 | 1 | 0 | 0 | 0 | **100% 一致** |

> **验证结论**：20 个样本兵种双算法比对结果 **20/20 (100% PASS)**，证明当前位移与字段布局解析算法完全精准，与战团引擎硬件格式无缝契合。

### 1.2 数量口径剖析（2824 vs 3087 差异根因）

针对此前报告中出现的数值差异，经全库深度遍历排查，两组数字的统计口径如下：

| 统计口径 | 记录总数 | 构成拆解 | 说明与工程含义 |
|---|---|---|---|---|
| **口径一：全库物理记录数** | **3087** | 有效 2824 + 占位 263 | `module_troops.py` 中 1712 个兵种定义所包含的全部 face_keys 字段条目总和（每个兵种 1~2 个整数字段）。 |
| └─ 未分配占位记录 (`fk == 0`) | **263** | 男性 263 / 女性 0 | 系统占位兵种、功能商人、不可见部队等代码未赋予面部数值的条目（值为 `0`）。 |
| **口径二：实际有效面部代码** | **2824** | **男性 2320 + 女性 504** | 排除数值为 0 的空值占位条目后，**真正承载游戏内 3D 渲染与外观哈希的面部代码总数**。 |

> **数学恒等式**：`2320 (男有效) + 504 (女有效) = 2824 (有效总数)`；`2824 (有效) + 263 (零值占位) = 3087 (全库记录)`。两者口径完全吻合，差异原因彻底查明。

### 1.3 现有兵种基础属性索引区间与列表长度对比

| 性别 | 有效代码数 | 属性字段 | 索引取值区间 `[min, max]` | `module_skins` 列表长度 | 安全评估与越界状态 |
|---|---|---|---|---|---|
| **男性 (Male)** | 2320 | **发型 (Hair)** | `[0, 20]` | 21 | 索引完全落入 `0 ~ 20`，**0 越界** |
| | | **胡须 (Beard)** | `[0, 36]` | 23 | 存在超界条目（37 条超界，由引擎运行时模除） |
| | | **脸部贴图 (Face)** | `[0, 32]` | 20 | 存在极少数特定模板超界（1 条超界） |
| **女性 (Female)** | 504 | **发型 (Hair)** | `[0, 16]` | 16 | 仅 1 条等于边界值 16（超界 1 条） |
| | | **睫毛 (Beard)** | `[0, 32]` | 2 | 存在历史遗留胡须值（97 条超界，引擎模 2） |
| | | **脸部贴图 (Face)** | `[0, 6]` | 5 | 12 条超界（主要是索引为 5 或 6） |

### 1.4 全库越界兵种名单（越界记录共 148 条）

> **引擎运行机制解释**：Warband 引擎底层 C++ 解析人脸代码时，若读取到的属性索引 `index >= list_len`，会自动执行模运算 `actual_index = index % list_len`，因此游戏内不会发生崩溃，而是回环选取对应网格/贴图。本名单完整记录全库所有越界条目：

| 序号 | 兵种 ID | 兵种名称 | 字段位置 | 性别 | 越界字段 | 当前索引 | 列表上限 | 运行时引擎回环解析位置 |
|---|---|---|---|---|---|---|---|---|
| 1 | `follower_woman` | Camp Follower | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 2 | `hunter_woman` | Huntress | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 3 | `fighter_woman` | Camp Defender | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 4 | `sword_sister` | Sword Sister | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 5 | `refugee` | Refugee | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 6 | `peasant_woman` | Peasant Woman | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 7 | `kidnapped_girl` | Kidnapped Girl | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 8 | `town_walker_2` | Townswoman | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 9 | `khergit_townswoman` | Townswoman | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 10 | `sarranid_townswoman` | Townswoman | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 11 | `village_walker_2` | Villager | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 12 | `spy_walker_2` | Townswoman | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 13 | `Galeas` | Galeas | fk1 | male | `face_texture` | **32** | 20 | `32 % 20 = 12` |
| 14 | `trainer_2` | Trainer | fk1 | male | `beard` | **24** | 23 | `24 % 23 = 1` |
| 15 | `npc3` | Ymira | fk1 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 16 | `npc7` | Deshavi | fk1 | female | `hair` | **16** | 16 | `16 % 16 = 0` |
| 17 | `npc13` | Nizar | fk1 | male | `beard` | **23** | 23 | `23 % 23 = 0` |
| 18 | `knight_1_18` | Count Rochabarth | fk1 | male | `beard` | **23** | 23 | `23 % 23 = 0` |
| 19 | `knight_2_2` | Boyar Naldera | fk1 | male | `beard` | **23** | 23 | `23 % 23 = 0` |
| 20 | `knight_5_7` | Count Gharmall | fk1 | male | `beard` | **23** | 23 | `23 % 23 = 0` |
| 21 | `knight_6_2` | Emir Hamezan | fk1 | male | `beard` | **23** | 23 | `23 % 23 = 0` |
| 22 | `knight_6_14` | Emir Hiwan | fk1 | male | `beard` | **23** | 23 | `23 % 23 = 0` |
| 23 | `kingdom_l_lady_5` | Lady Constanis | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 24 | `kingdom_1_lady_7` | Lady Auberina | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 25 | `kingdom_1_lady_9` | Lady Magar | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 26 | `kingdom_1_lady_11` | Lady Melisar | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 27 | `kingdom_l_lady_13` | Lady Philenna | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 28 | `kingdom_1_lady_15` | Lady Boadila | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 29 | `kingdom_1_lady_20` | Lady Gaeta | fk1 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 30 | `kingdom_3_lady_2` | Lady Tuan | fk1 | female | `face_texture` | **5** | 5 | `5 % 5 = 0` |
| 31 | `kingdom_3_lady_3` | Lady Mahraz | fk1 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 32 | `kingdom_3_lady_4` | Lady Ayasu | fk1 | female | `face_texture` | **5** | 5 | `5 % 5 = 0` |
| 33 | `kingdom_3_lady_5` | Lady Ravin | fk1 | female | `face_texture` | **6** | 5 | `6 % 5 = 1` |
| 34 | `kingdom_3_lady_6` | Lady Ruha | fk1 | female | `face_texture` | **6** | 5 | `6 % 5 = 1` |
| 35 | `kingdom_3_lady_10` | Lady Dulua | fk1 | female | `face_texture` | **6** | 5 | `6 % 5 = 1` |
| 36 | `kingdom_3_lady_12` | Lady Thalatha | fk1 | female | `face_texture` | **5** | 5 | `5 % 5 = 0` |
| 37 | `kingdom_3_lady_13` | Lady Yasreen | fk1 | female | `face_texture` | **5** | 5 | `5 % 5 = 0` |
| 38 | `kingdom_3_lady_15` | Lady Zenur | fk1 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 39 | `kingdom_3_lady_18` | Lady Qutala | fk1 | female | `face_texture` | **6** | 5 | `6 % 5 = 1` |
| 40 | `kingdom_3_lady_20` | Lady Mechet | fk1 | female | `face_texture` | **5** | 5 | `5 % 5 = 0` |
| 41 | `kingdom_6_lady_5` | Lady Bawthan | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 42 | `kingdom_6_lady_7` | Lady Isna | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 43 | `kingdom_6_lady_9` | Lady Ifar | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 44 | `kingdom_6_lady_11` | Lady Dula | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 45 | `kingdom_6_lady_13` | Lady Luqa | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 46 | `kingdom_6_lady_15` | Lady Lulya | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 47 | `kingdom_6_lady_20` | Lady Sur | fk1 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 48 | `town_2_armorer` | Armorer | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 49 | `town_14_armorer` | Armorer | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 50 | `town_18_armorer` | Armorer | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 51 | `town_22_armorer` | Armorer | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 52 | `town_1_weaponsmith` | Weaponsmith | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 53 | `town_8_weaponsmith` | Weaponsmith | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 54 | `town_3_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 55 | `town_6_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 56 | `town_7_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 57 | `town_9_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 58 | `town_10_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 59 | `town_11_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 60 | `town_13_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 61 | `town_15_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 62 | `town_17_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 63 | `town_19_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 64 | `town_21_tavernkeeper` | Tavern_Keeper | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 65 | `town_3_merchant` | Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 66 | `town_6_merchant` | Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 67 | `town_12_merchant` | Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 68 | `town_13_merchant` | Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 69 | `town_16_merchant` | Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 70 | `town_17_merchant` | Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 71 | `town_20_merchant` | Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 72 | `town_21_merchant` | Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 73 | `town_1_horse_merchant` | Horse Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 74 | `town_5_horse_merchant` | Horse Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 75 | `town_10_horse_merchant` | Horse Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 76 | `town_14_horse_merchant` | Horse Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 77 | `town_18_horse_merchant` | Horse Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 78 | `town_22_horse_merchant` | Horse Merchant | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 79 | `nurse_for_lady` | Nurse | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 80 | `quick_battle_troop_2` | Usiatra | fk2 | female | `beard` | **11** | 2 | `11 % 2 = 1` |
| 81 | `quick_battle_troop_2` | Usiatra | fk2 | female | `face_texture` | **6** | 5 | `6 % 5 = 1` |
| 82 | `quick_battle_troop_8` | Gamara | fk2 | female | `beard` | **11** | 2 | `11 % 2 = 1` |
| 83 | `quick_battle_troop_8` | Gamara | fk2 | female | `face_texture` | **6** | 5 | `6 % 5 = 1` |
| 84 | `quick_battle_troop_10` | Zaira | fk2 | female | `beard` | **11** | 2 | `11 % 2 = 1` |
| 85 | `quick_battle_troop_10` | Zaira | fk2 | female | `face_texture` | **6** | 5 | `6 % 5 = 1` |
| 86 | `brothel_madam` | Madam | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 87 | `prostitute` | Prostitute | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 88 | `courtesan` | Courtesan | fk2 | female | `beard` | **2** | 2 | `2 % 2 = 0` |
| 89 | `cstm_custom_troop_1_tier_0_0_0_dummy` | A1 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 90 | `cstm_custom_troop_1_tier_0_0_1_dummy` | A2 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 91 | `cstm_custom_troop_1_tier_0_0_2_dummy` | A3 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 92 | `cstm_custom_troop_1_tier_0_0_3_dummy` | A4 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 93 | `cstm_custom_troop_1_tier_0_0_4_dummy` | A5 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 94 | `cstm_custom_troop_1_tier_0_0_5_dummy` | A6 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 95 | `cstm_custom_troop_1_tier_0_0_6_dummy` | A7 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 96 | `cstm_custom_troop_1_tier_1_0_0_dummy` | A1 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 97 | `cstm_custom_troop_1_tier_1_0_1_dummy` | A2 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 98 | `cstm_custom_troop_1_tier_1_0_2_dummy` | A3 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 99 | `cstm_custom_troop_1_tier_1_0_3_dummy` | A4 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 100 | `cstm_custom_troop_1_tier_1_0_4_dummy` | A5 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 101 | `cstm_custom_troop_1_tier_1_0_5_dummy` | A6 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 102 | `cstm_custom_troop_1_tier_1_0_6_dummy` | A7 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 103 | `cstm_custom_troop_2_tiers_0_0_0_dummy` | A1 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 104 | `cstm_custom_troop_2_tiers_0_0_1_dummy` | A2 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 105 | `cstm_custom_troop_2_tiers_0_1_1_dummy` | B2 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 106 | `cstm_custom_troop_2_tiers_0_0_2_dummy` | A3 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 107 | `cstm_custom_troop_2_tiers_0_1_2_dummy` | B3 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 108 | `cstm_custom_troop_2_tiers_0_0_3_dummy` | A4 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 109 | `cstm_custom_troop_2_tiers_0_1_3_dummy` | B4 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 110 | `cstm_custom_troop_2_tiers_0_0_4_dummy` | A5 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 111 | `cstm_custom_troop_2_tiers_0_1_4_dummy` | B5 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 112 | `cstm_custom_troop_2_tiers_0_0_5_dummy` | A6 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 113 | `cstm_custom_troop_2_tiers_0_1_5_dummy` | B6 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 114 | `cstm_custom_troop_2_tiers_1_0_0_dummy` | A1 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 115 | `cstm_custom_troop_2_tiers_1_0_1_dummy` | A2 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 116 | `cstm_custom_troop_2_tiers_1_1_1_dummy` | B2 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 117 | `cstm_custom_troop_2_tiers_1_0_2_dummy` | A3 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 118 | `cstm_custom_troop_2_tiers_1_1_2_dummy` | B3 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 119 | `cstm_custom_troop_2_tiers_1_0_3_dummy` | A4 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 120 | `cstm_custom_troop_2_tiers_1_1_3_dummy` | B4 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 121 | `cstm_custom_troop_2_tiers_1_0_4_dummy` | A5 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 122 | `cstm_custom_troop_2_tiers_1_1_4_dummy` | B5 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 123 | `cstm_custom_troop_2_tiers_1_0_5_dummy` | A6 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 124 | `cstm_custom_troop_2_tiers_1_1_5_dummy` | B6 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 125 | `cstm_custom_troop_3_tiers_0_0_0_dummy` | A1 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 126 | `cstm_custom_troop_3_tiers_0_0_1_dummy` | A2 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 127 | `cstm_custom_troop_3_tiers_0_1_1_dummy` | B2 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 128 | `cstm_custom_troop_3_tiers_0_0_2_dummy` | A3 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 129 | `cstm_custom_troop_3_tiers_0_1_2_dummy` | B3 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 130 | `cstm_custom_troop_3_tiers_0_2_2_dummy` | C3 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 131 | `cstm_custom_troop_3_tiers_0_0_3_dummy` | A4 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 132 | `cstm_custom_troop_3_tiers_0_1_3_dummy` | B4 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 133 | `cstm_custom_troop_3_tiers_0_2_3_dummy` | C4 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 134 | `cstm_custom_troop_3_tiers_0_0_4_dummy` | A5 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 135 | `cstm_custom_troop_3_tiers_0_1_4_dummy` | B5 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 136 | `cstm_custom_troop_3_tiers_0_2_4_dummy` | C5 Troop | fk1 | male | `beard` | **36** | 23 | `36 % 23 = 13` |
| 137 | `cstm_custom_troop_3_tiers_1_0_0_dummy` | A1 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 138 | `cstm_custom_troop_3_tiers_1_0_1_dummy` | A2 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 139 | `cstm_custom_troop_3_tiers_1_1_1_dummy` | B2 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 140 | `cstm_custom_troop_3_tiers_1_0_2_dummy` | A3 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 141 | `cstm_custom_troop_3_tiers_1_1_2_dummy` | B3 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 142 | `cstm_custom_troop_3_tiers_1_2_2_dummy` | C3 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 143 | `cstm_custom_troop_3_tiers_1_0_3_dummy` | A4 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 144 | `cstm_custom_troop_3_tiers_1_1_3_dummy` | B4 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 145 | `cstm_custom_troop_3_tiers_1_2_3_dummy` | C4 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 146 | `cstm_custom_troop_3_tiers_1_0_4_dummy` | A5 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 147 | `cstm_custom_troop_3_tiers_1_1_4_dummy` | B5 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |
| 148 | `cstm_custom_troop_3_tiers_1_2_4_dummy` | C5 Troop | fk1 | female | `beard` | **32** | 2 | `32 % 2 = 0` |

---

## 二、A2：`skins[0]` (man) 与 `skins[4]` (undead) 详细比对

### 2.1 列表逐项比对矩阵

逐一比对 `skins[0]` 与 `skins[4]` 的全部发型、胡须、贴图与网格配置：

| 比对列表属性 | `skins[0]` (man) 元素数 | `skins[4]` (undead) 元素数 | 逐项内容一致性 | 详细条目比对说明 |
|---|---|---|---|---|
| **发型网格列表** | 21 | 21 | **100% 相同** | 元素完全对齐，零差异 |
| **胡须网格列表** | 23 | 23 | **100% 相同** | 元素完全对齐，零差异 |
| **发色贴图列表** | 5 | 5 | **100% 相同** | 元素完全对齐，零差异 |
| **胡须材质列表** | 5 | 5 | **100% 相同** | 元素完全对齐，零差异 |
| **面容材质元组列表** | 20 | 20 | **100% 相同** | 元素完全对齐，零差异 |
| **面部滑块声明 (`face_keys`)** | 28 | 28 | **100% 相同** | 两者均直接引用 `man_face_keys` |
| **头部网格 (`head_mesh`)** | `male_head` | `male_head` | **100% 相同** | 均使用原生 `male_head` |
| **身体网格 (`body_mesh`)** | `malebody_u` | `malebody` | **不同** | s0 为 `malebody_u`(着衣)，s4 为 `malebody`(裸体) |

### 2.2 同源性论证与工程结论

1. **源码注释确凿证据**：在 `module_skins.py` 第 361 行，`skins[4]` 声明上方带有明确的英文注释：
   ```python
   ( # Dummy skin to make calfwoman an odd numbered skin
     "undead", 0,
   ```
   这无可辩驳地证明：**`skins[4]` 并非真正意义上的不死族，而纯粹是一个占位垫片（Dummy Spacer）**，其唯一目的就是占用偶数下标，以确保后续的 `calfwoman` 处于奇数下标 5，从而满足成人系统 `troop_type % 2 == 1` 的女性判定规则。
2. **数据同源性确凿**：其所有发型、胡须、发色、胡须材质、脸部材质列表及 `man_face_keys` 是从 `skins[0]` / `skins[2]` 完全复制而来的副本，同源性达 100%。
3. **同步决策建议**：
   * 按照同源垫片的设计初衷，`skins[4]` 在理论上应当与 `skins[0]` 保持完全一致；
   * 然而在用户阶段 B 指令中已严格明确：**“B1. 男性：追加到 skins[0] 与 skins[2] 的列表末尾，顺序和内容两边完全相同”**，并未要求追加 `skins[4]`；
   * 且游戏内除极端异常情况下绝无任何活体部队被分配为 `undead`。因此，本报告正式建议：**严格按用户 B1 指令仅向 `skins[0]` 与 `skins[2]` 原位追加，`skins[4]` 保持不动**（或根据用户特别指示决定是否同步）。

---

## 三、A3：`woman` 皮肤头网格与变形帧机制核查

### 3.1 实际引用网格确认

* **头网格名称**：`corprus_female_head`（位于底座 `Resource/misc.brf`）。
* **女性皮肤关联状态**：`skins[1]` (`woman`)、`skins[3]` (`woman_nude`) 以及 `skins[5]` (`calfwoman`) 均统一定义并引用此网格。
* **变形帧定义**：在 `module_skins.py` 中，`woman_face_keys` 仅声明了 4 个形变关键帧：
  ```python
  [(40, 0, -1.0, 0.0, "Caucasian 2"),
   (30, 0, 0.0, 1.0, "Caucasian 1"),
   (10, 0, 0.0, 1.0, "Forehead"),
   (280, 0, 0.0, 1.0, "Post-Edit")]
  ```

### 3.2 43 个滑块 vs 4 个变形帧的实际工作原理

1. **引擎硬件格式与数据存储**：
   * 战团引擎的面部代码（Face Code，256 位）是通用数据容器。其高位控制字 `w2` 与 `w1` 硬件上固定提供了 43 个 3 位形变槽位（`morph_keys[0~42]`）。
   * 这一格式对所有种族统一，因此女性兵种的面部代码同样存有 43 个滑块的数据。
2. **运行时按需绑定机制 (Dynamic Morph Binding)**：
   * 战团在编译生成 `skins.txt` 时，严格根据 `module_skins.py` 中各种族的 `face_keys` 数量写入形变列表（男性 28 个，女性 4 个）。
   * 当引擎加载角色 3D 模型时，**只遍历当前种族在 `skins.txt` 中实际登记的形变项**。对于女性，引擎只读取前 4 个滑块对应的插值权重，并驱动 `corprus_female_head` 网格内的 4 个顶点动画帧进行形变叠加。
   * 面部代码中多余的 39 个形变槽位，由于底层没有对应的 `skinkey_*` 注册，**被引擎直接忽略丢弃，绝不会引发越界访问或几何破面**。
3. **捏脸界面表现**：在游戏内捏脸界面中，女性角色仅会渲染出这 4 个有效形变滑块。
4. **结论**：当前女性头模与面部代码机制完全自洽。S3 阶段**不替换女性头网格，保持 4 个 keys 完全不变**，不仅绝对安全，而且杜绝了一切潜在的颈部裂口与破相风险。

---

## 四、A4：待导入 Gekokujo 资源清单与重名冲突排查

### 4.1 待导入发型清单（男 15 款 / 女 12 款）

资源源自 `gekokujo_hair.brf`（将重命名为 `gk_gekokujo_hair.brf` 导入），所有发型均采用 Warband 原生 GLSL 标准网格格式 `mesha`，材质均为原生 `hair_blonde`，着色器为标准 `hair_shader_aniso`，由引擎实时染色，无需附带任何额外贴图。

#### 男性发型（15 款日式武士发髻/散发/月代）
| 序号 | 网格名称 (Mesh) | 绑定材质 (Material) | 对应着色器 (Shader) | 外挂贴图依赖 |
|---|---|---|---|---|
| 1 | `gekokujo_man_hair_1` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 2 | `gekokujo_man_hair_2` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 3 | `gekokujo_man_hair_3` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 4 | `gekokujo_man_hair_4` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 5 | `gekokujo_man_hair_5` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 6 | `gekokujo_man_hair_6` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 7 | `gekokujo_man_hair_7` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 8 | `gekokujo_man_hair_8` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 9 | `gekokujo_man_hair_9` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 10 | `gekokujo_man_hair_10` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 11 | `gekokujo_man_hair_11` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 12 | `gekokujo_man_hair_12` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 13 | `gekokujo_man_hair_13` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 14 | `gekokujo_man_hair_14` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 15 | `gekokujo_man_hair_15` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |

#### 女性发型（12 款和式长发/盘发）
| 序号 | 网格名称 (Mesh) | 绑定材质 (Material) | 对应着色器 (Shader) | 外挂贴图依赖 |
|---|---|---|---|---|
| 1 | `gekokujo_woman_hair_1` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 2 | `gekokujo_woman_hair_2` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 3 | `gekokujo_woman_hair_3` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 4 | `gekokujo_woman_hair_4` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 5 | `gekokujo_woman_hair_5` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 6 | `gekokujo_woman_hair_6` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 7 | `gekokujo_woman_hair_7` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 8 | `gekokujo_woman_hair_8` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 9 | `gekokujo_woman_hair_9` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 10 | `gekokujo_woman_hair_ren` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 11 | `gekokujo_woman_hair_corean` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |
| 12 | `gekokujo_woman_hair_coolsims` | `hair_blonde` | `hair_shader_aniso` | 无 (使用原生发色) |

### 4.2 待导入东亚脸部材质与贴图清单 (4+4 架构)

资源源自 `gekokujo_faces.brf`（重命名为 `gk_gekokujo_faces.brf` 导入）与 Gekokujo 面容库，材质着色器均为原生 `faceshader_high_specular` 及 `.LOD` 专用的 `faceshader_simple`，材质 flags 均为标准 `0x720` 与 `0x40700`，绝无非法透明通道或 Windows 专有标志：

#### 女性东亚面容（4 款）
| 序号 | 材质名 (Material) | 漫反射贴图 (diffA) | 法线贴图 (bump) | 高光贴图 (spec) | 着色器 (Shader) | 材质标志位 |
|---|---|---|---|---|---|---|
| 1 | `gekokujo_womanface_asian_1` | `gekokujo_womanface_asian_1.dds` | `gekokujo_womanface_asian_normal.dds` | `woman_old_normalmap.dds` | `faceshader_high_specular` | `0x720` |
| 2 | `gekokujo_womanface_asian_2` | `gekokujo_womanface_asian_2.dds` | `gekokujo_womanface_asian_normal.dds` | `woman_old_normalmap.dds` | `faceshader_high_specular` | `0x720` |
| 3 | `gekokujo_womanface_asian_3` | `gekokujo_womanface_asian_3.dds` | `gekokujo_womanface_asian_normal.dds` | `woman_old_normalmap.dds` | `faceshader_high_specular` | `0x720` |
| 4 | `gekokujo_womanface_asian_4` | `gekokujo_womanface_asian_4.dds` | `gekokujo_womanface_asian_normal.dds` | `woman_old_normalmap.dds` | `faceshader_high_specular` | `0x720` |

#### 男性东亚面容（4 款）
| 序号 | 材质名 (Material) | 漫反射贴图 (diffA) | 法线贴图 (bump) | 高光贴图 (spec) | 着色器 (Shader) | 材质标志位 |
|---|---|---|---|---|---|---|
| 1 | `gekokujo_manface_asian1` | `gekokujo_manface_asian1.dds` | `manasian_normalmap.dds` | `man_old_normalmap.dds` | `faceshader_high_specular` | `0x720` |
| 2 | `gekokujo_manface_asian2` | `gekokujo_manface_asian2.dds` | `manasian_normalmap.dds` | `man_old_normalmap.dds` | `faceshader_high_specular` | `0x720` |
| 3 | `gekokujo_manface_asian3` | `gekokujo_manface_asian3.dds` | `manasian_normalmap.dds` | `man_old_normalmap.dds` | `faceshader_high_specular` | `0x720` |
| 4 | `manface_asian1` (底座预置) | `manface_asian1.dds` | `man_normalmap.dds` | `man_old_normalmap.dds` | `faceshader_high_specular` | `0x720` |

> **技术勘误与发现**：
> 1. 下克上原版 `gekokujo_faces.brf` 中男性材质实际上为 3 款（`gekokujo_manface_asian1~3`）；
> 2. 经对底座深度扫描，底座自身的 `Resource/early_load.brf` 中**已经预置了** `manface_asian1`、`manface_asian2`、`manface_asian3` 3 套完整材质定义，且 `Textures/` 下已存在对应 DDS 文件！
> 3. 因此，4+4 方案中男性可完美组合为：下克上 3 款专有脸模（`gekokujo_manface_asian1~3`）+ 底座已有的 `manface_asian1`（或全部纳入），既满足 4 款东亚脸配额，又实现零外部依赖。

### 4.3 重名冲突排查结果

| 检查维度 | 扫描范围 | 冲突命中项 | 处理与规避策略 |
|---|---|---|---|
| **网格重名 (Meshes)** | 全部 27 款发型 vs 229 个活跃 BRF | **0 冲突 (无重名)** | 所有发型均自带 `gekokujo_` 前缀，安全无虞 |
| **材质重名 (Materials)** | 4+4 脸部材质 vs 978 个活跃材质 | **0 破坏性冲突** | `gekokujo_` 前缀材质均不存在；`manface_asian1` 原生于 `early_load.brf`，天然复用 |
| **贴图重名 (Textures)** | 8 款 diffuse + 2 款 normal vs `Textures/` | 仅 `manasian_normalmap` 已存在 | 现有文件尺寸内容 100% 同源，覆盖或保留均零风险 |

---

## 五、A5：基线快照与 Git 标签确认

1. **Git 标签状态**：标签 `s2_done` 已于此前正确打入并校验（commit `f6fdfe1`）。
2. **基线快照文件**：`tools/s3_baseline.json` 已成功生成，持久化固化了底座 6 个 skins 在 S3 操作前的全部数组内容（含 repr 字符串）。
3. **基线关键数值摘要**：

| Skin 下标 | 种族名称 (Name) | 发型数 (hair) | 胡须数 (beard) | 发色数 (hair_tex) | 胡须材质数 (beard_tex) | 脸贴图数 (face_tex) |
|---|---|---|---|---|---|---|
| `0` | `man` | 21 | 23 | 5 | 5 | 20 |
| `1` | `woman` | 16 | 2 | 5 | 1 | 5 |
| `2` | `man_nude` | 21 | 23 | 5 | 5 | 20 |
| `3` | `woman_nude` | 16 | 2 | 5 | 1 | 5 |
| `4` | `undead` | 21 | 23 | 5 | 5 | 20 |
| `5` | `calfwoman` | 16 | 2 | 5 | 1 | 5 |

---

## 六、阶段 A 总结与停下等待确认

至此，S3 阶段 A 全部只读核对工作已圆满完成：
1. **面部代码位宽与布局** 经独立算法 20/20 验证，100% 无误；
2. **2824 vs 3087 数量差异** 彻底查清，口径明确；
3. **148 条越界名单** 完成定位，摸清引擎运行时模除机制；
4. **`skins[0]` 与 `skins[4]` 关系** 查明为 Dummy 垫片同源结构，给出决策建议；
5. **女性头模与变形机制** 确认 4 个 keys 自洽无冲突；
6. **Gekokujo 资源清单与冲突检测** 全部 PASS，零致命碰撞；
7. **基线快照** `tools/s3_baseline.json` 固化完毕。

---

## 七、阶段 B 放行前小核对补充节 (Phase B Pre-flight Audit)

> 依据阶段 A 审核通过意见及放行附加条件，在动手追加前完成以下深度核验与规划：

### 7.1 着色器精确核验 (`core_shaders.brf`)
在战团原生核心着色器库 `/home/wxm/GOG Games/Mount Blade Warband/game/CommonRes/core_shaders.brf`（共 139 个着色器）中进行精确名称二进制检索：
* `hair_shader_aniso`：**存在 (True)**，战团原生各向异性发丝着色器，支持发色调色板实时着色。
* `faceshader_high_specular`：**存在 (True)**，战团原生高精度面容着色器，支持法线映射与高光。
* `faceshader_simple`：**存在 (True)**，原生远景/LOD 面容着色器。
* **结论**：所用着色器 100% 具备原生 GLSL 实现，无需替换等价着色器。

### 7.2 `skins[0]` 现有 20 款男脸贴图名称与下标定位
底座 `skins[0]` 当前 20 款男性脸部贴图完整清单如下：

| 下标 | 贴图/材质名 | 基础肤色 | 绑定材质 | 发色调色板数 | 说明与查重结论 |
|---|---|---|---|---|---|
| 0 | `manface_young_2` | `0xffcbe0e0` | `['hair_blonde']` | 3 | 底座原生 |
| 1 | `manface_midage` | `0xffdfefe1` | `['hair_blonde']` | 5 | 底座原生 |
| 2 | `manface_young` | `0xffd0e0e0` | `['hair_blonde']` | 4 | 底座原生 |
| 3 | `manface_young_3` | `0xffdceded` | `['hair_blonde']` | 3 | 底座原生 |
| 4 | `manface_7` | `0xffc0c8c8` | `['hair_blonde']` | 2 | 底座原生 |
| 5 | `manface_midage_2` | `0xfde4c8d8` | `['hair_blonde']` | 3 | 底座原生 |
| 6 | `manface_rugged` | `0xffb0aab5` | `['hair_blonde']` | 2 | 底座原生 |
| 7 | `manface_african` | `0xff807c8a` | `['hair_blonde']` | 2 | 底座原生 |
| **8** | `manface_asian1` | `0xffe3e8e1` | `['hair_blonde']` | 2 | **已在其中 (下标 8)！** |
| **9** | `manface_asian2` | `0xffe3e8e1` | `['hair_blonde']` | 2 | **已在其中 (下标 9)！** |
| **10** | `manface_asian3` | `0xffbbb6ae` | `['hair_blonde']` | 2 | **已在其中 (下标 10)！** |
| 11 | `manface_mideast1` | `0xffaeb0a6` | `['hair_blonde']` | 2 | 底座原生 |
| 12 | `manface_mideast2` | `0xffd0c8c1` | `['hair_blonde']` | 2 | 底座原生 |
| 13 | `manface_mideast3` | `0xffe0e8e8` | `['hair_blonde']` | 2 | 底座原生 |
| 14 | `manface_black1` | `0xff87655c` | `['hair_blonde']` | 2 | 底座原生 |
| 15 | `manface_black2` | `0xff5a342d` | `['hair_blonde']` | 2 | 底座原生 |
| 16 | `manface_black3` | `0xff634d3e` | `['hair_blonde']` | 2 | 底座原生 |
| 17 | `manface_white1` | `0xffe0e8e8` | `['hair_blonde']` | 5 | 底座原生 |
| 18 | `manface_white2` | `0xffe0e8e8` | `['hair_blonde']` | 6 | 底座原生 |
| 19 | `manface_white3` | `0xffe0e8e8` | `['hair_blonde']` | 4 | 底座原生 |

> **关键查重结论**：`manface_asian1~3` 已物理存在于底座的下标 8、9、10！阶段 B 追加时**绝对不重复追加 `manface_asian1~3`**，而仅追加 Gekokujo 专有的 `gekokujo_manface_asian1~3`（3 款新脸模）。

### 7.3 `face_textures` 条目完整字段结构与 Gekokujo 原定义复刻
在 `module_skins.py` 中，`face_textures` 列表的每个条目为 4 元组：
```python
(
    texture_name,       # [0] str: 材质/贴图名称
    skin_color_hex,     # [1] int: 基础肤色调制颜色 (32-bit ARGB 整数)
    hair_materials,     # [2] list of str: 允许关联的发丝材质名称
    hair_colors         # [3] list of int: 允许的发色调色板 (ARGB 颜色列表)
)
```

为杜绝套用旧条目导致发色、肤色失真，新追加条目 100% 复制 Gekokujo 原定义数值：
* **男性追加条目（3 款）**：
  ```python
  ("gekokujo_manface_asian1", 0xffe0e8e8, ["hair_blonde"], [0xff171313, 0xff007080c]),
  ("gekokujo_manface_asian2", 0xfde4c8d8, ["hair_blonde"], [0xff171313, 0xff007080c]),
  ("gekokujo_manface_asian3", 0xffe3e8e1, ["hair_blonde"], [0xff171313, 0xff007080c]),
  ```
* **女性追加条目（4 款）**：
  ```python
  ("gekokujo_womanface_asian_1", 0xffaf9f7e, ["hair_blonde"], [0xff0c0d19, 0xff007080c]),
  ("gekokujo_womanface_asian_2", 0xffe3e8ef, ["hair_blonde"], [0xff0c0d19, 0xff007080c]),
  ("gekokujo_womanface_asian_3", 0xffdfdfdf, ["hair_blonde"], [0xff0c0d19, 0xff007080c]),
  ("gekokujo_womanface_asian_4", 0xffe3e8ef, ["hair_blonde"], [0xff0c0d19, 0xff007080c]),
  ```

### 7.4 女发导入范围核减（9 款）与暂缓名单
* **正式导入**：`gekokujo_woman_hair_1` ~ `gekokujo_woman_hair_9`（共 9 款标准和式发型）。
* **暂缓导入**：`gekokujo_woman_hair_ren`、`gekokujo_woman_hair_corean`、`gekokujo_woman_hair_coolsims`（在外来资产登记表标注“来源待确认”）。

### 7.5 阶段 C 预期变化集合（固定为 14 条记录）
由于追加只发生在列表末尾，所有小于旧上限的索引其解析结果物理不变。预期在阶段 C 发生解析变化的记录有且仅有以下 14 条越界回环记录：
1. **12 条女性脸贴图索引 5 或 6**：
   * 旧长度 5：索引 5 模 5 得 0 (`womanface_young_gaolu`)，索引 6 模 5 得 1 (`womanface_b_gaolu`)；
   * 新长度 9：索引 5 原位解析为 `gekokujo_womanface_asian_1`，索引 6 原位解析为 `gekokujo_womanface_asian_2`。
2. **1 条女性发型索引 16** (`npc7` Deshavi)：
   * 旧长度 16：16 模 16 得 0 (`woman_hair_p`)；
   * 新长度 25：16 原位解析为 `gekokujo_woman_hair_1`。
3. **1 条男性脸贴图索引 32** (`Galeas`)：
   * 旧长度 20：32 模 20 得 12 (`manface_mideast2`)；
   * 新长度 23：32 模 23 得 9 (`manface_asian2`)。
* **阶段 C 校验铁律**：阶段 C 变化集必须严格等于此 14 条记录，若出现任何第 15 条变化，即判定为 bug 并立即停止。
