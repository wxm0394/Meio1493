# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded（《Onin no Ran 重铸版》）。

## 当前状态
- **S4 第二轮外观修整与调查状态**：
  - **脸码与黑发锁定**：彻底解决金发与欧美脸问题。通过解析战团 256-bit 脸码位段，将细川兵种的 `skin` 锁定在东亚男脸区间 `[20, 22]`，发色绑定深褐黑/墨黑（`[0, 1]`），细分足轻（年轻无须）与武士（成熟微须）两组变体（`docs/s4_face_policy.md`），形变键严格落入 `[2, 5]`。
  - **营地招募菜单修复**：解除 `camp_recruit_hosokawa` 对 `$cheat_mode` 的条件限制，改为无条件显示，确保新开档测试可直接招募 5 名细川足轻。
  - **战马调查输出**：完成 `docs/s4_horses_candidates.md`。核实 Onin no Ran 的 3 款高品质日式战马（`dragon_horse`, `deer_horse`, `samurai_horse`）物理已随 `onr_items1.brf` 导入库内且纹理齐全，为零资产引入风险的现成候选；完成了对比 Native 与 Gekokujo 的数值体系设计。
  - **势力规划输出**：完成 `docs/s4_faction_plan.md`。针对 9 王国仅剩 2 个空槽的底层约束，规划了“越中公方/足利义材正统幕府派”与“周防大内氏/大内义兴西国霸主”两大王国；严格标注史实考据（畠山政长已于 1493 年 4 月切腹，足利义澄政变时名足利义遐）。
  - **功能可行性调查输出**：完成 `docs/s4_feature_feasibility.md`。逆向确认士气溃逃核心为 `script_decide_run_away_or_not`（改动对成人系统 0 影响）；证实动作表 503~514 为成人系统专用动作插槽，严禁整包覆盖 actions.txt，必须采用 `module_animations.py` 原位替换；提取了 East1135 东方弓拉弓动作（`anim_human_ready_bow1` in `llqsbrf.brf`）。
- **用户实测反馈状态**：
  - 用户反馈游戏内检查一切正常（2026-10-09）。
  - 确认因改动了兵种树与派系配置，老存档不兼容（符合 Warband 引擎机制，测试需新开档）。
  - Recruit 菜单此前因挂在 cheat_mode 未直接显示的问题已于本轮修复。
- **当前生效女性脸模体系**：East1135 28 键 `female_head_diaochan` 东方女性脸模体系（形变键 28、女脸贴图 9 款 `face_01`~`face_09`、发型 25 款、睫毛 0 款；男性使用 `male_head`，28 键、36 款男脸、23 款发型、5 款胡须）。
- **着色器降级与资产隔离**：全局 6 个 BRF 文件的 84 处 `faceshader_high_specular` 安全降级为 `faceshader`；12 世纪男性资源等长重命名隔离；补全黑发法线贴图组。
- **S2 验收状态**：S2 阶段（78 件日式装备移植与游戏内验收）已获用户确认验收通过（Git 标签 `s2_done`）。
- **编译与运行状态**：WRECK 1.0.0 编译通过（0 错误，0 语法警告）；静态校验 `tools/verify_s4_slice.py` 100% 通过。
- **红线自动化守卫**：100% 通过（`python3 tools/guard_adult_system.py` PASS，5 组负向反向测试 100% 拦截）。

## 曾尝试但未采用的方案
- **上洛 FCO 头模系统**：头模 `corprus_female_head` / `FCO_corprus_female_head`（829 顶点），21 键 / 27 键，Cokjan 14 款 / 5 款女脸贴图，带假睫毛。因贴图风格偏现代油腻且睫毛材质在 Linux OpenGL 下容易丢贴图白模，已废弃。
- **战团原版女脸系统**：头模 `female_head`（234 顶点），4 键形变滑块，原版 5 款欧美贴图。因模型面数过低且五官完全西化，不契合日本战国题材，已废弃。

## 阶段进展概览
- **S1 基础构建**：已完成。
- **S2 日式装备移植 (78件)**：已完成。全 78 件装备数据还原、BRF/贴图隔离及合规性预检 100% PASS，作弊与商店调试功能正常，已固化标签 `s2_done`。
- **S3 皮肤/发型/脸型原位追加**：已完成。
- **S4 1493 势力与兵种树**：
  - **阶段 A（只读调查）**：已完成，输出详尽调查报告 `docs/s4_investigation.md`。
  - **阶段 B（细川家最小切片实装）**：已完成，实装细川家 6 阶 9 兵种树及作弊测试入口，编译与验证 100% 通过，输出 `docs/s4_slice_report.md`。
  - **阶段 C（用户游戏内验证与反馈）**：用户实测通过，进游戏正常。
  - **第二轮（外观修整 + 战马/势力/功能调查）**：已完成。脸码黑发修整与营地菜单更新实装落地；输出 `docs/s4_face_policy.md`、`docs/s4_horses_candidates.md`、`docs/s4_faction_plan.md`、`docs/s4_feature_feasibility.md`。
- **S5 领主与历史人物配置**：后续阶段（包含大名/领主剔除与重设，剔除已故畠山政长等）。


## 外来资产登记表
| 前缀 / 资源项 | 来源 mod | 授权状态 | 备注与许可原文路径 |
|---|---|---|---|
| `onr_` | Onin no Ran | 待核实 | 许可路径: `Modules/Onin no Ran/Onin no Ran Readme.txt` (S2 导入 44 件装备) |
| `gk_` (装备) | 下克上 (Gekokujo) | 待核实 | 许可路径: `Modules/gekokujo/README/gekokujo-readme.txt` (S2 导入 34 件装备) |
| `gk_gekokujo_hair` (男发 15 款) | 下克上 (Gekokujo) | 待核实 | 许可路径: `Modules/gekokujo/README/gekokujo-readme.txt` (S3 导入 15 款男发) |
| `gk_gekokujo_hair` (女发 9 款) | 下克上 (Gekokujo) | 待核实 | 许可路径: `Modules/gekokujo/README/gekokujo-readme.txt` (S3 导入 9 款女发) |
| `gk_gekokujo_faces` (男脸 3 款) | 下克上 (Gekokujo) | 待核实 | 许可路径: `Modules/gekokujo/README/gekokujo-readme.txt` (S3 导入 3 款男脸贴图) |
| `meshes_face_gen2.brf` (`female_head_diaochan`) | 东方1135 (East1135 v1.3) | **待确认** (详见 `docs/license_east1135.md`) | 作者: 石锤部落；许可原文见 `docs/license_east1135.md`；协议限定子MOD，跨MOD借用待正式报备确认；男性材质已隔离 |
| `face_01.dds` ~ `face_09.dds` (9 款) | 东方1135 (East1135 v1.3) | **待确认** (详见 `docs/license_east1135.md`) | 512×512 DXT1 东方女性脸贴图，许可状态同上 |
| `face_01o.dds` | 东方1135 (East1135 v1.3) | **待确认** (详见 `docs/license_east1135.md`) | 512×512 DXT1 东方女老龄法线贴图，许可状态同上 |
| `hair_black*.dds` (5 款) | 东方1135 (East1135 v1.3) | **待确认** (详见 `docs/license_east1135.md`) | 黑发法线贴图组，许可状态同上 |
| `tp_` | Tainted Paths | 待核实 | S7 仅提取浴场网格与场景，许可待核实 |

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
