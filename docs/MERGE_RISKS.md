# 下克上、Tainted Paths 与 Dickplomacy Reloaded 合并风险评估 (MERGE_RISKS)

本评估按**严重程度从高到低**排列，针对从 S0 到 S11 整个移植生命周期中的技术风险进行穿透分析与规避指引。

---

## 风险等级 1：材质与着色器在 Linux 原生环境下的渲染崩溃 (致命级)
- **风险描述**：
  - Tainted Paths 模块大量使用了 Windows DirectX 专用的 `cwe_shaders.fx` 以及带半透明标志（alpha blending / specular flags）的复杂材质。
  - 在 Linux 原生（`mb_warband_linux`）环境的 OpenGL 渲染管线下，一旦加载 Windows 专有着色器或非法透明标志，会导致：
    1. 进场景瞬间发生 SIGBUS 或 Segmentation Fault 崩溃；
    2. 模型呈现全白、全黑或完全隐形；
    3. 堆内存双重释放（double free / invalid size）。
- **规避与修复方案（执行 1867 方案）**：
  - 严禁向 `module.ini` 引入 `cwe_shaders` 等外部 fxo 资源。
  - 所有新引入的 BRF 资源文件，必须检查 Material 的 Shader 设置：统一修改为原生支持的 `diffuse_shader` 或 `specular_shader`。
  - 去除不必要的 Render Flags（如透明度标志 `0x40` 等），保留纯漫反射贴图。

---

## 风险等级 2：势力扩充导致的 Slot 内存越界踩踏 (破坏级)
- **风险描述**：
  - 原版 Native 及 Dickplomacy Reloaded 预留的势力槽位（Faction Slots）按照 6~10 个势力设计：
    - `slot_faction_truce_days_with_factions_begin = 120`
    - `slot_faction_provocation_days_with_factions_begin = 130`
    - `slot_faction_war_damage_inflicted_on_factions_begin = 140`
    - `slot_faction_sum_advice_about_factions_begin = 150`
  - 下克上原版拥有 20+ 个大名势力，其 Module System 将上述槽位区间强制重分配到了 300~400。
  - 若在 Dickplomacy 底座上无节制增加势力超过 10 个，会导致势力间外交数据相互覆盖，引发逻辑死循环或战事判断错乱。
- **规避方案**：
  - **严格遵守最小版规则：控制初始势力在 4 到 6 个主要势力**（如：细川氏、畠山氏、大内氏、山名氏、六角氏），完全处于 120~129 安全区间内。
  - 绝对不直接复制 Gekokujo 的 `module_constants.py` 势力 slot 定义，保持 Dickplomacy 原生体系。

---

## 风险等级 3：Tainted Paths 场景缺少 Prop 导致红字与场景加载失败 (阻断级)
- **风险描述**：
  - Tainted Paths 的 `scn_public_bath.sco` 是二进制场景文件，内部硬编码引用了特定 `spr_*` 字符串。
  - 若场景引用的 prop 在 `module_scene_props.py` 中未登记，或者登记的 mesh 在 BRF 中不存在，游戏在加载场景时会抛出 "Scene prop ... not found" 致命错误并跳出。
- **规避方案**：
  - S1 盘点已完全定位了浴场引用的所有 9 个自定义 prop（`spr_carpet_with_pillows_a/b`, `spr_5_stand_cloth`, `spr_5_grate`, `spr_5_mill_flour_sack_desk_a`, `spr_0_3_h_2`, `spr_light_red`, `spr_city_fly_day/night`）。
  - 在 S7 实施前，将这 9 个 prop 的定义准确登记至 `module_scene_props.py`，并将对应 mesh 注入受控 BRF；若模型缺失则使用原生原木案台/水面替代。

---

## 风险等级 4：ID 命名空间污染与原版系统逻辑被劫持 (功能级)
- **风险描述**：
  - 直接合并可能覆盖 Dickplomacy 特有的成人系统道具、外交道具或动作 ID。
- **规避方案**：
  - 铁律：**外来资产一律加前缀**：下克上为 `gk_`，Tainted Paths 为 `tp_`。
  - 绝不改动 Dickplomacy 的核心条目 ID，新数据一律追加。

---

## 风险等级 5：成人系统逻辑与新场景脱节 (体验级)
- **风险描述**：
  - Dickplomacy 的成人行为（床戏、互动）硬编码了床面坐标、特定场景标记与角色状态。
  - 若直接接入日式居馆或浴场，角色可能陷在地板下或浮空，退出后可能导致同伴走失或关系值崩坏。
- **规避方案**：
  - S9 阶段专项调整床面 Z 轴高度；
  - 严格保持 Dickplomacy 的总开关判断宏（`party_get_slot` / `globals` 开关）。

