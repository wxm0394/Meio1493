# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded。

## 当前状态
- 最近完成的会话：S0
- 当前 git 标签或提交：phase0_baseline
- 能否编译：是 (WRECK 1.0.0 via Python 2.7.18 编译通过，0 错误，若干 unused local 变量通知)
- 能否进游戏：是 (模块结构完备，待用户在 GUI 下加载 Meio1493 验证开局推进 10 天与存读档)

## 本次会话做了什么
- 从 Dickplomacy Reloaded2026 完整克隆 module system 源码到 `Meio1493/Meio1493_source/`。
- 将成品模块中非源码资产（Data, languages, main.bmp, Music, Resource, SceneObj, Sounds, Textures）同步复制至新模块目录。
- 更新 `module_info.py` 将 `export_dir` 导出路径配置为 `"../"`。
- 更新 `module.ini` 中 `module_name = Meio1493`。
- 确立编译流水线规范：因 Dickplomacy Reloaded 包含 WRECK 语法扩展（如 `AGGREGATE` 类型），必须使用 WRECK 编译器（`python2 compile.py`）进行构建。
- 编译通过并完成全部 30+ 项 txt 文件及 ID_*.py 的生成与校验。
- 初始化 git 仓库，创建 `.gitignore`，编写 `HANDOFF.md`，提交并打标签 `phase0_baseline`。

## 改动的文件
- `module_info.py`: 将 export_dir 指向 `../`
- `module.ini`: 更新 module_name 为 Meio1493
- `build_module.sh`: 适配 Linux 下 python2
- `.gitignore`: 增加对 *.pyc, _build_output/, *.log 等的忽略规则
- `HANDOFF.md`: 初始化工程交接文档

## 未完成或下一步
- 下一步：会话 S1（素材盘点与缺口表，只读不改代码）。
- 用户手动进入游戏验证：启动器选择 `Meio1493`，进游戏开局在大地图推进约 10 天，存读档验证底座稳定性。

## 已知问题
- 原版 `build_module.sh` 调用原版 process_items.py 时会因 WRECK 专有 `AGGREGATE` 语法报类型错误；必须统一调用 `python2 compile.py` 进行 WRECK 编译。

## 外来资产登记
| 前缀 | 来源 mod | 授权状态 | 备注 |
|---|---|---|---|
| gk_ | 下克上 | 待确认 | 暂未导入 |
| tp_ | Tainted Paths | 待确认 | 暂未导入 |

## 成人内容规则（每次会话必读）
- 保留成人内容总开关

## 待核对的史实
- 暂无

## 通用规则
1. 底座是 Dickplomacy Reloaded，不改它的玩法机制，只换数据和资源。
2. 每个会话开始前先读 HANDOFF.md，结束前更新它，并 git 提交。
3. 外来资产一律加前缀（gk_ 下克上，tp_ Tainted Paths），不覆盖已有 ID。
4. 材质和着色器使用 Linux 原生渲染能接受的写法，不引入 Windows 专用着色器。
5. 每个会话结束时必须能编译通过。
