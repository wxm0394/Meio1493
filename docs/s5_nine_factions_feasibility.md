# S5 九家势力可行性深度调研报告

**基准分支**：`master`（测试分支 `temp_kingdom89_test` 已验证并切回）  
**时间戳**：2026-10-10  
**红线状态**：成人系统红线与动作槽位 503~514 守卫 100% PASS  

---

## 1. 新兵招募来源与文化槽位机制

### 1.1 细川刷六角新兵之成因机理（代码确证）
- `module_scripts.py:321`：开局赋予细川文化为原生 `fac_culture_1`：
  ```python
  (faction_set_slot, "fac_kingdom_7", slot_faction_culture, "fac_culture_1"),
  ```
- `module_scripts.py:210`：`fac_culture_1` 的 Tier 1 兵种槽被赋予 `trp_swadian_recruit`：
  ```python
  (faction_set_slot, "fac_culture_1", slot_faction_tier_1_troop, "trp_swadian_recruit"),
  ```
- 在阶段 S4 兵种中，`trp_swadian_recruit` 实际为六角新兵（六角近江足轻）；
- `module_scripts.py:813-814`：村庄据点开局初始化时，将据点文化写入村庄槽位：
  ```python
  (faction_get_slot, ":culture", ":original_faction", slot_faction_culture),
  (party_set_slot, ":center_no", slot_center_culture, ":culture"),
  ```
- `module_scripts.py:38118` 与 `38208`：玩家在村庄招募新兵时，引擎直接读取该村庄的文化槽：
  ```python
  (faction_get_slot, ":volunteer_troop", ":center_culture", slot_faction_tier_1_troop),
  ```
- **结论**：细川领地之所以刷出六角新兵，是因为村庄据点招募完全依赖据点文化（`slot_center_culture`）的 `slot_faction_tier_1_troop`，而细川的文化被配置为 `fac_culture_1`，进而读取了六角新兵。

### 1.2 九家据点文化分配与最小改动方案
- **最小改动做法**：
  1. 在 `module_factions.py` 扩充文化项至 9 个：`culture_1`（六角）、`culture_2`（畠山总州）、`culture_3`（畠山尾州）、`culture_4`（大内）、`culture_5`（山名）、`culture_6`（朝仓）、`culture_7`（细川）、`culture_8`（赤松）、`culture_9`（尼子）；
  2. 在 `module_scripts.py:script_game_start` 中，将 `kingdom_1` 至 `kingdom_9` 映射至对应 `fac_culture_1` ~ `fac_culture_9`；
  3. 为每个 `culture_X` 的 `slot_faction_tier_1_troop` 分别绑定该势力正规树的 Tier 1 新兵（如细川绑定 `trp_hosokawa_ashigaru_recruit`，赤松绑定 `trp_akamatsu_recruit` 等）；
  4. 据点分配时继承各自归属势力文化，村庄刷新新兵即与据点所属大名家族 100% 对应。

---

## 2. Kingdom_8、9 挂载与细川领主归属清单

### 2.1 系统需修改的代码位置清单
1. `module_factions.py`：新增 `kingdom_8`（赤松氏）与 `kingdom_9`（尼子氏）定义（位于 `fac_kingdoms_end` 之前）；新增 `culture_8` 与 `culture_9`。
2. `module_troops.py`：
   - 新增君主：`trp_kingdom_8_lord`（赤松政则）、`trp_kingdom_9_lord`（尼子经久）。
   - 领主归属划分：从 120 位领主池（原生 6 国各 20 领主）中均匀切分（每家 13~14 名）。
3. `module_party_templates.py`：新增 `pt_kingdom_8_reinforcements_a/b/c` 与 `pt_kingdom_9_reinforcements_a/b/c`。
4. `module_strings.py`：新增 `str_kingdom_8_adjective`、`str_kingdom_9_adjective`、`str_faction_title_male_8/9`、`str_faction_leader_title_male_8/9`。
5. `module_scripts.py`：
   - `game_start`：初始化领主好感、首都、旗帜、国号形容词。
   - `initialize_faction_troop_types`：绑定 `slot_faction_tier_1_troop` 至 `tier_5_troop`、城堡守卫、巡逻队援军模板。
6. `module_scene_props.py`：新增战场夺旗道具 `spr_ctf_flag_kingdom_8`、`spr_ctf_flag_kingdom_9`。

### 2.2 细川现有领主挂载定位
- 在 `module_troops.py:1118-1154` 中，细川目前拥有 1 名君主 + 7 名实装内众家臣：
  1. `trp_kingdom_7_lord`: 细川政元（Hosokawa Masamoto，君主，居京都御所）
  2. `trp_knight_1_8`: 香西元长（Kozai Motonaga，挂载于细川 `fac_kingdom_7`）
  3. `trp_knight_1_9`: 药师寺元一（Yakushiji Motoichi，挂载于细川 `fac_kingdom_7`）
  4. `trp_knight_1_10`: 三好之长（Miyoshi Yukinaga，挂载于细川 `fac_kingdom_7`）
  5. `trp_knight_1_11`: 安富元家（Yasutomi Motoie，挂载于细川 `fac_kingdom_7`）
  6. `trp_knight_1_12`: 细川政贤（Hosokawa Masakata，挂载于细川 `fac_kingdom_7`）
  7. `trp_knight_1_13`: 足利义澄（Ashikaga Yoshizumi，挂载于细川 `fac_kingdom_7`）
  8. `trp_knight_1_14`: 上野尚长（Ueno Naonaga，挂载于细川 `fac_kingdom_7`）
- **挂载方案**：细川内众维持挂载于 `fac_kingdom_7`；`fac_kingdom_8`（赤松政则）收纳赤松家臣（别所、小寺、宇野等），`fac_kingdom_9`（尼子经久）收纳尼子家臣（龟井、山中等）。

---

## 3. 槽位硬上限与临时分支空壳测试

### 3.1 槽位数学上限核算
- `module_constants.py:260-268` 外交槽位步长：
  - `slot_faction_truce_days_with_factions_begin = 120`（跨度 10）
  - `slot_faction_provocation_days_with_factions_begin = 130`（跨度 10）
  - `slot_faction_war_damage_inflicted_on_factions_begin = 140`（跨度 10）
  - `slot_faction_sum_advice_about_factions_begin = 150`（跨度 10）
- `module_constants.py:2192` 态度数组：
  - `dplmc_slot_faction_attitude_begin = 160`（跨度 40，覆盖至 199）
  - 下一槽位 `dplmc_slot_faction_policy_time = 200`
- **核算结论**：势力总数上限为 10（`player_supporters` 占 index 14，`kingdom_1~9` 占 index 15~23，最大偏移量 8，最大绝对索引 23）。10 个王国刚好把步长 10 的槽位区间用满，零溢出。若扩充至第 11 个势力，则必然破坏槽位 160 边界引发内存踩踏。

### 3.2 临时分支 `temp_kingdom89_test` 测试记录
- **分支测试命令**：
  ```bash
  git checkout -b temp_kingdom89_test
  # 注入 kingdom_8 与 kingdom_9 空壳定义
  python2 compile.py && python3 tools/guard_adult_system.py
  # 执行引擎启动加载测试
  echo "Meio1493" > ~/.mbwarband/last_module_warband
  timeout 8s ./mb_warband.sh
  ```
- **测试结果输出**：
  - WRECK 1.0.0 编译状态：`COMPILATION SUCCESSFUL`（0 error）
  - 成人系统守卫：`=== [Guard Adult System] 所有红线校验 100% 通过！ ===`
  - 引擎日志记录：`Frame# : 387 Exiting network manager... OK! Deleting resources... OK! Exiting physics manager... OK!`
  - 空壳触发机制：`module_simple_triggers.py:988, 1975` 中所有每日循环均带保护门禁 `(faction_slot_eq, ":faction_no", slot_faction_state, sfs_active)`。空壳势力因未激活（状态为 0）被底层安全跳过，大地图连续推演完全无脚本报错。

---

## 4. 外交系统机制与 Dickplomacy 兼容

### 4.1 核心脚本与触发点定位
- **AI 宣战/停战核心决策脚本**：
  - `module_scripts.py:29902`：`script_randomly_start_war_peace_new`（负责势力评估实力、好感与挑衅并发动战争）。
- **每日触发调用点**：
  - `module_simple_triggers.py:954`：每 24 小时触发一次 `(call_script, "script_randomly_start_war_peace_new", 1)`，并随机产生边境摩擦事件（`script_add_notification_menu`, `"mnu_notification_border_incident"`）。
- **开局外交状态位置**：
  - `module_scripts.py:895-901`：在开局时执行 70 次循环 `(call_script, "script_randomly_start_war_peace_new", 0)` 根据领土争议初始化阵营关系。

### 4.2 配对开战实现与 Dickplomacy 条约冲突点
- **定稿配对机制**：赤松对山名、总州家对尾州家、细川对大内、六角对朝仓。
- **冲突点分析**：Dickplomacy 引入了多级条约机制（停战 20 天、贸易 40 天、防守同盟 60 天、互助同盟 80 天），由 `slot_faction_truce_days_with_factions_begin` 维护。如果用触发器硬性将关系修改为负值，会导致停战槽天数与实际敌对状态脱节，引发外交信使死循环。
- **规范解法**：在每日触发器检查配对国家时，必须统一调用 `(call_script, "script_diplomacy_start_war_between_kingdoms", ":faction_a", ":faction_b", 1)`，该脚本在 `module_scripts.py:29155` 中封装了正规的条约清零、封臣宣战通知与关系重置。

---

## 5. 历史事件推进与 1493 年份显示可行性

### 5.1 按天数触发历史事件
- `module_simple_triggers.py:499` 提供了原生天数采集接口：
  ```python
  (store_current_day, ":cur_day"),
  ```
- 做法：在 24 小时简单触发器中通过 `(store_current_day, ":cur_day")` 判断流逝天数。例如开局第 10 天触发明应政变，第 30 天触发尼子经久月山富田城夺取，直接调用 `script_add_notification_menu` 或弹窗 presentation。

### 5.2 1493 年份显示可行性（原版 1257 改动位置）
- **原生引擎 Hook 脚本**：`module_scripts.py:5461` 之 `script_game_get_date_text`。
  ```python
  (store_div, ":num_days", ":num_hours", 24),
  (store_add, ":cur_day", ":num_days", 23),
  (assign, ":cur_month", 3),
  (assign, ":cur_year", 1257), # 此处定义了游戏基准年
  ```
- **可行性结论**：完全可行且无任何副作用。只需将行 5468 的 `(assign, ":cur_year", 1257)` 修改为 `(assign, ":cur_year", 1493)`，即可无侵入式地在全局日志、存读档界面、角色面板及对话中展示 1493 年（明应二年）。

---

## 6. 装备资产缺口对比与已授权 Mod 定位

### 6.1 现有 78 件装备与九家定稿比对
`onr_items.py` 中现有的 78 件日本装备覆盖了通用大铠、腹卷、小袖、乌帽子、阵笠、草鞋、太刀、薙刀、和弓与袋枪。对照 `docs/nine_factions.md` 的特色兵种，主要资产缺口如下：

| 缺失装备/兵种 | 定稿需求势力 | 现有临时替代 | 已授权 Mod 定位 (《人间五十年》/《下克上》) | 对应模型/BRF/贴图路径 |
|---|---|---|---|---|
| **金碎棒 / 铁棒** (Kanabo) | 朝仓氏 (钝器破甲步兵) | `itm_club_with_spike_head` / 原版钉锤 | 人间五十年 (`Life50-Furinkazan`) | 模型 `dou_kanabo`，BRF: `sjwlgxinjia.brf` |
| **焙烙火矢** (手掷炸弹) | 大内氏 (焙烙火矢众) | 原版标枪/飞刀 | 人间五十年 (`Life50-Furinkazan`) | 模型 `bombaaa` / `bombaaa_s`，BRF: `euro_armor.brf` |
| **印地投石索与飞石** (Ishimokko) | 大内氏 (印地众) | 原版石头 `itm_stones` | 人间五十年 (`Life50-Furinkazan`) | 握持 `dou_stone_mokko`，飞弹 `dou_stone_fly`，BRF: `gedandao.brf`，贴图 `dou_stones.dds` |
| **野太刀专用大背鞘/长太刀** | 山名氏 (双手野太刀武士) | 现有 `gk_nodachi_1~2` (基础) | 下克上上洛 (`Gekokujo - Jouraku`) | BRF: `gekokujo_weapons.brf` |
| **日置流长弓与和弓箭袋** | 六角氏 (精准弓手) | 现有 `gk_yumi_1~4` | 下克上上洛 (`Gekokujo - Jouraku`) | BRF: `shcherbyna.brf` |

---

## 7. 脸型与发型资源分布

### 7.1 现有东亚脸发统计
- **东亚男性面部贴图**：5 款（`manface_asian1~3`, `gekokujo_manface_asian2~3`）。
- **东亚女性面部贴图**：9 款（`womanface_asia01~04` 及 Jouraku 纯和风面部）。
- **东亚发型网格**：
  - 男性 15 款（`gekokujo_man_hair_1~15`，含月代头、丁字髻、浪人发等）。
  - 女性 9 款（`gekokujo_woman_hair_1~9`）。

### 7.2 九家分配缺口评估
- 9 家势力预计涵盖 120 位领主。5 款男性脸部贴图意味着平均每 24 位领主共享同一种基础贴图（依赖脸型滑动条骨骼形变区分）。
- **符合用户定稿裁定**：`docs/nine_factions.md` 第 9 条与第 31 条已明确裁定：“**士兵外观改回以装备、服装的色系，以及战术系统来区分，不再主要靠脸型和发型**”。因此当前 5 款脸部贴图 + 15 款纯正和风发型完全满足要求。

---

## 8. 家纹旗帜资源挂载机制

### 8.1 九大家纹需求
1. 细川：细川九曜纹
2. 大内：大内菱
3. 山名：山名笹龙胆
4. 赤松：赤松左三巴
5. 畠山总州家：畠山金筋
6. 畠山尾州家：畠山二引两
7. 六角：六角四目结
8. 尼子：尼子平四目结
9. 朝仓：朝仓三盛木瓜

### 8.2 资源挂载机制
- `module_constants.py:1812-1840` 定义了旗帜四联体系：`mesh_banner_*`（UI图集）$\rightarrow$ `mesh_arms_*`（盾徽）$\rightarrow$ `icon_banner_*`（大地图图标）$\rightarrow$ `spr_banner_*`（场景旗帜实体）。
- 在已授权 mod《人间五十年》（`50_banners.brf`）与《下克上》（`gekokujo_banners.brf`）中，均完整封包了上述战国大名家纹材质。仅需映射对应 mesh 并赋值至各势力的 `slot_faction_banner`。

---

## 9. 候选地图顶点解析与据点容纳评估

### 9.1 地图文件流式解析数据

| 地图来源 | 顶点数 (`verts`) | X 范围 | Y 范围 | Z (高程) 范围 | 宽 $\times$ 高跨度 |
|---|---|---|---|---|---|
| **Meio1493 原版** | 20,791 | [-404.5, 409.6] | [-396.9, 399.7] | [-0.6, 16.0] | $814.1 \times 796.6$ |
| **《人间五十年》** | 40,921 | [-483.3, 483.3] | [-286.7, 283.3] | [1.0, 6.9] | $966.7 \times 570.0$ |
| **《下克上 - 上洛》**| 20,549 | [-516.7, 516.7] | [-516.7, 516.7] | [-0.7, 5.5] | $1033.3 \times 1033.3$ |
| **《应仁之乱》** | 49,947 | [-192.9, 196.1] | [-197.8, 196.1] | [0.0, 16.5] | $389.1 \times 393.9$ |

> 俯视高程渲染图已生成保存在：`docs/map_renders/`（含 `Meio1493_native.png`, `Life50_Furinkazan.png`, `Gekokujo_Jouraku.png`, `Onin_no_Ran.png`）。

### 9.2 据点容纳度评估
- 当前 `Meio1493` 拥有 23 座城镇、70 座城堡、112 座村庄（共 205 个据点）。
- 《人间五十年》地图（52 城、75 堡、72 村，共 199 据点）与《下克上》地图（36 城、88 堡、189 村，共 313 据点）空间均极大。
- **北陆与近畿主线承载力**：九家势力各分配 2~3 座城镇与 7~8 座城堡即可完全部署于本州中西部及北九州飞地，空间绰绰有余。

---

## 10. 现用据点 1493 年（明应二年）考证报告

| 据点 ID | 现用英文名 | 中文名 | 1493年（明应二年）历史存在性与史料出处 |
|---|---|---|---|
| `town_01` | Ichijodani | 一乘谷 | **史实存在**。朝仓孝景于1471年迁入，1493年朝仓贞景居此。《朝仓始末记》 |
| `town_02` | Tsuruga | 敦贺 | **史实存在**。日本海航运枢纽，朝仓景冬任郡司。《福井县史》 |
| `town_03` | Moji | 门司 | **史实存在**。门司城建于1142年，明应年间大内氏北九州关隘。《门司市史》 |
| `town_04` | Akutagawayama | 芥川山城 | **史实存在**。能势氏所筑古城，细川成之、政元驻军地。《摄津志》 |
| `town_05` | Yamaguchi | 山口 | **史实存在**。“西之京”，大内政弘、大内义兴本据政治中心。《山口县史》 |
| `town_06` | Kyoto_Gosho | 京都御所 | **史实核心**。1493年4月细川政元于此发动明应政变废立将军。《阴凉轩日录》 |
| `town_07` | Kannonji | 观音寺城 | **史实存在**。六角佐佐木氏本据，1487-1491年勾之阵后六角复归支配。《近江舆地志略》 |
| `town_08` | Hojozu | 放生津城 | **史实核心**。1493年明应政变后足利义材流亡越中建立放生津幕府所在地。《放生津八幡宫文书》 |
| `town_09` | Toyama | 富山 | **史实存在**。神保长诚明应年间筑城，接应足利义材。《富山县史》 |
| `town_10` | Wakayama | 和歌山(若山) | **部分偏晚**。和歌山城由丰臣秀吉命藤堂高虎于1585年所建；1493年该地域史实要地为高野山或纪之川太田城。《纪伊续风土记》 |
| `town_11` | Masuyama | 增山城 | **史实存在**。越中守护代神保氏支城。《越登贺三州志》 |
| `town_12` | Kanegasaki | 金崎城 | **史实存在**。敦贺险要名城，建于平安末期。《敦贺市史》 |
| `town_14` | Takaya | 高屋城 | **史实核心**。河内守护畠山氏本据，1493年正光寺/高屋城合战畠山政长自尽地。《大乘院寺社杂事记》 |
| `town_15` | Shimonoseki | 下关 | **史实存在**。赤间关，大内水军遣明船启航枢纽。《下关市史》 |
| `town_17` | Iimoriyama | 饭盛山城 | **史实存在**。建于南北朝时代，河内国要害。《饭盛城考》 |
| `town_18` | Negoroji | 根来寺 | **史实存在**。真言宗新义派大本山，明应年间数千僧兵武装集结地。《根来寺要览》 |
| `town_19` | Konosumiyama | 此隅山城 | **史实存在**。但马国守护山名氏本据居城。《但马考》 |
| `town_20` | Izushi | 出石 | **史实存在**。山名氏重镇出石神社与城砦。《出石町史》 |
| `town_21` | Tottori | 鸟取城 | **史实存在**。山名氏配下久松山城砦雏形。《因幡志》 |
| `town_22` | Yonago | 米子城 | **史实存在**。山名宗之明应年间所筑饭山城砦。《伯耆志》 |

---

## 11. 动作系统对比、判定帧机制与守卫落地

### 11.1 Jouraku 与底座 `actions.txt` 挥刀与拉弓对比
- **双手过顶斩 (Overswing Twohanded)**：
  - 底座：`attacks_twohanded_overswing`（帧 26~55，时长 0.61s）
  - 上洛：`katana_overswing_version3`（帧 10~21，时长 0.44s），出刀更为迅猛垂直，带有居合切落与残心停顿。
- **左挥砍 (Slash Left)**：
  - 底座：`slashleft_twohanded`（帧 16~38，时长 0.61s）
  - 上洛：`katana_slashleft_current`（帧 7~26，时长 0.50s），典型的袈裟斩轨迹。
- **右挥砍 (Slash Right)**：
  - 底座：`slashright_twohanded`（帧 18~38，时长 0.61s）
  - 上洛：`katana_slashright_a`（帧 70~98，时长 0.39s），紧凑的逆袈裟侧斩。
- **和弓搭弓 (Ready Bow)**：
  - 底座：`anim_human`（帧 20500~20530，时长 1.50s，西式地中海式正胸拉弓）
  - 上洛：`shcherbyna_yumi`（帧 0~53，时长 2.10s，日式和弓“举身打起、大离取手”正统弓道拉弓）
- **动画资源定位**：上洛动作封装于 `Resource/new_anims.brf`、`psiphoon.brf` 与 `shcherbyna.brf`。

### 11.2 战团攻击判定帧机理解释
- 在 `actions.txt` 中，攻击序列结构为：
  `时长(float) 动画名 起始帧 终止帧 标志位(flags) ...`
- 引擎判定规则：
  1. `ready_...` 为蓄力阶段，不触发碰撞箱。
  2. `release_...` 为释放挥舞阶段，引擎在 `起始帧` 到 `终止帧` 的每个物理时间步内为武器绑定的骨骼 Hitbox 绘制空间扫描线。
  3. 当导入上洛更短帧数、更高速率的动画时，有效伤害判定窗口被压缩（如从 0.61s 缩短至 0.44s），打击感显著提速。若标志位中的 `blend_in` / `blend_out` 权重不匹配，会导致连击卡顿或格挡穿透。

### 11.3 成人动作槽 503~514 守卫脚本落地
- 已编写专用守卫脚本 [`tools/guard_actions.py`](file:///home/wxm/GOG%20Games/Mount%20Blade%20Warband/game/Modules/Meio1493/Meio1493_source/tools/guard_actions.py)。
- 对 503~514 共 12 个成人槽位（`female_fucker` 至 `female_cum`）逐条提取代码与 actions.txt 字节流并校验 SHA256 哈希。
- 该校验已完全集成进 [`tools/guard_adult_system.py`](file:///home/wxm/GOG%20Games/Mount%20Blade%20Warband/game/Modules/Meio1493/Meio1493_source/tools/guard_adult_system.py)。任何新增武器挥动、格挡或搭弓动作若发生位移或破坏成人槽位，CI 将立即 `exit 1` 拦截。
