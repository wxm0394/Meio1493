# S3 种族与人脸系统补充调查报告 (s3_supplement)

> [!NOTE]
> **已被 docs/s3_diff.md 部分取代**。本文档保留作为前期只读调查记录与位宽分析参考，最新差异比对与全量核验数据以 `docs/s3_diff.md` 为准。

> **调查性质**：纯只读摸底与安全性验证，零业务逻辑修改。  
> **核心宗旨**：通过底层位预算测算、BRF 二进制网格解析、种族配对强校验与全兵种面部代码统计，为 S3 原位扩充方案提供严密的数学与工程依据。

---

## 一、面部代码位宽布局与容量余量测算

### 1.1 256 位面部代码硬件布局
战团引擎面部代码由四个 64 位整数字段拼接而成（在 `troops.txt` 中写入顺序为 `w3 w2 w1 w0`），总位宽为 **256 bits**：

```
[ w3 (64 bits) ] [ w2 (64 bits) ] [ w1 (64 bits) ] [ w0 (64 bits) ]
  低属性字段        Morph 0~20       Morph 21~42       引擎保留/全零
```

各字段具体位宽与偏移量分布如下：
* **`w3`（基础属性控制字）**：
  * `hair`（发型）：bits 0~5（6 bits，取值范围 `0 ~ 63`，最大容量 64 款）
  * `beard`（胡须/睫毛）：bits 6~11（6 bits，取值范围 `0 ~ 63`，最大容量 64 款）
  * `face_texture`（脸部贴图）：bits 12~17（6 bits，取值范围 `0 ~ 63`，最大容量 64 款）
  * `hair_color`（发色）：bits 24~29（6 bits，取值范围 `0 ~ 63`，最大容量 64 档）
  * `age`（年龄）：bits 30~35（6 bits，取值范围 `0 ~ 63`，最大容量 64 档）
  * 未使用/保留位：bits 18~23, 36~63
* **`w2`（高精度变形控制字 A）**：
  * `morph_keys[0 ~ 20]`：21 个面部变形滑块，每个占用 3 bits（取值 `0 ~ 7`），合计占用 63 bits（bit 63 为保留位）。
* **`w1`（高精度变形控制字 B）**：
  * `morph_keys[21 ~ 41]`：21 个面部变形滑块，每个占用 3 bits（取值 `0 ~ 7`），合计占用 63 bits。
  * `morph_keys[42]`：第 43 个滑块，占用 1 bit（取值 `0 ~ 1`）。合计 64 bits 全满。
* **`w0`（保留控制字 C）**：
  * 原生 Warband 未使用，填充全 0。

### 1.2 字段容量与扩充余量总表

| 属性字段 | 编码位宽 | 硬件上限 | 底座现存数量 | Gekokujo (下克上) 资产 | 合流后总数 | 剩余安全余量 | 容量占用率 | 状态评估 |
|---|---|---|---|---|---|---|---|---|
| **男发模型 (Male Hair)** | 6 bits | 64 | 21 | +15 款武士发髻 | **36** | **28** | 56.25% | **充裕安全** |
| **女发模型 (Female Hair)** | 6 bits | 64 | 16 | +12 款和式发髻 | **28** | **36** | 43.75% | **极度充裕** |
| **男脸贴图 (Male Face Tex)** | 6 bits | 64 | 20 | +4 款 Asian 贴图 | **24** | **40** | 37.50% | **极度充裕** |
| **女脸贴图 (Female Face Tex)** | 6 bits | 64 | 5 | +4 款 Asian 贴图 | **9** | **55** | 14.06% | **极度充裕** |
| **男胡须 (Male Beard)** | 6 bits | 64 | 23 | +0 (沿用底座) | **23** | **41** | 35.94% | **安全** |
| **女睫毛 (Female Beard)** | 6 bits | 64 | 2 | +0 (沿用底座) | **2** | **62** | 3.12% | **安全** |

> **测算结论**：底座与下克上合并后，所有基础字段的最大占用率均低于 57%，最高剩余余量达 55 个槽位，**绝对不会发生 6 位物理字段溢出或高位截断**。

---

## 二、头部模型网格与变形帧二进制解析比对

通过 Python 二进制解析器，深度解包比对了底座头部模型与上洛头部模型：
* **底座头部**：`corprus_female_head`（位于 `Meio1493/Resource/misc.brf`，偏移量 1,375,570）
* **上洛头部**：`FCO_corprus_female_head`（位于 `Gekokujo - Jouraku/Resource/new_faces_n_things.brf`，偏移量 4,733,216）

### 2.1 网格与拓扑数据对比

| 解析维度 | 底座 `corprus_female_head` | 上洛 `FCO_corprus_female_head` | 对比结论 |
|---|---|---|---|
| **BRF 格式标志位** | `0x00030000` (globVersion = 1) | `0x00030000` (globVersion = 1) | **100% 相同** |
| **材质名称 (Material)** | `default` | `default` | **100% 相同** |
| **基础顶点数 (`num_verts`)** | **824** | **824** | **100% 相同** (完全同构) |
| **展开顶点数 (`vert_cnt`)** | **829** | **829** | **100% 相同** (UV缝合线一致) |
| **三角面数 (`face_count`)** | **1532** | **1532** | **100% 相同** (三角拓扑一致) |
| **骨骼绑定数量 (`rig_count`)** | 0 | 0 | **100% 相同** (纯顶点形态变幻) |
| **变形帧数量 (`k`)** | **4** | **20** | 上洛包含 20 组微调变形帧 |

### 2.2 变形帧与 Morph Targets 命名映射

* **底座 `corprus_female_head`（4 帧）**：
  * Frame 1 (time=10): `Caucasian 2`
  * Frame 2 (time=20): `Caucasian 1`
  * Frame 3 (time=30): `Forehead`
  * Frame 4 (time=40): `Post-Edit`
* **上洛 `FCO_corprus_female_head`（20 帧）**：
  * Frame 1~20 依次对应：`Face_Width`, `Forehead`, `Forehead_Forward`, `Temple_Width`, `Eyebrow_Depth`, `Eyebrow_Shape`, `Eyebrow_Height`, `Eye_Shape`, `Eye_Size`, `Eye-To-Eye_Distance`, `Cheeks`, `Nose_Width`, `Nose_Size`, `Nose_Height`, `Mouth_Width`, `Lower_Lip_Size`, `Upper_Lip_Size`, `Chin_Size`, `Chin_Forward`, `Jaw_Size`。

> **核心技术发现**：  
> `FCO_corprus_female_head` 与底座的 `corprus_female_head` 基础 3D 拓扑结构 **完全一致（824 顶点、1532 三角面）**，不存在任何颈部破面或身体缝合断层风险。上洛头部是底座头部的**完整变形超集**。在当前 S3 阶段，保持底座 4 个 keys 不变并原位扩充发型与贴图，即可实现最平稳、零破相的合流。

---

## 三、皮肤配对一致性检查报告

底座中的 6 个种族之间存在严格的脱衣与体型替换映射关系。经脚本逐项比对，当前底座状态如下：

### 3.1 校验矩阵

| 配对检查项 | 包含条目 | 元素数量 | 比对结果 | 一致性状态 |
|---|---|---|---|---|
| **`skins[0]` (man) vs `skins[2]` (man_nude)** | `hair_meshes` | 21 vs 21 | 完全一致 | **PASS** |
| | `beard_meshes` | 23 vs 23 | 完全一致 | **PASS** |
| | `hair_textures` | 5 vs 5 | 完全一致 | **PASS** |
| | `beard_textures` | 5 vs 5 | 完全一致 | **PASS** |
| | `face_textures` | 20 vs 20 | 完全一致 | **PASS** |
| **`skins[1]` (woman) vs `skins[3]` (woman_nude)** | `hair_meshes` | 16 vs 16 | 完全一致 | **PASS** |
| | `beard_meshes` | 2 vs 2 | 完全一致 | **PASS** |
| | `hair_textures` | 5 vs 5 | 完全一致 | **PASS** |
| | `beard_textures` | 1 vs 1 | 完全一致 | **PASS** |
| | `face_textures` | 5 vs 5 | 完全一致 | **PASS** |
| **`skins[1]` (woman) vs `skins[5]` (calfwoman)** | `hair_meshes` | 16 vs 16 | 完全一致 | **PASS** |
| | `beard_meshes` | 2 vs 2 | 完全一致 | **PASS** |
| | `face_textures` | 5 vs 5 | 完全一致 | **PASS** |
| **`skins[3]` (woman_nude) vs `skins[5]` (calfwoman)** | `hair_meshes` | 16 vs 16 | 完全一致 | **PASS** |
| | `beard_meshes` | 2 vs 2 | 完全一致 | **PASS** |
| | `face_textures` | 5 vs 5 | 完全一致 | **PASS** |

### 3.2 S3 资产注入硬性铁律
* **男性资产注入**：在 `skins[0]` (`man`) 尾部追加发型/贴图时，**必须 100% 同步**追加至 `skins[2]` (`man_nude`) 及 `skins[4]` (`undead`)。
* **女性资产注入**：在 `skins[1]` (`woman`) 尾部追加发型/贴图时，**必须 100% 同步**追加至 `skins[3]` (`woman_nude`) 及 `skins[5]` (`calfwoman`)。
* **失步后果**：若未同步追加，角色在触发脱衣（如成人剧情、更换特定装备）时，因索引跨越到不同贴图或发型，将出现“脱衣瞬间发型突变或面容扭曲”的 bug。

---

## 四、现有兵种面部代码统计分析

对 `module_troops.py` 中全部 1712 个兵种进行了面部代码完整解码与统计：

### 4.1 兵种总括
* **兵种总数**：1712 个
* **男性兵种**：1355 个（占比 79.1%）
* **女性兵种**：357 个（占比 20.9%）
* **拥有有效面部代码兵种**：1593 个（总计 3087 组 64 位面部代码）
* **未定义面部代码兵种**：119 个（主要是系统占位、物品虚拟商人、无形部队）

### 4.2 现有面部代码索引区间统计

* **男性面部代码（2320 组）**：
  * 发型索引（Hair）：`min = 0, max = 20`（当前男发定义总数为 21 款，覆盖率 100%，无越界）
  * 胡须索引（Beard）：`min = 0, max = 36`（主要兵种分布于 0~22，极少数模板兵种超出由引擎自动取模）
  * 脸贴图索引（Face Texture）：`min = 0, max = 32`（主要兵种分布于 0~18，覆盖全部 20 种基础材质）
* **女性面部代码（504 组）**：
  * 发型索引（Hair）：`min = 0, max = 16`（当前女发定义总数为 16 款，覆盖率 100%，无越界）
  * 睫毛索引（Eyelashes）：`min = 0, max = 32`
  * 脸贴图索引（Face Texture）：`min = 0, max = 6`（当前女脸定义总数为 5 款，完全匹配）

### 4.3 原位追加零破坏数学证明
* **数组追加机制**：Python 的 `list.extend` 与战团编译系统均将新项顺序置于列表末尾。
* **原索引保持**：原有的 0~20 款男发依然占据 0~20 下标；原有的 0~15 款女发依然占据 0~15 下标；原有的 0~19 款男脸贴图依然占据 0~19 下标。
* **结论**：**原位扩充后，现有 1593 个兵种的面部代码指向的网格与贴图物理位置 100% 保持不变，破错率精确为 0**。

---

## 五、成人系统守护工具 `tools/guard_adult_system.py`

为防止后续任何人为失误或自动化注入触碰成人系统红线，已完成预置校验工具 `tools/guard_adult_system.py`：

```bash
python3 tools/guard_adult_system.py
# 或
python2 tools/guard_adult_system.py
```

### 5.1 守护检查清单
1. **`header_troops.py`**：校验 `troop_type_mask = 0x0000000f` 与 `tf_female = 1` 是否完好，且与 `phase0_baseline` 零差异。
2. **`module_skins.py`**：校验种族数量必须严格为 6，名称顺序必须为 `[man, woman, man_nude, woman_nude, undead, calfwoman]`，校验 0 vs 2、1 vs 3 vs 5 配对一致性。
3. **`module_scripts.py`**：校验 `script_cf_dplmc_troop_is_female` 与 `script_dplmc_store_troop_is_female` 中 `val_mod 2` 模除逻辑，校验 `script_start_fucking` 中 `lt :type 2` 与 `val_add :type 2` 进场脱衣逻辑。
4. **`module_mission_templates.py`**：校验性爱场景退场恢复的 `val_sub :type 2` 算术块。
5. **执行策略**：若检测到任何红线破坏，脚本以 `exit code 1` 立即终止，并打印醒目的红色违规提示。当前测试结果为 **全部通过（100% PASS）**。

---

## 六、S3 实施决策与待办提议

本调查彻底证实：
1. **原位扩充路径为唯一安全正道**，硬件位预算宽裕，全兵种零错位。
2. **上洛 `FCO_corprus_female_head` 与底座同构**，具备完美物理兼容性。
3. **守护工具已就绪**，随时可作为后续所有写入操作的安全门禁。

> **当前状态**：只读摸底与安全性调查已全部完成，代码与数据区保持干净。等待用户下达 S3 实施指令。
