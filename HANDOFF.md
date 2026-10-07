# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded。

## 当前状态
- 最近完成的会话：S1
- 当前 git 标签或提交：HEAD (已完成 S0 与 S1)
- 能否编译：是 (WRECK 1.0.0 稳定编译通过，保持 0 错误)
- 能否进游戏：是 (底座资源与 txt 配置均就绪)

## 本次会话做了什么
- 完成 S1 只读素材盘点，严格不修改任何代码与游戏资源。
- 深度比对下克上 (1.158 Native) 与 Dickplomacy Reloaded 底座架构差异，揭示了 Faction Slots 跨度上限隐患（原版 10 势力上限，决定了当前版本必须收敛在 4-6 个势力）。
- 完成下克上 596 件物品、787 个场景、1213 个场景道具、45 件指物的全量分类与 1493 年（室町后期）时代适用性审查。
- 逆向解析 Tainted Paths 二进制场景 `scn_public_bath.sco`，精确提取出浴场所依赖的全部 19 种道具与 37 个放置实例（其中仅 9 种为 TP 自定义道具）。
- 完成两端女性角色与 NPC 清查，确立未成年保护边界（隔离 `trp_kidnapped_girl`，筛选出 48 名成年妓女 NPC）。
- 明确下克上授权（原作者 Marty Olson 声明自由使用及代码衍生许可）与 Tainted Paths 授权现状。
- 在 `docs/` 输出三份标准化交付文档：`GAP_REPORT.md`、`MERGE_RISKS.md`、`LICENSE_NOTES.md`。

## 改动的文件
- `docs/GAP_REPORT.md`: 六类素材缺口与年代对照报告（新增）
- `docs/MERGE_RISKS.md`: 合并风险与 Linux 着色器避坑指南（新增）
- `docs/LICENSE_NOTES.md`: 模组资产授权与署名记录（新增）
- `HANDOFF.md`: 状态同步更新

## 未完成或下一步
- 下一步：会话 S2（第一批资产导入：太刀、薙刀、长枪、弓，胴丸/腹卷类盔甲，乌帽子、阵笠，日常服装；严禁铁炮；前缀 `gk_`；Linux 材质修复）。

## 已知问题
- 1493 年背景严重缺乏公家（公卿朝廷服装、十二单）专门服饰，初期需用高等级僧袍/直垂进行替代过渡。
- Tainted Paths 资源若引入 Windows 专有 `cwe_shaders` 会引发 Linux 下 SIGBUS/崩溃，S7 导入道具时必须剥离该 shader。

## 外来资产登记
| 前缀 | 来源 mod | 授权状态 | 备注 |
|---|---|---|---|
| gk_ | 下克上 | 开源/自由使用 (Marty Olson 授权) | S2 起分批导入 |
| tp_ | Tainted Paths | 未找到公开开源协议 | S7 仅提取浴场相关网格与场景 |

## 成人内容规则（每次会话必读）
- 保留成人内容总开关
- 严禁将任何未成年角色（如 `trp_kidnapped_girl`）接入成人交互或场所

## 待核对的史实
- 1493 年大名家纹与指物替换名单（待 S4/S5 确认）
- 战国中后期女性历史人物名称替换为室町时期真实人物

## 通用规则
1. 底座是 Dickplomacy Reloaded，不改它的玩法机制，只换数据和资源。
2. 每个会话开始前先读 HANDOFF.md，结束前更新它，并 git 提交。
3. 外来资产一律加前缀（gk_ 下克上，tp_ Tainted Paths），不覆盖已有 ID。
4. 材质和着色器使用 Linux 原生渲染能接受的写法，不引入 Windows 专用着色器。
5. 每个会话结束时必须能编译通过。

## 运行故障修复记录 (2026-10-08)
- 现象：启动游戏报 `Error: Unable to open Modules/Meio1493/map.txt` 并跳出。
- 根因：`map.txt`、`game_variables.txt`、`game_variables_pop.txt` 属于非源码编译生成的静态预制数据，在初次建立基线复制资产时遗漏。
- 修复：从底座同步补齐上述 3 个文件；将 `~/.mbwarband/last_module_warband` 默认指向 `Meio1493`；经测试引擎加载通过。
