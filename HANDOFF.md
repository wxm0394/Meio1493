# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded（《Onin no Ran 重铸版》）。

## 当前状态
- 最近完成的阶段：S3 女脸修复与收尾完成（措辞修正对齐、OpenBRF 流式头模拓扑与 UV 解析验证、物理偏移标定、路径 B 方案详述、验证清单表格化，等待用户审查放行，不进阶段 D）
- S2 验收状态：S2 阶段（78 件日式装备移植与游戏内验收）已获用户确认验收通过 (Git 标签 `s2_done`)
- 当前 git 提交：S3 女脸修复与收尾完成
- 能否编译：是 (WRECK 1.0.0 编译通过，0 错误，0 语法警告)
- 能否进游戏：是（捏人/捏脸功能可用，发型正确应用；女性头模 UV 差异及替代方案已就绪，待选定路径）
- 资产静态预检：100% 通过 (python2 tools/verify_s3_assets.py PASS)
- 成人系统守护：100% 通过 (python2/python3 tools/guard_adult_system.py PASS，已覆盖 0/2/4、1/3/5 全种族强一致性)
- 头模流式验证：100% 通过 (python3 tools/verify_brf_heads.py PASS，底座与上洛 UV 最大差 0.00000000)


## 阶段进展概览
- **S1 基础构建**：已完成。
- **S2 日式装备移植 (78件)**：验收通过。全 78 件装备数据还原、BRF/贴图隔离及合规性预检 100% PASS，作弊与商店调试功能正常，已固化标签 `s2_done`。
- **S3 皮肤/发型/脸型原位追加 (当前阶段)**：
  - **阶段 A（只读核对）**：已完成。面部代码布局验证、148 条越界名单摸清、Dummy 垫片机制查明、女性头模与形变帧机制确认、冲突排查 0 碰撞、基线快照 `tools/s3_baseline.json` 与审计报告 `docs/s3_audit.md` 固化。
  - **阶段 B（追加实施）**：已完成。
    - BRF 与贴图：`gk_gekokujo_hair.brf`、`gk_gekokujo_faces.brf` 导入 `Resource/` 并挂接 `module.ini`；补全 7 款高龄 aging 贴图 (`*OLD.dds`, `*_aged.dds`) 与法线贴图放入 `Textures/`。
    - 发型末尾追加：男发 15 款（追加至 skins[0]、skins[2]、skins[4]，总数 21 -> 36）；女发 9 款（追加至 skins[1]、skins[3]、skins[5]，总数 16 -> 25，暂缓 3 款未确认女发）。
    - 脸部材质末尾追加：男脸 3 款（追加至 skins[0]、skins[2]、skins[4]，总数 20 -> 23）；女脸 4 款（追加至 skins[1]、skins[3]、skins[5]，总数 5 -> 9）。
    - 预检与编译：`verify_s3_assets.py` 静态扫描 100% 通过（动态核验 core_shaders.brf 与全部贴图），`compile.py` 0 错误，成人红线守卫 100% 通过。
  - **阶段 C（前后对比与补强校验）**：已完成。
    - 全量 3087 组面部代码覆盖核对完毕（有效 2824 组 + 零值占位 263 组），263 组零值占位兵种补解码后变化量为 0。
    - 在“取模/截断两种假设，真实行为待游戏内实测”下，变化集合严格封闭在预期的 14 条越界回环记录（12 女脸 5/6、1 女发 16、1 男脸 32），报告更新至 `docs/s3_diff.md`。
    - 核验 `skins.txt` 顺序与数量 100% 一致。
    - 女脸头模拓扑核查完成（234 顶点 Native 头模 vs 824 顶点高卢头模），色值 100% 对齐原版，报告写入 `docs/s3_female_face_check.md`。
  - **阶段 D（交接清单）**：待执行。停下等待用户审查放行，不擅自进入。
- **S4 兵种树构建与装备分发**：后续阶段（包含 1493 势力兵种树、日式装备分发、面容代码规划）。
- **S5 领主与历史人物配置**：后续阶段（包含大名/领主剔除与重设，剔除已故畠山政长等）。

## S3 待游戏内验证清单
| 项目 | 操作 | 预期 | 实测结果 |
|---|---|---|---|
| **捏人界面翻看女脸** | 开启新游戏进入捏人界面，选择女性，逐张翻看全部 9 款女脸贴图 (前 5 款高卢 + 后 4 款现 Gekokujo) | 确认前 5 款正常，记录后 4 款外星人变形表现 (供决定是否执行路径 B) | |
| **进退成人场景一致性** | 任意方式触发成人场景 (脱衣触发 `type += 2`)，交互完毕退出场景 (穿衣恢复 `type -= 2`) | 退出后角色发型、脸型、胡须 100% 保持不变，不出现光头、异形或僵尸 (验证 0/2/4 与 1/3/5 镜像对齐) | |
| **Galeas 外观抽检** | 作弊传送至沙瑞兹 (Shariz) 酒馆，检视常驻赎金经纪人 Galeas (男，脸贴图索引 32) | 面部发型正常回环为东亚男脸，无红字报错 | |
| **Lady Tuan 外观抽检** | 按 Q 在角色列表查询库吉特汗国 (kingdom_3) 贵妇 Lady Tuan 当前城堡，前往大厅检视 (女，脸贴图索引 5) | 面部正常承接东亚女脸第 1 款，无红字报错 | |
| **魅力红字报错排查** | 进入酒馆搭讪或与异性领主/NPC 对话，触发 `roll_for_charisma` 与 `dplmc_store_is_female_troop_1_troop_2` | 控制台无 `SCRIPT ERROR: Invalid Troop ID: -100000` 红字输出 | |
| **Quick String 越界排查** | 大地图扎营等待 24~48 小时，等待每日/每周触发器及 Simple Trigger 134 执行 | 控制台无 `SCRIPT ERROR: Invalid Quick String ID: 4519` 红字输出 | |
| **女脸修复路线决策** | 阅读 `docs/s3_female_face_check.md`，确认选定路径 A (降维回 Native 234 顶点头模) 或路径 B (保持 824 顶点头模并替换为上洛 4 款贴图) | 选定后放行后续阶段修改，严禁擅自提前修改数据 | |

## 外来资产登记表
| 前缀 / 资源项 | 来源 mod | 授权状态 | 备注与许可原文路径 |
|---|---|---|---|
| `onr_` | Onin no Ran | 待核实 | 许可路径: `Modules/Onin no Ran/Onin no Ran Readme.txt` (S2 导入 44 件装备) |
| `gk_` (装备) | 下克上 (Gekokujo) | 待核实 | 许可路径: `Modules/gekokujo/README/gekokujo-readme.txt` (S2 导入 34 件装备) |
| `gk_gekokujo_hair` (男发 15 款) | 下克上 (Gekokujo) | 待核实 | 许可路径: `Modules/gekokujo/README/gekokujo-readme.txt` (S3 导入 15 款男发) |
| `gk_gekokujo_hair` (女发 9 款) | 下克上 (Gekokujo) | 待核实 | 许可路径: `Modules/gekokujo/README/gekokujo-readme.txt` (S3 导入 9 款女发) |
| `gekokujo_woman_hair_ren` | 下克上 (Gekokujo) | 待核实 | 许可路径同上；S3 暂缓导入，未加入 module_skins |
| `gekokujo_woman_hair_corean` | 下克上 (Gekokujo) | 待核实 | 许可路径同上；S3 暂缓导入，未加入 module_skins |
| `gekokujo_woman_hair_coolsims` | 下克上 (Gekokujo) | 待核实 | 许可路径同上；S3 暂缓导入，未加入 module_skins |
| `gk_gekokujo_faces` (脸模 7 款) | 下克上 (Gekokujo) | 待核实 | 许可路径: `Modules/gekokujo/README/gekokujo-readme.txt` (S3 导入 3 男 + 4 女脸模及 7 款 OLD/aged 贴图) |
| 上洛脸部贴图 (待选方案 B) | 上洛 (Gekokujo - Jouraku) | 允许复用 | 许可路径: `Modules/Gekokujo - Jouraku/README/gekokujo-readme.txt` (行 344-350，自由使用且无需授权，需注明出处) |
| `tp_` | Tainted Paths | 待核实 | S7 仅提取浴场网格与场景，许可待核实 |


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
