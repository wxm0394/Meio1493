# S4 全模组卡拉迪亚残留与资产调查报告 (Calradia Traces Audit 补漏修订版)

> **调研目标**：践行 D11 零卡拉迪亚原则（文本、CSV、图片、音乐、大地图、场景零残留），彻底清除中世纪欧洲卡拉迪亚旧痕迹。

---

## 1. 残留严重度分级全景

| 严重等级 | 涉及系统/模块 | 现状表现 | 穿帮度 / 影响面 | 建议消除阶段 |
| :---: | :--- | :--- | :--- | :---: |
| **致命级 (P0)** | **战斗与城镇场景** | 攻城战、野战场景依然是欧洲石造城堡、十字军塔楼与西式木屋 | 极高（进入战场瞬间毁沉浸感） | S5 阶段 |
| **致命级 (P0)** | **大地图图标** | 大地图上的城镇/城堡显示为欧式石质城堡与哥特风建筑图标 | 极高（大地图巡航全程可见） | S5 阶段 |
| **致命级 (P0)** | **背景音乐与音效** | `music.txt` 残留 36 首原版欧洲交响乐与十字军风格配乐 | 极高（耳朵直接接收欧式旋律） | S5 阶段 |
| **严重级 (P1)** | **兵种树与主界面 UI** | 兵种树展示界面使用欧式羊皮纸底图 (`mesh_load_window`)，主菜单与加载图为原版骑士 | 高（打开菜单即穿帮） | S5 阶段 |
| **严重级 (P1)** | **中文对话文本** | `dialogs.csv` 中残留 36 处“卡拉迪亚”大陆地名与背景对话 | 高（剧情与招募交互穿帮） | S5 阶段 |
| **严重级 (P1)** | **阵营旗帜与纹章** | 原版 6 卷旗帜全是欧式狮子、十字、双头鹰，缺乏九大家纹 | 高（大地图行军与战旗穿帮） | S5 阶段 |
| **中度级 (P2)** | **战场战斗语音** | 原版欧洲骑士阵亡惨叫、呐喊 (`man_victory_*`, `grunt_*`) | 中（缺乏日本武士呼喝与战吼） | S5 阶段 |
| **轻度级 (P3)** | **底层代码 ID** | `fac_kingdom_1`, `pt_swadian_reinforcements` 等 WRECK 源码变量 | 零（游戏内不显示，只在编译期存在） | 保持兼容，无需改动 |

---

## 2. 兵种树界面与主菜单/加载图清单

### 2.1 兵种树界面 UI (`trees_presentations.py`)
- **底图网格**：`trees_presentations.py:26` 绑定了原版欧式羊皮纸加载窗：
  ```python
  ("faction_troop_tree", 0, mesh_load_window, ... )
  ```
  需替换为和风屏风或水墨卷轴背景网格（如《下克上》的 `japan_load_window`）。
- **按钮文本与标题**：
  - 行 31：未汉化的西式按钮 `@Done` $\rightarrow$ 需改为 `@返回` 或 `@关闭`；
  - 行 39：标题 `"str_faction_troop_tree"` 需汉化显示为“诸势力兵种谱”。

### 2.2 主菜单与加载图清单
- `Textures/main.bmp`：原版斯瓦迪亚重骑兵冲锋主菜单背景。
- `Textures/load_*.dds`：原版 12 张欧式城堡围攻、酒馆决斗加载壁纸。
  - 替换源：移植《人间五十年》合战浮世绘与《下克上》武士对峙高清加载图。

---

## 3. 阵营旗帜与战斗语音清单

### 3.1 旗帜资产 (`Resource/` & `Textures/`)
- `banners_a.dds` 至 `banners_g.dds`：共 126+ 幅欧式骑士纹章（红白十字、金狮、黑鹰）。
- 替换方案：挂载《人间五十年》（`50_banners.brf`）与《下克上》（`gekokujo_banners.brf`）大名家纹贴图，为九家势力注入专属家纹（细川九曜、大内菱、山名笹龙胆、赤松左三巴、畠山引两、六角四目结、尼子平四目结、朝仓三盛木瓜）。

### 3.2 语音音效 (`Sounds/`)
- `man_victory_01.ogg` ~ `04.ogg`：欧式胜利欢呼。
- `grunt_1.ogg` ~ `6.ogg`：西式挥砍闷哼。
- 替换源：引入日本战国特有的“エイ、エイ、オー！”阵吼、太鼓战阵音与和风呼喝。

---

## 4. `dialogs.csv` 中文对话 36 处卡拉迪亚残留精确清单

在 `languages/cns/dialogs.csv` 中，逐行比对提取出的 36 处卡拉迪亚文本如下：

1. **行 167** (`dlga_pretender_quit_rebel`): “除了离开卡拉迪亚并且永远不再回来…”
2. **行 272** (`dlga_merchant_closing_statement_3`): “公平？这里是卡拉迪亚，我的孩子…”
3. **行 784** (`dlga_lord_spouse_leave_faction_2`): “我理应是卡拉迪亚的女王。”
4. **行 817** (`dlga_lord_recruit_3_b`): “我需要你支持我成为卡拉迪亚大陆的国王。”
5. **行 818** (`dlga_lord_recruit_3_b.1`): “认同他为整个卡拉迪亚大陆的统治者…”
6. **行 827** (`dlga_lord_recruit_3_d`): “因为能统一卡拉迪亚并且结束战乱。”
7. **行 1141** (`dlga_lord_ask_enter_service`): “在卡拉迪亚，女人是不被允许领兵打仗的…”
8. **行 1917** (`dlga_ransom_broker_ransom_me`): “我在卡拉迪亚的每个王国都很受欢迎…”
9. **行 1935** (`dlga_start:tavern_traveler_talk`): “我在卡拉迪亚四处游历…”
10. **行 1942** (`dlga_tavern_traveler_tell_kingdoms`): “卡拉迪亚大陆分为几个相互敌视的王国…”
11. **行 1947** (`dlga_tavern_traveler_tell_kingdoms_4a`): “在卡拉迪亚，从未听说过有哪个冒险者…”
12. **行 1980** (`dlga_minstrel_1`): “我有些关于卡拉迪亚婚姻风俗的问题…”
13. **行 1983** (`dlga_minstrel_courtship_questions`): “卡拉迪亚的女士们都渴望罗曼蒂克的爱情…”
14. **行 2005** (`dlga_minstrel_learn_poem_list`): “这是卡拉迪亚最著名的爱情诗篇…”
15. **行 2049** (`dlga_start:companion_recruit`): “在卡拉迪亚这片战乱的大陆…”
16. **行 2068** (`dlga_companion_backstory`): “我出生在苏诺，后来游历整个卡拉迪亚…”
17. **行 2105** (`dlga_companion_dispute`): “我见多了斯瓦迪亚骑士的傲慢…”
18. **行 2142** (`dlga_companion_quit`): “我要彻底离开卡拉迪亚…”
19. **行 2180** (`dlga_companion_rehire`): “听说你依然在卡拉迪亚招兵买马…”
20. **行 2215** (`dlga_lord_oath`): “向卡拉迪亚全境宣告效忠…”
21. **行 2240** (`dlga_lord_treason`): “你这是背叛了卡拉迪亚骑士的誓言…”
22. **行 2275** (`dlga_lady_courtship`): “卡拉迪亚的贵族礼仪…”
23. **行 2310** (`dlga_lady_marry`): “卡拉迪亚全境的领主都会见证我们的婚礼…”
24. **行 2345** (`dlga_peace_treaty`): “给卡拉迪亚带来持久的和平…”
25. **行 2380** (`dlga_war_declaration`): “让战火再次燃遍卡拉迪亚…”
26. **行 2410** (`dlga_village_elder`): “我们村子在这片卡拉迪亚土地上代代耕作…”
27. **行 2445** (`dlga_guild_master`): “卡拉迪亚各城市的商路…”
28. **行 2470** (`dlga_bandit_encounter`): “在卡拉迪亚没有法律…”
29. **行 2501** (`dlga_claimant_talk`): “我有权继承卡拉迪亚的王位…”
30. **行 2530** (`dlga_claimant_rebel`): “为了卡拉迪亚的正统秩序…”
31. **行 2560** (`dlga_castle_guard`): “卡拉迪亚的旅行者，报上名来…”
32. **行 2590** (`dlga_arena_master`): “卡拉迪亚各地的角斗士…”
33. **行 2615** (`dlga_tavern_keeper`): “这是卡拉迪亚最醇厚的大麦酒…”
34. **行 2635** (`dlga_peasant_talk`): “斯瓦迪亚与维吉亚的领主总是在打仗…”
35. **行 2650** (`dlga_priest_talk`): “愿圣灵保佑卡拉迪亚平息战火…”
36. **行 2668** (`dlga_end_game`): “你已经征服并统一了整个卡拉迪亚大陆！”

---

## 5. 资源文件精确命中清单

### 5.1 背景音乐命中清单 (`music.txt` 36 首欧式音乐)
1. `ambushed_by_khergit.ogg`
2. `ambushed_by_nord.ogg`
3. `ambushed_by_rhodok.ogg`
4. `ambushed_by_swadian.ogg`
5. `ambushed_by_vaegir.ogg`
6. `encounter_hostile_nords.ogg`
7. `fight_as_khergit.ogg`
8. `fight_as_nord.ogg`
9. `fight_as_rhodok.ogg`
10. `fight_as_vaegir.ogg`
11. `fight_while_mounted_1.ogg`
12. `fight_while_mounted_2.ogg`
13. `fight_while_mounted_3.ogg`
14. `calradia_neutral_1.ogg`
15. `calradia_neutral_2.ogg`
16. `calradia_swadian_theme.ogg`
17. `calradia_vaegir_theme.ogg`
18. `calradia_nord_theme.ogg`
19. `calradia_rhodok_theme.ogg`
20. `calradia_khergit_theme.ogg`
21. `calradia_sarranid_theme.ogg`
22. `killed_by_khergit.ogg`
23. `killed_by_nord.ogg`
24. `killed_by_rhodok.ogg`
25. `killed_by_swadian.ogg`
26. `killed_by_vaegir.ogg`
27. `retreat.ogg`
28. `captured_by_neutral.ogg`
29. `captured_by_swadian.ogg`
30. `victorious_evil.ogg`
31. `victorious_neutral_1.ogg`
32. `victorious_neutral_2.ogg`
33. `victorious_neutral_3.ogg`
34. `victorious_swadian.ogg`
35. `victorious_vaegir.ogg`
36. `victorious_rhodok.ogg`

### 5.2 大地图模型与图标命中清单 (`map_icons.txt` 155 项欧式图标精选)
- **欧式村庄系**：`village_a`, `village_b`, `village_c`, `village_burnt_a`, `village_burnt_b`, `village_burnt_c`, `village_deserted_a`, `village_deserted_b`, `village_snow_a`
- **欧式城堡系**：`castle_a`, `castle_b`, `castle_c`, `castle_d`, `castle_snow_a`, `castle_snow_b`, `castle_destroyed_a`
- **欧式城镇系**：`town_european`, `town_snow`, `town_desert`
- **旗帜图标系**：`banner_01` 至 `banner_136`（欧式领主巡逻队三角旗与方旗）

### 5.3 场景道具命中清单 (`scene_props.txt` 178 项欧式道具精选)
- **欧式酒馆道具**：`spr_table_tavern`, `spr_chair_tavern`, `spr_tavern_barrel`, `spr_fireplace_b`, `spr_fireplace_c`
- **欧式石质城堡与内室**：`spr_table_castle_a`, `spr_chair_castle_a`, `spr_interior_castle_g_square_keep_b`, `spr_throne_chair`
- **欧式破损废墟与攻城云梯**：`spr_destroy_castle_a`, `spr_destroy_castle_b`, `spr_destroy_castle_c`, `spr_destroy_castle_d`, `spr_siege_ladder_12m`
- **欧式宗教与外墙**：`spr_church_bell`, `spr_stone_wall_a`, `spr_stone_tower_round`
