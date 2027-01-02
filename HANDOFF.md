# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded（《Onin no Ran 重铸版》）。

## 当前状态（2026-12-18 更新，main @ `00880f4` / 分支 `feat/s5-s6-wrapup` @ `5ea3ae5`）

### 2026-12-14 / 12-15 进展
- **2026-12-14 main 四提交（Antigravity 直推 main）**：`8c2c87a` P0-P2 稳定性、K8 畠山总州家/K9 尼子兵种与援军模板、简中本地化、战国陆战/海战 AI（`sengoku_ai_mission_templates.py` / `sengoku_naval_mission_templates.py` 经 modmerger 注入）；`4f71bec` 京都 town_6 场景与建筑物件表、樱花粒子；`fce014d` choose_scenes 菜单保留与 ID 重生成；`f3d2506` 52 个据点坐标修复。
- **2026-12-15 s5 分支分批 salvage（禁止整分支直合）**：`antigravity/s5-yamana-troops` 共 75 提交，与 main 分叉后只按主题分批搬终态。第1批 `05b1f26` 山名 6 + 细川 13 兵种终态、双根兵种树、kingdom_6/7 援军模板与配装引用的 49 件物品；第2批 `60e3798` 动作终态（animations 第 503~514 条与原 main 逐条一致）；第3批 `b8a31e0` 物品目录全量导入与去重、本地化；第4批 `f53d9d0` 场景测试台/UI/音乐/工具（PR #13）。Antigravity 本地最小修复 `c179f83`（补回 town_26..28 共 18 个城镇 NPC、拆开山名 Lv21 大太刀众配装误写元组），用户本地 merge 并提交编译重生成的 ID 文件 `85ed42b` 推 main，PR #13 已 merged。main head 为 `85ed42b`。
- **本地验证（Antigravity，2026-12-15，Kali）**：整目录备份 `Meio1493_source_bak_20261215`；修复后 `python2 compile.py` 三轮成功、0 错误、0 ghost id，`item_kinds1.txt` 共 2802 件、0 重复物品定义（scene_props 23 条 duplicate 警告为 main 既有）；397 个 BRF 0 缺失，K6~K9 配装 131 件 mesh/材质/DDS 全齐，场景测试台与京都 town_6 的 .sco 全齐，675 条动作、87 首音乐全齐。
- **山名 Lv14 黑甲：没有**。Lv14 全部 4 件胴甲经 BRF 网格 + DDS 贴图渲染确认是朱漆红甲（`yamana_lv14_armor_proof.png`），非实机截图。2026-10-20 停工令所指问题已定位解决，但**用户未正式宣布解令**，本文件不替用户解令。
- **2026-12-16 `dfd11f2`（S5 领主 + S6 1493 九家史实西日本全图重做）**：
  - 基于实机 `map.txt`（西日本全图 `x∈[-764, 198.7], y∈[-398.2, 330.2]`）重定位全部 203 个据点/点位（25 城、48 堡、110 村、7 港、5 训练场、8 野怪点），异常地形数 `0`、跨海误绑 `0`。
  - `kingdom_2` 由出界的越中公方改为 **赤松家 (`Akamatsu Clan` / `赤 松 家`)**，接管播磨・备前・美作・备中（置盐、姬路、冈山、院庄 + 8 堡 20 村）。
  - 补齐**四国全岛 + 淡路岛**（胜瑞、冈丰、洲本、引田、天雾、汤筑、板岛、中村 + 18 村，归细川京兆家）、**北九州**（博多港、门司、小仓、立花山、太宰府、丰后府内 + 12 村，归大内家）与**山阳道中段**（尾道、神边、三次、吉田郡山、镜山等）。
  - 在 `d2026_troops.py` 与 `d2026_scripts.py` 中为**细川京兆家 (`kingdom_7`)** 新增 13 名 1493 史实家臣（`trp_knight_7_1..13`：细川义春、细川胜益、细川成之、细川尚春、香川元明、河野通直、西园寺公广、一条房家、内藤元贞、上原元秀、瓦林正赖、赤泽朝经、长宗我部兼序）及开局直封领地，领主总数扩充至 **21 人满编**，与大内家（21 人）并列双雄。
  - 本地 WRECK (`python2 compile.py`) 编译通过，12 项 `tools/guard_adult_system.py` 红线守卫与 20,682 行 D16 中文间距校验 100% 通过。
- **2026-12-18 `feat/s5-s6-wrapup`（`1e25b88` → `91ee61f` → `5ea3ae5`，S5-S6 代码收尾）**：
  - `1e25b88`：赤松家 (`kingdom_2`) 21 名 1493 史实领主（赤松政则 + 20 家臣）换血，以及 18 名错代女性名媛史实校订（`module_troops.py` + `languages/cns/troops.csv`）。
  - `91ee61f`：`d2026_parties.py` 屏蔽 23 个卡拉迪亚幽灵据点（`town_23` + `castle_49..70`，加 `pf_disabled` 保留 ID 兼容测试台）；`d2026_scripts.py` 绑定 1493 七大海港（`port_1/2/6/12/13/15/19` ↔ `town_1/2/28/14/11/15/17`）并清除内陆城旧港口绑定。
  - `5ea3ae5`：清扫 7 个 `languages/cns/*.csv` 共 315 处卡拉迪亚中文残余至 `0` 命中（D16 中文间距 10,341 行 0 违规）；移除 `module_items_shogunrp.py` 中 `srp_lute` 的 `itp_merchandise` 标志避免缺贴图刷进商店。
- **2026-12-18 `feat/s7-public-bathhouse`（S7 场景一：Tainted Paths 公共浴场/钱汤移植框架）**：
  - 新增零红线 ModMerger 模块 `tp_bath`（`tp_bath_scene_props.py`、`tp_bath_scenes.py`、`tp_bath_mission_templates.py`、`tp_bath_game_menus.py`），在 `modmerger_options.py` 注册。
  - 确认 S1 盘点的 9 个自定义 prop 中 5 个已在 `module_scene_props.py` 存在，补齐剩余 4 个（`5_stand_cloth`、`5_grate`、`5_mill_flour_sack_desk_a`、`0_3_h_2`）；注册 `scn_public_bath` 与原生安全任务模板 `mt_tp_public_bath_visit`（EP 0..31，TAB 正常退场，仅刷成年町人，严禁 `trp_kidnapped_girl`）。
  - 在所有城镇菜单注入「前往钱汤（公共浴场）」入口并在营地测试台增加直传按钮，补齐 D16 合规中文翻译。
  - 新增 Kali 一键资产提取与 Linux 着色器降级工具 `tools/import_tp_bathhouse.py`：自动从本地 Tainted Paths 提取 `scn_public_bath.sco`、同步 `scenes.txt`/`scene_props.txt` 参数、复制配套 BRF/DDS 并降级 `cwe_*` 着色器。
- **2026-12-19 `feat/s8-regional-japanese-scenes`（S8 场景二：15世纪末西日本五大地域文化全图城町与居馆挂载）**：
  - 在 `d2026_scripts.py` 开局初始化中按五大地域文化（畿内室町寝殿造、西国大内贸易港町、濑户内守护平城馆、山阴土垒山城、纪伊僧兵伽蓝）为全图 **25 座城町**（保留京都 `p_town_6` 专属室町第）绑定 25 座零重复日式居馆/殿堂、15 座城町街景、14 座旅笼、5 档商铺、23 座道场与 5 档牢狱，并为全部 **48 座山城** 绑定 22 座地域化日式内殿与牢狱。
  - 新增本地校验脚本 `tools/verify_s8_scenes.py`，一键核对所有 S8 绑定场景在源码注册与本地 `../SceneObj/*.sco` 物理存在及大小写一致性。
- **2026-12-19 `feat/s9-adult-scene-redirect`（S9 成人交互场景重定向与日式本土化）**：
  - 在 `tp_bath_game_menus.py` 通过 ModMerger 将玩家自营产业 `town_brothel`（原 `scn_tavern`）安全重定向至 S7 公共浴场 `scn_public_bath`，保留 `script_start_fucking` / `mt_fucking` 原生校准床面 EP 1..5 零破坏。
  - 补齐 `game_menus.csv` / `quick_strings.csv` / `troops.csv` 共 24 条汤屋、钱汤、游女与成人总开关 1493 日式中文译名（D16 间距 0 违规）。
  - 新增 `tools/verify_s9_adult_scenes.py` 校验重定向逻辑、中文键值与本地 `.sco` 物理存在。
- **2026-12-19 `feat/s10-meio-coup-event`（S10 1493 明应政变开局剧本与足利义材复国线）**：
  - 修正僭称者史实身份：`d2026_troops.py` 中 `trp_kingdom_7_pretender` 改为流亡十代将军 **足利义材 (`Ashikaga Yoshiki`)**，`module_troops.py` 中 `trp_kingdom_2_pretender` 改为 **赤松政秀 (`Akamatsu Masahide`)**，同步更新 `languages/cns/troops.csv`。
  - 在 `d2026_scripts.py` 注入 1493 年 4 月明应政变开局外交格局（细川/畠山总州 vs 畠山尾州、赤松 vs 山名开战；细川-畠山总州/赤松、大内-畠山尾州结盟；大内与细川/尼子 -25 对峙），并将足利义材固定落位周防山口 (`p_town_5`)。
  - 新增零红线 ModMerger 模块 `meio1493_coup`（`meio1493_coup_game_menus.py`、`meio1493_coup_simple_triggers.py`），首日大地图弹出明应政变开局抉择（辅佐义材复国 / 拥护细川政元 / 中立 +500 文），配套 D16 中文翻译与 `tools/verify_s10_meio_coup.py`。
- **阶段口径**：S5 换装/领主主体与 S6 1493 大地图重做及代码收尾均已完成（收尾提交在 `feat/s5-s6-wrapup` 待合入 `main` 并本地 `python2 compile.py` 编译）；实机新档冒烟未做，**不标全部完成**。

### 未完成 / 待办（均为未验或未合，不要当已完成）
1. **实机 10 项全部未验**：本机正运行 SnS_remake，未抢占启动。待退出后新开档冒烟：启动进主菜单、山名/细川升级链、双根兵种树渲染、援军模板、动作（和弓/刀枪/骑乘/坐姿/箭迹）、camp 测试台 + choose_scenes + 京都 town_6、音乐/UI/脸部、战国 AI 回归、新档存读档。旧存档因物品/兵种 ID 移位预计不兼容，须新开档。
2. **地图与收尾分支合入**：`feat/s5-s6-wrapup` 已完成幽灵据点屏蔽、七大海港绑定、赤松 21 领主换血与 315 处中文残余清扫，待合入 `main` 后在 Kali 本地执行 `python2 compile.py` 与 `guard_adult_system.py` 并实机开新档验收九家领地分布与寻路。
3. **目录物品资产缺口**：14 件非配装目录物品缺材质/贴图——2 件缺材质（`gekokujo_white_rice`、`sg_china_weapon`）、11 件涉及 5 张缺失 DDS、1 件 lute 贴图大小写失配（引用 `lute_diff.dds`，本地实为 `Lute_diff.dds`）；另 `required_gde_textures_list.txt` 对照缺 10 张 DDS。不影响 K6~K9 配装，清理或补图待定。
4. **incoming 二进制资产**（约 62.9MB BRF/DDS/tar.gz）不进 git，本地同步；`antigravity/s5-yamana-troops` 分支在 salvage 全部验完前不删。

### 本地路径与推送流程
- Kali 上 `Meio1493_source` 不是 git 仓库，GitHub 合并不会自动同步本地源码；本地推 main 用 `~/Meio1493-push` clone，把编译重生成的 `ID_*.py` 拷入后提交推送。
- `Resource/`、`Textures/`、`SceneObj/`、`map.txt` 纯本地，不在仓库；仓库本身复现不了完整 mod。
- `ID_*.py` 是生成物：本地编译重生成，不手 merge、不手写。

### 以下为 2026-12-15 之前的历史状态记录（保留备查，部分已被上文取代）
- **S4 第四轮稳步推进完成状态（稳健演进、随时可进游戏测试、零卡拉迪亚推进）**：
  - **D1~D13 硬性规则零违反**：D9作废（取消仓促交付阿尔法）；锁定 D2'（九家势力定稿，原文存 `docs/nine_factions.md`，kingdom_8、9 获批）、D11（零卡拉迪亚原则）、D12（真实脚本计算与静态/实机测试分开单列汇报）、D13（授权文件只记录用户提供事实与原文，禁止 agent 代写）。
  - **R0 修复与规范对齐**：提交点 `87f39eb`, `29e865c`, `978d986`。恢复 DECISIONS 原文引用；实现 `tools/gen_cns_names.py` 依据真实装备生成 63 兵种名与 `troops.csv`；查明称号君主与领主分级机制；逐行比对 CSV 确认 BOM 与有效行零丢失；流式解析 `onr_items1.brf` 确认网格与材质映射；贴行号证明细川刷六角新兵机理；查重确认港口零重复；修正色彩审计剥离主观结论。
  - **R1 九家势力可行性调研完成**：产出 [`docs/s5_nine_factions_feasibility.md`](file:///home/wxm/GOG%20Games/Mount%20Blade%20Warband/game/Modules/Meio1493/Meio1493_source/docs/s5_nine_factions_feasibility.md)。涵盖 11 个子专题；在 `temp_kingdom89_test` 分支完成空壳编译与引擎 frame 387 干净加载推演；数学证明 10 王国为 Dickplomacy 槽位步长绝对上限；定位开局与每日外交触发脚本；确立 1493 年份 Engine Hook；逐行比对 78 件日本装备缺口并在已授权 mod 定位金碎棒、印地投石、焙烙火矢模型/BRF/贴图；解析 4 款候选地图顶点并在 `docs/map_renders/` 输出俯视高程 PNG；完成 22 座现用据点 1493 年史实考证；完成 Jouraku 挥刀/拉弓动作对比与攻击判定帧机理分析；编写 [`tools/guard_actions.py`](file:///home/wxm/GOG%20Games/Mount%20Blade%20Warband/game/Modules/Meio1493/Meio1493_source/tools/guard_actions.py) 实现 503~514 成人动作槽逐条哈希守卫并集成至全局 guard。
  - **R2 补漏完成**：补充修订 [`docs/s4_calradia_traces.md`](file:///home/wxm/GOG%20Games/Mount%20Blade%20Warband/game/Modules/Meio1493/Meio1493_source/docs/s4_calradia_traces.md)，补齐兵种树界面英文标题与欧式底图、主菜单/加载图、旗帜、语音、`dialogs.csv` 36 处卡拉迪亚对话精确行号清单，以及 `music.txt` 36 首、`map_icons.txt` 155 项、`scene_props.txt` 178 项欧式命中清单。
- **当前生效女性脸模体系**：East1135 28 键 `female_head_diaochan` 东方女性脸模体系（形变键 28、女脸贴图 9 款 `face_01`~`face_09`、发型 25 款、睫毛 0 款；男性使用 `male_head`，28 键、36 款男脸、23 款发型、5 款胡须）。
- **着色器降级与资产隔离**：全局 6 个 BRF 文件的 84 处 `faceshader_high_specular` 安全降级为 `faceshader`；12 世纪男性资源等长重命名隔离；补全黑发法线贴图组。
- **S2 验收状态**：S2 阶段（78 件日式装备移植与游戏内验收）已获用户确认验收通过（Git 标签 `s2_done`）。
- **编译与运行状态**：WRECK 1.0.0 编译通过（0 错误，0 语法警告）。
- **红线自动化守卫**：100% 通过（`python3 tools/guard_adult_system.py` PASS，集成成人动作槽 503~514 逐条 SHA256 哈希防御）。

## 曾尝试但未采用的方案
- **按 Token 额度仓促交付阿尔法（D9）**：因过于功利导致兵种搭配杂牌、文案脱节、破坏沉浸感，已按用户指令正式作废。
- **上洛 FCO 头模系统**：头模 `corprus_female_head` / `FCO_corprus_female_head`（829 顶点），21 键 / 27 键，Cokjan 14 款 / 5 款女脸贴图，带假睫毛。因贴图风格偏现代油腻且睫毛材质在 Linux OpenGL 下容易丢贴图白模，已废弃。
- **战团原版女脸系统**：头模 `female_head`（234 顶点），4 键形变滑块，原版 5 款欧美贴图。因模型面数过低且五官完全西化，不契合日本战国题材，已废弃。

## 阶段进展概览
- **S1 基础构建**：已完成。
- **S2 日式装备移植 (78件)**：已完成。全 78 件装备数据还原、BRF/贴图隔离及合规性预检 100% PASS，作弊与商店调试功能正常，已固化标签 `s2_done`。
- **S3 皮肤/发型/脸型原位追加**：已完成。
- **S4 1493 势力与兵种树（第四轮：稳步演进与零卡拉迪亚推进）**：
  - **阶段 A（语言文件日本化与零卡拉迪亚）**：已完成并提交 (`1eaef9c`)。
  - **阶段 B（日本战马 BRF 网格与材质对齐）**：已完成并提交 (`877f50c`)。
  - **阶段 C（细川高雅紫色外观恢复与色彩审计）**：已完成并提交 (`54823ac`)。
  - **阶段 D（全势力兵种特色设计稿 v2）**：已完成并提交 (`d3e5f16`)。
  - **阶段 E（卡拉迪亚痕迹盘点、动作移植方案、大地图调研与授权凭证）**：已完成并提交 (`f0c4252`)。
- **S5 零卡拉迪亚深度实装（动作移植、音乐替换、大地图/据点重算与场景日本化）**：换装主体（山名/细川兵种终态、动作、物品目录、场景测试台）已于 2026-12-15 分批 salvage 合入 main 并本地编译通过；大地图朝向（第5批）未合，实机冒烟未做，未全部完成。详见文首 2026-12-15 更新。

## 外来资产登记表
| 前缀 / 资源项 | 来源 mod | 授权状态 | 备注与许可原文路径 |
|---|---|---|---|
| `onr_` | Onin no Ran | **开源 OSP** | 详见 `docs/licenses/osp_licenses.md` (大铠、腹卷、战马、兜、小袖) |
| `gk_` (装备/武器/笠) | 下克上 (Gekokujo) | **开源协议** | 详见 `docs/licenses/osp_licenses.md` (袋枪、和弓、太刀、阵笠) |
| `gk_gekokujo_hair` (男发 15 款, 女发 9 款) | 下克上 (Gekokujo) | **开源协议** | 详见 `docs/licenses/osp_licenses.md` |
| `meshes_face_gen2.brf` (`female_head_diaochan`) | 东方1135 (East1135 v1.3) | **已获授权** | 授权方: 石锤部落；详见 `docs/licenses/permission_record.md` |
| `face_01.dds` ~ `face_09.dds` (9 款) | 东方1135 (East1135 v1.3) | **已获授权** | 授权方: 石锤部落；详见 `docs/licenses/permission_record.md` |
| 和风模型/贴图/场景/音效 (待移植) | 人间五十年 (Life50-Furinkazan) | **已获授权** | 授权方: 世纪风云/人间五十年制作组；详见 `docs/licenses/permission_record.md` |
| `shcherbyna_yumi`, `psiphoon_katana` (动作) | Jouraku / OSP | **开源 OSP** | 详见 `docs/licenses/osp_licenses.md` 与 `docs/s4_anim_plan.md` |

## 成人系统待手工回归清单 (用户待测空状态)
| # | 回归测试项目 | 测试场景与触发方式 | 预期现象 | 用户实测状态 |
|---|---|---|---|---|
| 1 | **酒馆女侍成人交互进退** | 访问任意城镇酒馆，与女服务员/招募NPC触发成人互动进入特殊场景 | 正常脱衣进入场景，交互流程正常，不报错不跳出 | `[ ] 待测` |
| 2 | **战后俘虏成人逻辑触发** | 战斗胜利俘获女性英雄/俘虏，触发成人选项 | 正常加载对应裸体模型，无贴图缺失 | `[ ] 待测` |
| 3 | **脱衣状态变身一致性 (`type += 2`)** | 角色由常服切换为裸体状态 (`skins[1]` -> `skins[3]`) | 发型、脸型、五官形变 100% 保持完全一致，不出现光头或异形 | `[ ] 待测` |
| 4 | **穿衣状态恢复一致性 (`type -= 2`)** | 成人场景结束退出恢复常服 (`skins[3]` -> `skins[1]`) | 正常恢复原服装，五官与头发无错位、无拉伸、无僵尸化 | `[ ] 待测` |
| 5 | **小腿女模型 (`calfwoman` skins[5]) 表现** | 卸除足部装备或在更衣状态下检视小腿模型 | 骨骼蒙皮贴合，无足部断裂或网格破面 | `[ ] 待测` |
| 6 | **男性更衣进退一致性 (`type += 2` / `-= 2`)** | 男性角色进入与退出成人场景 (`skins[0]` <-> `skins[2]`) | 男脸渲染正常，无半边白脸，胡须与发型不丢失 | `[ ] 待测` |

## 通用规则
1. 底座是 Dickplomacy Reloaded，不改它的玩法机制，只换数据和资源。
2. 每个会话开始前先读 HANDOFF.md，结束前更新它，并 git 提交。
3. 外来资产一律加前缀（gk_ 下克上，onr_ Onin no Ran，tp_ Tainted Paths），不覆盖已有 ID。
4. 材质和着色器使用 Linux 原生渲染能接受的写法，不引入 Windows 专用着色器。
5. 每个会话结束时必须能编译通过。
6. 测试菜单开关 `ONR_DEBUG_MENUS` (在 `module_constants.py`)：发布前必须保持 0。

## 成人系统红线清单
| 文件 | 保护级别 | 红线规则与绝对禁忌 |
|---|---|---|
| `header_troops.py` | **绝对不可碰** | 严禁修改 `tf_` 基础标志位及 `troop_type_mask` (0x0F) |
| `module_skins.py` | **禁止增删种族条目** | 保持现存 6 个 Skin (0~5) 顺序与骨骼网格完全不变，严禁增加下标 6/7 (否则退出成人场景将被减2变为僵尸或异形) |
| `module_mission_templates.py` | **禁改脱衣/退场逻辑** | 严禁触动成人触发器内的 `type += 2` 与 `type -= 2` 算术块 |
| `module_scripts.py` | **禁改性别判断函数** | 严禁改动 `script_cf_dplmc_troop_is_female` 等奇偶模除逻辑 |
| `module_troops.py` | **兵种类型严格受控** | 所有日式兵种与领主一律使用 `tf_male` (0) 或 `tf_female` (1)，绝不分配其它数值 |

## 红线 boundary bend 记录（2026-12-15）
- 经用户 2026-12-15 授权，s5 改动已进入 `module_animations.py`、`module_mission_templates.py`、`module_scripts.py`（动作/测试台/脚本终态）；上表红线逻辑（成人触发器 `type += 2` / `type -= 2`、性别判断函数）未被触动，今后改动仍须避开。
- `module_troops.py`、`header_troops.py`、`module_skins.py` 本次未碰；animations 第 503~514 条与合入前 main 逐条一致。

## S11 记录（2027-01-02）— 战国水军海战系统（VC 架构）与安全 P1/P2 建模整合
- 分支：`feat/s11-naval-and-safe-p1-p2`（基于 `origin/main` `fdd13bb`，零触碰五大红线文件）。
- **安全 P1/P2 建模管线**：
  - `touhou_p1_items.py`（101 件 1493 日式冷兵器与足具，剔除 8 件火枪/霰弹枪/作弊装，修复 `hit_points` 与 9 阵营挂载）。
  - `touhou_p2_scene_props.py`（239 件日式建筑与场景物件，剔除 6 件火车/现代/巫女物件，零跨 mod 触发器）。
  - `tools/deploy_priority1_2_3_migration.py` 重写为严格 BRF v1 `material` chunk 专属着色器降级器（仅改 material chunk 内非原生 shader，绝不损坏 `material` chunk 头、网格名与蒙皮着色器，并自动清理历史 P3 残留）。
- **战国水军海战系统（`vc_naval_*`）**：
  - 新增 `vc_naval_constants.py` / `vc_naval_scene_props.py` / `vc_naval_scripts.py` / `vc_naval_game_menus.py` / `vc_naval_mission_templates.py`，采用隔离槽位（`party >= 400`, `agent >= 130`, `prop >= 50`），零 WSE 指令。
  - 支持 7 大沿海港（三国、敦贺、堺、德岛、冈山、下关、博多）建造/修缮/出售 6 型战国战船（大安宅船/关船/早船/小早/勘合商船/沿岸驳船）、10 船舰队编组、营地靠岸/堺港脱困、海战船体损耗与战后俘船。
  - 新增 `tools/build_naval_collision_brf.py`（8 型既有船体 BRF 与 `bo_*` 碰撞体巡检）与 `tools/verify_vc_naval.py`。
