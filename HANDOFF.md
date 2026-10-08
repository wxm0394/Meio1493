# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded（《Onin no Ran 重铸版》）。

## 当前状态
- 最近完成的阶段：S3 阶段 B（皮肤/发型/脸型资产原位追加实施完成，等待用户放行阶段 C）
- S2 验收状态：S2 阶段（78 件日式装备移植与游戏内验收）已获用户确认验收通过 (Git 标签 `s2_done`)
- 当前 git 提交：阶段 B 完成皮肤/发型/脸型资产原位追加
- 能否编译：是 (WRECK 1.0.0 编译通过，0 错误，0 语法警告)
- 能否进游戏：是 (实测启动渲染，日志正常保存，0 崩溃，0 红字)
- 资产静态预检：100% 通过 (python2 tools/verify_s3_assets.py PASS)
- 成人系统守护：100% 通过 (python2/python3 tools/guard_adult_system.py PASS)
  - 注：守卫脚本存在已知漏洞，未修（已知局限：当前脚本规则未覆盖 skins[4] undead 垫片的同步校验）

## 阶段进展概览
- **S1 基础构建**：已完成。
- **S2 日式装备移植 (78件)**：验收通过。全 78 件装备数据还原、BRF/贴图隔离及合规性预检 100% PASS，作弊与商店调试功能正常，已固化标签 `s2_done`。
- **S3 皮肤/发型/脸型原位追加 (当前阶段)**：
  - **阶段 A（只读核对）**：已完成。面部代码布局验证、148 条越界名单摸清、Dummy 垫片机制查明、女性头模与形变帧机制确认、冲突排查 0 碰撞、基线快照 `tools/s3_baseline.json` 与审计报告 `docs/s3_audit.md` 固化。
  - **阶段 B（追加实施）**：已完成。
    - BRF 与贴图：`gk_gekokujo_hair.brf`、`gk_gekokujo_faces.brf` 导入 `Resource/` 并挂接 `module.ini`；7 款 DDS 贴图与法线放入 `Textures/`。
    - 发型末尾追加：男发 15 款（追加至 skins[0] 与 skins[2]，总数 21 -> 36）；女发 9 款（追加至 skins[1]、skins[3]、skins[5]，总数 16 -> 25，暂缓 3 款未确认女发）。
    - 脸部材质末尾追加：男脸 3 款（追加至 skins[0] 与 skins[2]，总数 20 -> 23）；女脸 4 款（追加至 skins[1]、skins[3]、skins[5]，总数 5 -> 9）。
    - 预检与编译：`verify_s3_assets.py` 静态扫描 100% 通过，`compile.py` 0 错误，成人红线守卫 100% 通过。
  - **阶段 C（前后对比与校验）**：待执行。运行对比脚本生成 `docs/s3_diff.md`，严格断言变化集仅且仅有预期的 14 条越界回环记录。
  - **阶段 D（交接清单）**：待执行。生成游戏内捏人可用范围及 NPC 解析报告。
- **S4 兵种树构建与装备分发**：后续阶段（包含 1493 势力兵种树、日式装备分发、面容代码规划）。
- **S5 领主与历史人物配置**：后续阶段（包含大名/领主剔除与重设，剔除已故畠山政长等）。

## 外来资产登记表
| 前缀 / 资源项 | 来源 mod | 授权状态 | 备注与导入状态 |
|---|---|---|---|
| `onr_` | Onin no Ran | 1011 经典开源/重铸合规 | S2 导入大铠、腹卷、直垂、乌帽子、笠錣兜、草鞋 (44 件) |
| `gk_` (装备) | 下克上 (Gekokujo) | 开源/自由使用 (Marty Olson 授权) | S2 导入太刀、薙刀、长枪、和弓、町人服、阵笠 (34 件) |
| `gk_gekokujo_hair` (男发 15 款) | 下克上 (Gekokujo) | 开源/自由使用 (Marty Olson 授权) | S3 导入 15 款男性发型网格 (原生 hair_blonde 材质) |
| `gk_gekokujo_hair` (女发 9 款) | 下克上 (Gekokujo) | 开源/自由使用 (Marty Olson 授权) | S3 导入 9 款标准女性发型 (gekokujo_woman_hair_1~9) |
| `gekokujo_woman_hair_ren` | 下克上 (Gekokujo) | **来源待确认** | S3 暂缓导入，未加入 module_skins |
| `gekokujo_woman_hair_corean` | 下克上 (Gekokujo) | **来源待确认** | S3 暂缓导入，未加入 module_skins |
| `gekokujo_woman_hair_coolsims` | 下克上 (Gekokujo) | **来源待确认** | S3 暂缓导入，未加入 module_skins |
| `gk_gekokujo_faces` (脸部材质 7 款) | 下克上 (Gekokujo) | 开源/自由使用 (Marty Olson 授权) | S3 导入 3 男 + 4 女东亚脸模材质与贴图 |
| `tp_` | Tainted Paths | 待确认 | S7 仅提取浴场网格与场景 |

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
