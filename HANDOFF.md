# HANDOFF

## 项目
1493 明应政变 mod，基于 Dickplomacy Reloaded（《Onin no Ran 重铸版》）。

## 当前状态
- 最近完成的会话：S2
- 当前 git 标签或提交：HEAD (已完成 S0、S1、S2)
- 能否编译：是 (WRECK 1.0.0 编译通过，0 错误，0 警告)
- 能否进游戏：是 (实测渲染 799 帧无异常退出，无丢失资源与红字)

## 本次会话做了什么
- **第一批资产导入 (S2 完成)**：
  - 从《Onin no Ran》导入 37 件室町核心装备（加 `onr_` 前缀）：10 款大铠 (`onr_o_yoroi_a`~`j`)、7 款腹卷 (`onr_haramaki_*`)、龟甲腹当 (`onr_kikko_haraate_*`)、武家/公家直垂正装 (`onr_hitatare`)、8 款小袖 (`onr_kosode_*`)、5 款室町乌帽子 (`onr_samurai_eboshi`, `onr_ori_eboshi`, `onr_tateage_eboshi`, `onr_tachi_eboshi`, `onr_happuri_eboshi`)、5 款笠錣兜 (`onr_kasa_jikoro_kabuto_*`)、漆铁笼手 (`onr_kote_*`)。
  - 从《下克上》导入 34 件精选武器与日常服（加 `gk_` 前缀）：5 款太刀 (`gk_tachi_*`)、2 款野太刀 (`gk_nodachi_*`)、4 款薙刀 (`gk_naginata_*`)、4 款长枪/竹枪/袋枪/素枪 (`gk_yari_*`)、3 款和弓与箭矢 (`gk_yumi_*`, `gk_arrows_*`)、4 款町人/野良着/僧服/女性和服 (`gk_kimono_*`)、4 款阵笠与菅笠 (`gk_jingasa_*`, `gk_sugegasa`)。
  - **严格恪守红线：零铁炮、零火器弹丸、零南蛮胴、零桃形兜**。
  - 所有 71 件新装备均配置 `itp_merchandise`，保证可在各大城镇武器商、防具商处刷出并购买。
- **资源与底层构建**：
  - 复制 11 个核心 BRF 文件（`onr_armours`, `onr_hitatare`, `onr_costumesTrig1/2`, `onr_Kabuto_variants`, `onr_kote`, `onr_items1`, `gk_gekokujo_weapons`, `gk_gekokujo_clothes`, `gk_gekokujo_helmets_kasa`, `gk_bogmir`）及 120 余张贴图。
  - 在 `Meio1493/module.ini` 中规范注册全部 BRF 资源。
  - 经全量校验，71 件装备所引用的全部 3D 网格模型在资源库中 100% 存在（0 缺失）。
- **工程化挂起**：创建 `PROJECT_PLAN.md` 并在 IDE 右侧面板常驻挂起。

## 改动的文件
- `meio_s2_items.py`: S2 装备数据模块（新增）
- `build_s2_assets.py`: S2 资产构建与提取工具（新增）
- `generate_s2_items.py`: S2 装备生成脚本（新增）
- `module_items.py`: 在 items_end 之前安全注入 S2 装备列表
- `module.ini`: 登记 11 个外来 BRF 资源包
- `docs/PROJECT_PLAN.md`: 完整研发与路线图文档（新增）
- `HANDOFF.md`: 状态同步更新

## 未完成或下一步
- 下一步：**会话 S3**（成人系统和皮肤置换机制：给角色换上下克上里面的东亚皮肤和发型，其中女性使用上洛 `Gekokujo - Jouraku` 的皮肤，标记具体贴图编号）。

## 已知问题
- 暂无。所有新增装备属性正常、模型无缺失，商店购买流通管道已打通。

## 外来资产登记
| 前缀 | 来源 mod | 授权状态 | 备注 |
|---|---|---|---|
| onr_ | Onin no Ran | 1011 经典开源/重铸合规 | S2 导入大铠、腹卷、直垂、乌帽子、笠錣兜 |
| gk_ | 下克上 | 开源/自由使用 (Marty Olson 授权) | S2 导入太刀、薙刀、长枪、和弓、町人服、阵笠 |
| tp_ | Tainted Paths | 待确认 | S7 仅提取浴场网格与场景 |

## 成人内容规则（每次会话必读）
- 保留成人内容总开关
- 严禁将任何未成年角色（如 `trp_kidnapped_girl`）接入成人交互或场所

## 待核对的史实
- 1493 年大名家纹与指物替换名单（待 S4/S5 确认）
- 战国中后期女性历史人物名称替换为室町时期真实人物

## 通用规则
1. 底座是 Dickplomacy Reloaded，不改它的玩法机制，只换数据和资源。
2. 每个会话开始前先读 HANDOFF.md，结束前更新它，并 git 提交。
3. 外来资产一律加前缀（gk_ 下克上，onr_ Onin no Ran，tp_ Tainted Paths），不覆盖已有 ID。
4. 材质和着色器使用 Linux 原生渲染能接受的写法，不引入 Windows 专用着色器。
5. 每个会话结束时必须能编译通过。

## 运行故障修复记录 (2026-10-08 第二次)
- 现象：载入游戏时触发 `zsh: segmentation fault (core dumped) ./mb_warband_linux` 闪退。
- 根因：`onr_Kabuto_variants.brf` 属于《Onin no Ran》1011 时代的废弃未完成草稿（原模组 module.ini 实际未加载该文件），内部包含空字符串名称的坏材质纹理 (`get_object failed for texture: `)，导致 Linux OpenGL 引擎空指针解引用崩溃。
- 修复：从 `module.ini` 中彻底拔除 `onr_Kabuto_variants`，删除该损毁 BRF；实际所需乌帽子与笠錣兜网格由 `onr_items1.brf` 完整提供。实测启动渲染 798 帧全通，崩溃排除。
