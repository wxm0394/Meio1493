# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded（《Onin no Ran 重铸版》）。

## 当前状态
- 最近完成的阶段：S3 阶段 A（皮肤/发型/脸型资产原位追加只读核对完成，等待用户确认放行阶段 B）
- 当前 git 提交：S3 阶段 A 只读核对完成 (已打标签 s2_done)
- 能否编译：是 (WRECK 1.0.0 编译通过，0 错误，0 语法警告)
- 能否进游戏：是 (实测启动渲染，日志正常保存，0 崩溃，0 红字)
- 成人系统守护：100% 通过 (python2/python3 tools/guard_adult_system.py PASS)

## 本次会话完成工作 (S2 阶段 0 ~ 阶段 3)

### 阶段 0：数据源与回归测试
- **环境确认**：确认本机 Linux (Kali) 环境下 Mono 无法运行 WPF 界面程序 `Decomp.exe`（缺 `PresentationFramework`）。依据官方差异报告与 `process_items.py` 写入规范，编写独立逆向还原脚本 `tools/parse_items.py`。
- **回归测试**：以 `native_1010/Native/item_kinds1.txt` 经 `convert_1011_to_wb.py` 转换为 v3 后还原，与 `native_1010/ModuleSystem/module_items.py` 源码进行全维度对比。
  - 条目数：433 / 433 (100% 一致)
  - 价格、重量、护甲、伤害、速度、射程：全部 100% 一致
  - 差异项：仅 2 项（`spear_e_2-5m` 的 `-` 替换为 `_`，`sword_viking_1` 剑鞘空格规整），完全符合编译器标准行为（<= 3 项限制）。产出报告 `reports/s2_items_regression.md`。
- **全量还原**：从《Onin no Ran》移植版 `item_kinds1.txt` 成功还原全部 471 件装备，产出 `tools/onr_items_raw.py`。

### 阶段 1：候选清单筛选
- 依据 S2 核心精选池建立完整候选映射表：涵盖大铠 (10 款)、腹卷 (7 款)、直垂与小袖 (9 款)、乌帽子与笠錣兜 (10 款)、足具草鞋/胫当 (8 款)、和式武器 (20 款，恪守零铁炮红线)、阵笠与和服 (14 款)。
- 产出完整映射报告 `reports/s2_candidates.md`（含 5 项待用户审阅确认项）。

### 阶段 2：资源子集与碰撞报告
- 提取并隔离所需 BRF（全部添加 `onr_` 与 `gk_` 前缀，严格登记至 `module.ini`）。
- **关键缺陷定位与修复**：解决此前阵笠/菅笠灰模无贴图问题——补充复制并登记材质依赖包 `gk_gekokujo_helmets.brf` 及 `gekokujo_headwrap*.dds`。
- 全量碰撞扫描：所选网格、材质与贴图与 Native 1.174 及 Meio1493 底座进行比对，碰撞数均为 0。产出 `reports/s2_collision.md`。

### 阶段 3：小样试验 (当前停驻点)
- **范围常量审计**：通读 `module_constants.py` 中 10 类物品范围常量，证明末尾注入对贸易、食物、书籍、战马闭合区间 0 影响；通过在 `items_end` 前注入，确保 `all_items_end` 完整覆盖。产出 `reports/s2_item_ranges.md`。
- **试验小样注入**：在独立文件 `onr_items.py` 注入 3 件代表性装备：
  1. 大铠：`onr_o_yoroi_a` (`O-Yoroi`)
  2. 头盔：`onr_samurai_eboshi` (`Samurai Eboshi`)
  3. 长柄武器：`gk_naginata_1` (`Naginata`)
- **编译与自测**：WRECK 1.0.0 编译 0 错误，Linux 原生游戏引擎加载无崩溃。

## 改动的文件
- `tools/parse_items.py`: 物品反向还原工具（新增）
- `tools/onr_items_raw.py`: Onin no Ran 还原数据（新增中间产物）
- `onr_items.py`: S2 小样试验数据模块（新增）
- `module_items.py`: 注入 `onr_items`（修改）
- `module.ini`: 补全 `gk_gekokujo_helmets` 资源（修改）
- `reports/s2_items_regression.md`: 回归测试报告（新增）
- `reports/s2_candidates.md`: 候选清单报告（新增）
- `reports/s2_collision.md`: 资源碰撞审计报告（新增）
- `reports/s2_item_ranges.md`: 物品范围常量影响报告（新增）
- `HANDOFF.md`: 状态同步更新


### 修复记录（小样物品无法调出排查）：
1. **作弊菜单分页问题**：原版 `cheat_find_item` 默认只展示 0-95 号物品（战马/面包）。小样装备位于 875-877，在菜单中增加了【直达新增日式装备范围】选项，并在营地行动与作弊菜单增加了【直接放入背包】一键测试按钮。
2. **商店阵营归属缺失**：Warband 的 `troop_add_merchandise_with_faction` 依赖物品元组第 10 项阵营列表。原小样数据缺少阵营列表导致全阵营商人不刷。已补齐 `all_kingdoms` 与 `abundance(100)`，并在城镇集市增加了【立即刷新武器/防具店】按钮。
3. **module.ini 资源次序**：纠正 `gk_gekokujo_helmets` 须先于 `gk_gekokujo_helmets_kasa` 加载。

## 当前完成状态
- **S2 收尾与标签确立**：修复 5 款兜盔 `itp_fit_to_head` 残留标志，全 78 件装备合规性预检 100% PASS，打入标签 `s2_done`。
- **S3 阶段 A（只读核对）完成 (当前停驻点)**：
  - A1: 面部代码双算法 20/20 验证 100% PASS；澄清全库物理记录 3087 组 vs 有效面部代码 2824 组 (2320 男 + 504 女，排除 263 条零值占位)；生成 148 条越界名单。
  - A2: 对比 `skins[0]` 与 `skins[4]` 5 个列表，证明 100% 相同且源码注释明确为 Dummy Spacer 同源垫片，建议保持 B1 规则仅追加 skins[0] 与 skins[2]。
  - A3: 确认 `corprus_female_head` 4 个变形帧与 43 滑块按需绑定运行机理，保持 4 个 keys 不变零风险。
  - A4: 列出 27 款发型与 4+4 脸部材质清单，扫描 229 个活跃 BRF 与 Textures 碰撞均为 0，查明底座 `early_load.brf` 已自带 `manface_asian1~3`。
  - A5: 生成基线快照 `tools/s3_baseline.json`，产出完整审计报告 `docs/s3_audit.md`。

## 未完成或下一步
- **等待用户审查并放行 S3 阶段 B**（追加资产至 module_skins.py、复制 BRF/贴图加 gk_ 前缀、挂接 module.ini）。
- 阶段 B 完成后产出 `docs/s3_diff.md` 前后对比报告。
- 阶段 D 交接清单（游戏内捏人范围与 NPC 对比清单）。

## 外来资产登记
| 前缀 | 来源 mod | 授权状态 | 备注 |
|---|---|---|---|
| onr_ | Onin no Ran | 1011 经典开源/重铸合规 | S2 导入大铠、腹卷、直垂、乌帽子、笠錣兜、草鞋 |
| gk_ | 下克上 | 开源/自由使用 (Marty Olson 授权) | S2 导入太刀、薙刀、长枪、和弓、町人服、阵笠 |
| tp_ | Tainted Paths | 待确认 | S7 仅提取浴场网格与场景 |

## 通用规则
1. 底座是 Dickplomacy Reloaded，不改它的玩法机制，只换数据和资源。
2. 每个会话开始前先读 HANDOFF.md，结束前更新它，并 git 提交。
3. 外来资产一律加前缀（gk_ 下克上，onr_ Onin no Ran，tp_ Tainted Paths），不覆盖已有 ID。
4. 材质和着色器使用 Linux 原生渲染能接受的写法，不引入 Windows 专用着色器。
5. 每个会话结束时必须能编译通过。
6. 测试菜单开关 `ONR_DEBUG_MENUS` (在 `module_constants.py`)：发布前必须保持 0。

## 成人系统红线清单 (引自 s3_investigation.md)
| 文件 | 保护级别 | 红线规则与绝对禁忌 |
|---|---|---|
| `header_troops.py` | **绝对不可碰** | 严禁修改 `tf_` 基础标志位及 `troop_type_mask` (0x0F) |
| `module_skins.py` | **禁止增删种族条目** | 保持现存 6 个 Skin (0~5) 顺序与骨骼网格完全不变，严禁增加下标 6/7 (否则退出成人场景将被减2变为僵尸或异形) |
| `module_mission_templates.py` | **禁改脱衣/退场逻辑** | 严禁触动成人触发器内的 `type += 2` 与 `type -= 2` 算术块 |
| `module_scripts.py` | **禁改性别判断函数** | 严禁改动 `script_cf_dplmc_troop_is_female` 等奇偶模除逻辑 |
| `module_troops.py` | **兵种类型严格受控** | 所有日式兵种与领主一律使用 `tf_male` (0) 或 `tf_female` (1)，绝不分配其它数值 |
