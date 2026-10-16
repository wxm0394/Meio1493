# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded（《Onin no Ran 重铸版》）。

## 当前状态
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
- **S5 零卡拉迪亚深度实装（动作移植、音乐替换、大地图/据点重算与场景日本化）**：**进行中（2026-10-16 启动）**。成人系统 6 项手工回归 5/6 通过（第 2 项战后俘虏成人逻辑功能缺失待补，小问题）。Day 1：K1–K6 大名换装（日式配装，走 d2026_troops.py 覆盖，不碰红线）。
- **S6 战役机制（包围网/讨伐令）**：2026-10-16 用户授权新增。包围网（实力超阈值+攻京都→全图围攻，防终盘坐牢）、讨伐令（将军/朝廷发朝敌令、势力选边站，名分系统）。走 d2026_* modmerger 层，不碰 6 文件红线。

## PROJECT_PLAN.md S0–S11 并入映射
- 两套编号并存不冲突：HANDOFF 的 S1–S6 是阶段容器，PROJECT_PLAN.md 的 S0–S11 是任务清单，按下表归位。2026-10-16 用户确认：S0–S11 不作废。
- 已完成归档：S0→S1 底座基线；S1 资产盘点→docs 三份报告；S2 装备导入→S2（`s2_done`）；S3 皮肤/发型→S3；S4 势力兵种树→S4。
- 并入 S5（待做）：S3 成人系统 6 项手工回归（待用户实机）；S5 历史领主与名媛编制（K7/K8/K9 贵族已实装，其余 6 家领主贵族配装待审计）；S6 大地图名称重划（map_new_200k_fixed 进 repo + 新地区 parties 据点分配）；S7 浴场 / S8 居馆城镇（先核实 103 场景是否已有，没有则补）；S9 成人场景重定向（待实机）。
- 并入 S6（待做）：S10 开局剧本（明应政变、足利义材复国者）。
- 发布门禁（S6 之后）：S11 百天回归验收（自动推进 100 天，rgl_log 零严重红字）。
- 已作废（被实际执行推翻）：MVP"沿用原几何形状"（map_new_200k_fixed 扩展已替代）；MVP"4–6 个势力"（已定 9 势力）。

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
| 1 | **酒馆女侍成人交互进退** | 访问任意城镇酒馆，与女服务员/招募NPC触发成人互动进入特殊场景 | 正常脱衣进入场景，交互流程正常，不报错不跳出 | `[x] 2026-10-16 用户实测通过` |
| 2 | **战后俘虏成人逻辑触发** | 战斗胜利俘获女性英雄/俘虏，触发成人选项 | 正常加载对应裸体模型，无贴图缺失 | `[ ] 未通过：功能缺失——战后菜单无成人选项，不知何时弄没了；用户定性小问题，待补` |
| 3 | **脱衣状态变身一致性 (`type += 2`)** | 角色由常服切换为裸体状态 (`skins[1]` -> `skins[3]`) | 发型、脸型、五官形变 100% 保持完全一致，不出现光头或异形 | `[x] 2026-10-16 用户实测通过` |
| 4 | **穿衣状态恢复一致性 (`type -= 2`)** | 成人场景结束退出恢复常服 (`skins[3]` -> `skins[1]`) | 正常恢复原服装，五官与头发无错位、无拉伸、无僵尸化 | `[x] 2026-10-16 用户实测通过` |
| 5 | **小腿女模型 (`calfwoman` skins[5]) 表现** | 卸除足部装备或在更衣状态下检视小腿模型 | 骨骼蒙皮贴合，无足部断裂或网格破面 | `[x] 2026-10-16 用户实测通过` |
| 6 | **男性更衣进退一致性 (`type += 2` / `-= 2`)** | 男性角色进入与退出成人场景 (`skins[0]` <-> `skins[2]`) | 男脸渲染正常，无半边白脸，胡须与发型不丢失 | `[x] 2026-10-16 用户实测通过` |

## 通用规则
1. 底座是 Dickplomacy Reloaded，玩法机制以 d2026_* modmerger 层叠加实现，不直接修改底座机制文件。S6 起经用户明确授权可新增战役机制（包围网/讨伐令等），须走 d2026_scripts.py/d2026_triggers.py，不碰 6 文件红线。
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
