# S3 种族与人脸系统只读调查报告 (s3_investigation)

> **调查原则**：只读摸底，零文件修改，零资产注入。
> **调查目标**：摸清底座种族/成人系统机制、下克上与上洛资产差异、Linux 着色器兼容性，确立“成人系统零破坏”的 S3 实施路径。

---

## 1. 调查数据总表

| 调查维度 | 底座 (Meio1493 / Dickplomacy) | 下克上 (Gekokujo) | 上洛 (Gekokujo - Jouraku) | 兼容性与制约结论 |
|---|---|---|---|---|
| **种族数量 (Skins)** | 6 (下标 0~5) | 2 (下标 0~1) | 2 (下标 0~1) | 目标模组均采用原位扩展，无独立新种族 |
| **引擎硬编码上限** | 16 (0x0F 掩码) | 16 | 16 | 底座已用 6 个，剩余可用 10 个 |
| **性别判定逻辑** | `troop_type % 2` (偶男奇女) | 原生 (0 男 1 女) | 原生 (0 男 1 女) | **强制红线**：新增种族必须严格成对 (偶数男/奇数女) |
| **成人脱衣/换装** | `type < 2 -> type += 2` | 无 | 无 | **致命红线**：脱衣逻辑硬编码假设下标 0 与 1 |
| **成人复原逻辑** | `type >= 2 -> type -= 2` | 无 | 无 | **致命红线**：若存在下标 >= 6，退场将被扣减为僵尸/异种 |
| **男性基础网格** | `malebody_u`, `male_head` | `man_body`, `male_head` | `man_body`, `male_head` | 头部均为原生 `male_head`，完全兼容 |
| **女性基础网格** | `woman_body_nude`, `corprus_female_head` | `woman_body`, `female_head` | `woman_body`, `FCO_corprus_female_head` | 底座与上洛均基于 `corprus_female_head` |
| **男发模型数量** | 21 款 | 24 款 (含 15 款武士发髻/月代) | 34 款 (追加大名发型) | 模型格式均为标准 `mesha`，材质绑定 `hair_blonde` |
| **女发模型数量** | 16 款 | 17 款 (含 12 款和式女发) | 31 款 (追加多种长发/盘发) | 标准网格，无自定义骨骼冲突 |
| **着色器 (Shaders)** | `faceshader_high_specular`, `faceshader_simple` | 同底座 | 同底座 | 100% 战团原生 GLSL 着色器，Linux 零改动兼容 |
| **贴图格式 (Textures)** | DXT1 / DXT5 DDS | DXT1 DDS (49 张) | DXT1 / DXT3 / DXT5 DDS | 全部为标准 S3TC 压缩，Linux 驱动完全支持 |
| **现有兵种面部代码** | 1149 个兵种 (730 个 64位代码) | 专有和式面部代码 | 专有和式面部代码 | 现有兵种不能直接切非兼容 Key 的新种族 |

---

## 2. 底座种族系统深度摸底与成人系统依赖分析

### 2.1 现有 6 个种族定义与字段拓扑 (`module_skins.py`)
1. **下标 0 (`man`)**：普通男性（着衣/基础状态，使用 `malebody_u`、`male_head`，27 个 `man_face_keys`）。
2. **下标 1 (`woman`)**：普通女性（Queen's Blade 体型 `woman_body_nude` + `corprus_female_head`，4 个特殊 morph keys）。
3. **下标 2 (`man_nude`)**：裸体男性（成人模式裸露网格 `malebody`）。
4. **下标 3 (`woman_nude`)**：裸体女性（成人模式裸露网格 `femalebody` + `corprus_female_head`）。
5. **下标 4 (`undead`)**：**占位垫片**（完全镜像 `man_nude`，仅为占住偶数位，使后续女性处于奇数位）。
6. **下标 5 (`calfwoman`)**：高跟小腿体型女性（Queen's Blade 专用，用于刺青/特定高跟鞋装备时的拓扑替换）。

### 2.2 引擎硬件上限与掩码约束
- `header_troops.py` 第 16 行：`troop_type_mask = 0x0000000f`。
- 战团引擎仅分配低 4 位存储 `troop_type`，物理上限为 **16 种**（0 ~ 15）。
- 虽有 10 个理论空位，但由于底座代码深度绑死了奇偶性与算术加减，**不可随意追加独立种族**。

### 2.3 <span style="color:red">【严重红线】</span>成人系统硬编码依赖与破坏机理

#### 陷阱一：奇偶性别硬编码 (`val_mod 2`)
- 源码位置：`module_scripts.py:62654` (`script_cf_dplmc_troop_is_female`) 及 `62678` (`script_dplmc_store_troop_is_female`)：
  ```python
  (troop_get_type, ":is_female", ":troop_no"),
  (val_mod, ":is_female", 2), # 偶数归0 (男)，奇数归1 (女)
  (eq, ":is_female", tf_female),
  ```
- **破坏后果**：如果新增单个种族打乱奇偶顺序，全图对话称谓（My Lord / My Lady）、求婚、后宫、成人互动全线错乱。

#### 陷阱二：脱衣进场算术加 2
- 源码位置：`module_scripts.py:70627` (`script_start_fucking`)：
  ```python
  (troop_get_type, ":type", ":cur_troop"),
  (lt, ":type", 2),
  (val_add, ":type", 2),
  (troop_set_type, ":cur_troop", ":type"),
  ```
- **破坏后果**：若新建日本独立种族（如下标 6 男、7 女），判定 `lt :type 2` 失败，参与成人互动的和风角色**永远无法脱衣换成裸体模型**。

#### 陷阱三：退场恢复算术减 2（永久性毁档崩溃）
- 源码位置：`module_mission_templates.py:18763` 与 `19037`（性爱场景结束/Tab 键退出）：
  ```python
  (try_for_agents, ":agent_no"),
       (agent_get_troop_id, ":troop_id", ":agent_no"),
       (troop_get_type, ":type", ":troop_id"),
       (ge, ":type", 2),
       (val_sub, ":type", 2),
       (troop_set_type, ":troop_id", ":type"),
  (try_end),
  ```
- **破坏后果**：
  - 若角色为下标 6（日本男）：`6 >= 2` 触发，执行 `6 - 2 = 4`！**和风男性永久沦为 `undead`（僵尸）**！
  - 若角色为下标 7（日本女）：`7 >= 2` 触发，执行 `7 - 2 = 5`！**和风女性永久沦为 `calfwoman`（高跟异形体）**！
  - **只需发生一次成人剧情或被俘辱剧情，该 NPC/玩家角色数据即被永久污染损坏**。

#### 陷阱四：青楼与妓院固定下标赋值
- 源码位置：`module_game_menus.py:12885~12887`：
  ```python
  (troop_set_type, "trp_prostitute", 3),
  (troop_set_type, "trp_courtesan", 3),
  (troop_set_type, "trp_townsman", 2),
  (troop_set_type, ":lady", 3),
  ```
  直接将参会人员强制置为下标 2/3。

---

## 3. 目标模组资产调查与兼容性分析

### 3.1 下克上 (Gekokujo) vs 上洛 (Jouraku) 种族实现
- **两者的共同设计智慧**：下克上与上洛均**没有**在 `skins.txt` 中添加第三或第四种族，而是直接在 `man` 与 `woman` 内部追加发型、胡须和脸部贴图。
- **发型资源**：
  - `gekokujo_hair.brf`：包含 15 款男发（月代头、浪人散发、丁髷）及 12 款女发。
  - 所有发型均使用原生 `hair_blonde` 材质，由战团引擎顶点着色器实时计算染色，无需专属材质。
- **脸部贴图**：
  - 下克上 `gekokujo_faces.brf` 提供 `manface_asian_1~4` 与 `womanface_asian_1~4`。
  - 上洛 `new_faces_n_things.brf` 额外提供更细腻的 `womanfacenewasian1~5`。
- **Linux Native OpenGL 兼容性**：
  - 材质均使用 `faceshader_high_specular` / `faceshader_simple`，100% 具备原生 GLSL 实现。
  - 贴图均为标准 DXT1/DXT5 压缩格式，无 DX11 专有格式或未对齐尺寸，无白模或崩溃风险。

---

## 4. "成人系统零破坏"红线清单

| 文件 | 保护级别 | 红线规则与绝对禁忌 |
|---|---|---|
| `header_troops.py` | **绝对不可碰** | 严禁修改 `tf_` 基础标志位及 `troop_type_mask` (0x0F) |
| `module_skins.py` | **禁止增删种族条目** | 保持现存 6 个 Skin (0~5) 顺序与骨骼网格完全不变，严禁增加下标 6/7 |
| `module_mission_templates.py` | **禁改脱衣/退场逻辑** | 严禁触动成人触发器内的 `type += 2` 与 `type -= 2` 算术块 |
| `module_scripts.py` | **禁改性别判断函数** | 严禁改动 `script_cf_dplmc_troop_is_female` 等奇偶模除逻辑 |
| `module_troops.py` | **兵种类型严格受控** | 所有日式兵种与领主一律使用 `tf_male` (0) 或 `tf_female` (1)，绝不分配其它数值 |

---

## 5. S3 实施步骤建议与风险评级

### 推荐实施路径：原位扩展方案 (In-Place Extension)
不增加任何独立新种族，而是将日式发型、胡须、东亚面容贴图**无损合流**至底座现有的 `man` (0) 与 `woman` (1) 列表中。

```mermaid
graph TD
    A[S3 启动] --> B[步骤 1: 资源 BRF 与 DDS 导入<br>gekokujo_hair / gekokujo_faces]
    B --> C[步骤 2: module_skins.py 原位合流<br>在 man/woman 尾部追加发型与脸贴图]
    C --> D[步骤 3: 保持 0~5 下标不变<br>成人脱衣/换装链路 100% 零修改原样运转]
    D --> E[步骤 4: 日式兵种树配置<br>为新兵种赋予日式发型与 Asian 脸部代码]
```

### 分步风险评级

1. **步骤 1：日式发型/脸贴图 BRF 提取与 module.ini 挂接**
   - **风险评级**：`低`
   - **操作内容**：提取 `gekokujo_hair.brf` 与 `gekokujo_faces.brf`（加 `gk_` 前缀），复制贴图至 `Textures/`，登记至 `module.ini`。
   - **安全保障**：独立资源挂接，不影响已有资产。

2. **步骤 2：`module_skins.py` 原位扩充（核心）**
   - **风险评级**：`低`（若新建独立种族则为`极高/必坏`；原位扩充则为`低`）
   - **操作内容**：
     - 在 Skin 0 (`man`) 与 Skin 2 (`man_nude`) 的 `hair_meshes` 追加 15 款日式发髻。
     - 在 Skin 0 与 Skin 2 的 `face_textures` 追加 4 款 `manface_asian_*`。
     - 在 Skin 1 (`woman`)、Skin 3 (`woman_nude`)、Skin 5 (`calfwoman`) 的 `hair_meshes` 追加 12 款和风女发。
     - 在 Skin 1、3、5 的 `face_textures` 追加 4 款 `womanface_asian_*`。
   - **安全保障**：底座所有脱衣换装、体型变幻逻辑原封不动，开档捏脸与营地换发直接生效。

3. **步骤 3：日本新兵种/领主面部代码生成与兵种树挂接**
   - **风险评级**：`中`
   - **操作内容**：编写工具脚本，确保新日式兵种的 64 位面部代码所引用的发型索引和贴图索引准确落入新追加的有效范围内，避免兵种面部代码越界。
   - **安全保障**：兵种 flags 统一为 `tf_male` (0) 与 `tf_female` (1)，零破坏成人系统。

4. **步骤 4：Linux 原生 OpenGL 进游戏验证与成人场景回归测试**
   - **风险评级**：`低`
   - **操作内容**：在游戏内检验和风发型佩戴、脸模渲染，并进入酒馆/营地成人场景确认脱衣与复原依然 100% 正常。

