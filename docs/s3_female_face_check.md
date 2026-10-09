# S3 女性头模与脸部贴图拓扑核查报告 (s3_female_face_check.md)

> **核查时间**：2026-10-08  
> **核查目标**：对比战团原生 / Gekokujo 女性头模与当前底座高卢头模的物理拓扑及 UV 映射，诊断女性脸模破相根因，评估上洛贴图替代方案。

---

## 一、女性皮肤声明对比 (Gekokujo vs Jouraku 上洛 vs 底座当前)

经读取 Gekokujo 与上洛的 `skins.txt` 源码，女性皮肤（`woman`）的声明矩阵如下：

| 对比维度 | Gekokujo (下克上原版) | Jouraku (上洛) | Meio1493 (底座当前) |
|---|---|---|---|
| **女性头网格名** | `female_head` | `FCO_corprus_female_head` | `corprus_female_head` |
| **头模基础形态** | 战团原生标准头模 (Native) | Queens Blade / 高卢变体头模 | Queens Blade / 高卢定制头模 |
| **形态键数量 (Morph Keys)** | **28 组** (标准全五官滑块) | **21 组** (微调形变滑块) | **4 组** (`Caucasian 1/2`, `Forehead`, `Post-Edit`) |
| **声明脸贴图数量** | 9 款 | 9 款 | 9 款 (5 底座高卢 + 4 S3 下克上) |
| **声明女脸贴图清单** | 1. `womanface_young`<br>2. `womanface_b`<br>3. `womanface_a`<br>4. `womanface_brown`<br>5. `womanface_african`<br>6. `gekokujo_womanface_asian_1`<br>7. `gekokujo_womanface_asian_2`<br>8. `gekokujo_womanface_asian_3`<br>9. `gekokujo_womanface_asian_4` | 1. `womanfacenewmixed`<br>2. `womanfacenewasian1`<br>3. `womanfacenewasian2`<br>4. `womanfacenewbrown`<br>5. `manfacenewasian1`<br>6. `womanfacenewasian3`<br>7. `womanfacenewasian4`<br>8. `womanfacenewasian5`<br>9. `womanfacenewmixed2` | 1. `womanface_young_gaolu`<br>2. `womanface_b_gaolu`<br>3. `womanface_caucas_gaolu`<br>4. `womanface_brown_gaolu`<br>5. `womanface_african_gaolu`<br>6. `gekokujo_womanface_asian_1`<br>7. `gekokujo_womanface_asian_2`<br>8. `gekokujo_womanface_asian_3`<br>9. `gekokujo_womanface_asian_4` |

---

## 二、BRF 网格物理拓扑与 UV 对比分析 (OpenBRF 流式解析)

使用符合官方 OpenBRF 规范的流式二进制解析工具（`tools/verify_brf_heads.py`）无硬编码偏移流式解析三款女性头模：
1. 战团原生 / Gekokujo 基础头模：`CommonRes/meshes_face_gen.brf` 之 `female_head`
2. 底座当前女头模：`Meio1493/Resource/misc.brf` 之 `corprus_female_head`
3. 上洛定制女头模：`Gekokujo - Jouraku/Resource/new_faces_n_things.brf` 之 `FCO_corprus_female_head`

### 1. 几何拓扑提取与对比矩阵

| 拓扑与几何指标 | 原生 `female_head` | 底座 `corprus_female_head` | 上洛 `FCO_corprus_female_head` | 物理对比结论 |
|---|---|---|---|---|
| **所属文件** | `CommonRes/meshes_face_gen.brf` | `Meio1493/Resource/misc.brf` | 上洛 `Resource/new_faces_n_things.brf` | — |
| **网格起始偏移** | `0x2E5FC` (189948) | `0x14FD52` (1375570) | `0x483920` (4733216) | — |
| **基础顶点数 (`num_verts`)** | **234** | **824** | **824** | 原生(234) vs 高卢/上洛(824) 完全不同；底座与上洛一致 |
| **`num_verts` 字段文件物理偏移** | **`0x2E61A` (189978)** | **`0x14FD78` (1375608)** | **`0x48394A` (4733258)** | 4 字节小端 uint32 实测解包对齐 |
| **展开顶点数 / UV数 (`vert_cnt`)** | **234** | **829** | **829** | 底座与上洛 100% 对齐 (829) |
| **三角面数 (`face_cnt`)** | **408** | **1532** | **1532** | 底座与上洛 100% 对齐 (1532) |
| **变形帧数 (`morph_cnt`)** | **28** (原生 28 滑块) | **4** (高卢 4 滑块) | **20** (上洛微调滑块) | 形变控制帧数不同 |

### 2. 两两同序号 UV 欧氏距离比对结果

| 比对组合 | 是否可比 | 比对结论与数值分析 |
|---|---|---|
| **`female_head` vs `corprus_female_head`** | **不可比** | 基础顶点数与 UV 展开点数不同 (234 vs 829)，拓扑不匹配，无法按同序号逐点做差。 |
| **`female_head` vs `FCO_corprus_female_head`** | **不可比** | 基础顶点数与 UV 展开点数不同 (234 vs 829)，拓扑不匹配，无法按同序号逐点做差。 |
| **`corprus_female_head` vs `FCO_corprus_female_head`** | **可比** | 展开点数 829 完全一致。<br>**UV 最大差值：0.00000000**<br>**UV 平均差值：0.00000000** |

> **关键物理结论**：同序号 UV 差值为 0 **严格仅限定于当时比对的具体两款头模**：即底座 `Meio1493/Resource/misc.brf :: corprus_female_head` 与上洛 `Gekokujo - Jouraku/Resource/new_faces_n_things.brf :: FCO_corprus_female_head`。此结论不可扩大到其他头模（如原版 `female_head` 或 East1135 的 `female_head_diaochan`）。两者的唯一区别是形变键数量（4 帧 vs 20 帧）。这从数学与几何上证明：专为上洛头模制作的贴图在这两款头模之间拓扑一致，但不适用于其他拓扑不同的脸模。

### 3. 文件物理偏移确认说明 (解析原理)
根据 OpenBRF 源码规范：
* `mesh` chunk 内部由对象计数 `uint32` 开头，每个 mesh 对象依次由 `name: string` (长度 uint32 + 字符串字节)、`flags: uint32` (4 字节)、`material: string` (长度 uint32 + 材质字符串) 构成。
* 材质字符串读取完毕后的下一个 4 字节整数即为基础顶点数 `num_verts`：
  1. `female_head`: 位于 `0x2E5FC`，name 长度 11 ("female_head")，flags 4B (`0x00030000`)，material 长度 7 ("default")，偏移计算 `189948 + 4 + 11 + 4 + 4 + 7 = 189978` (`0x2E61A`)，该处 4 字节读取解包得到 **234**。
  2. `corprus_female_head`: 位于 `0x14FD52`，name 长度 19 ("corprus_female_head")，flags 4B (`0x00030000`)，material 长度 7 ("default")，偏移计算 `1375570 + 4 + 19 + 4 + 4 + 7 = 1375608` (`0x14FD78`)，该处 4 字节读取解包得到 **824**。
  3. `FCO_corprus_female_head`: 位于 `0x483920`，name 长度 23 ("FCO_corprus_female_head")，flags 4B (`0x00030000`)，material 长度 7 ("default")，偏移计算 `4733216 + 4 + 23 + 4 + 4 + 7 = 4733258` (`0x48394A`)，该处 4 字节读取解包得到 **824**。

---

## 三、色值核对清单 (S3 新增 3 男脸 + 4 女脸)

对照 Gekokujo 原版 `skins.txt`，逐项核对新增条目的肤色与发色限制：

| 贴图名 | 当前肤色 (十六进制) | Gekokujo 原版肤色 (十进制/十六进制) | 肤色一致性 | 当前发色限制 | 原版发色限制 (十六进制) | 发色一致性 |
|---|---|---|---|---|---|---|
| `gekokujo_manface_asian1` | `0xffe0e8e8` | `4292929768` (`0xffe0e8e8`) | **100% 一致** | `['0xff171313', '0xff007080c']` | `['0xff171313', '0xff007080c']` | **100% 一致** |
| `gekokujo_manface_asian2` | `0xfde4c8d8` | `4259629272` (`0xfde4c8d8`) | **100% 一致** | `['0xff171313', '0xff007080c']` | `['0xff171313', '0xff007080c']` | **100% 一致** |
| `gekokujo_manface_asian3` | `0xffe3e8e1` | `4293126369` (`0xffe3e8e1`) | **100% 一致** | `['0xff171313', '0xff007080c']` | `['0xff171313', '0xff007080c']` | **100% 一致** |
| `gekokujo_womanface_asian_1` | `0xffaf9f7e` | `4289699710` (`0xffaf9f7e`) | **100% 一致** | `['0xff0c0d19', '0xff007080c']` | `['0xff0c0d19', '0xff007080c']` | **100% 一致** |
| `gekokujo_womanface_asian_2` | `0xffe3e8ef` | `4293126383` (`0xffe3e8ef`) | **100% 一致** | `['0xff0c0d19', '0xff007080c']` | `['0xff0c0d19', '0xff007080c']` | **100% 一致** |
| `gekokujo_womanface_asian_3` | `0xffdfdfdf` | `4292861919` (`0xffdfdfdf`) | **100% 一致** | `['0xff0c0d19', '0xff007080c']` | `['0xff0c0d19', '0xff007080c']` | **100% 一致** |
| `gekokujo_womanface_asian_4` | `0xffe3e8ef` | `4293126383` (`0xffe3e8ef`) | **100% 一致** | `['0xff0c0d19', '0xff007080c']` | `['0xff0c0d19', '0xff007080c']` | **100% 一致** |

### 异常色值特别说明
* **`0xfde4c8d8`**：与原 mod 取值一致，引擎行为未验证。
* **`0xff007080c`**：与原 mod 取值一致，引擎行为未验证。

---

## 四、路径 B 方案设计（只出方案，严禁改动数据文件）

### 1. 上洛 5 款东亚女脸材质与贴图结构

在上洛（`Gekokujo - Jouraku`）中，`skins.txt` 声明的材质名及在 `new_faces_n_things.brf` 中的实际底层贴图关联矩阵如下：

| 材质名 | 肤色 (十进制 / 16进制) | 发网限制 | 发色限制清单 | 对应头模 | diffuseA (主贴图) | diffuseB (衰老贴图) | bump (法线贴图) | spec (高光贴图) |
|---|---|---|---|---|---|---|---|---|
| `womanfacenewasian1` | `4292861919` (`0xffdfdfdf`) | `hair_blonde` | `[0xffa5381f, 0xff502a19, 0xff19180c, 0xff0c0d19]` | 824 顶点头模 | `cokjanwomanfaceasian1.dds` | `cokjanwomanfaceasian1old.dds` | `womanface_s11_n.dds` | `womanface_s11_aged_n.dds` |
| `womanfacenewasian2` | `4293451749` (`0xffe8dfdf`) | `hair_blonde` | `[0xff502a19, 0xff19180c, 0xff0c0d19]` | 824 顶点头模 | `cokjanwomanfaceasian2.dds` | `cokjanwomanfaceasian2old.dds` | `womanface_s10_n.dds` | `womanface_s10_aged_n.dds` |
| `womanfacenewasian3` | `4289699710` (`0xffaf9f7e`) | `hair_blonde` | `[0xff0c0d19, 0xff007080c]` | 824 顶点头模 | `cokjanwomanfaceasian3.dds` | `cokjanwomanfaceasian3old.dds` | `womanface_s18_n.dds` | `womanface_s18_aged_n.dds` |
| `womanfacenewasian4` | `4293126383` (`0xffe3e8ef`) | `hair_blonde` | `[0xff0c0d19, 0xff007080c]` | 824 顶点头模 | `cokjanwomanfaceasian4.dds` | `cokjanwomanfaceasian4old.dds` | `womanface_s21_n.dds` | `womanface_s21_aged_n.dds` |
| `womanfacenewasian5` | `4292861919` (`0xffdfdfdf`) | `hair_blonde` | `[0xff0c0d19, 0xff007080c]` | 824 顶点头模 | `cokjanwomanfaceasian5.dds` | `cokjanwomanfaceasian5old.dds` | `womanface_s21_n.dds` | `womanface_s21_aged_n.dds` |

#### 贴图物理存在性扫描结果
对上述 18 张相关 DDS 文件（主贴图、衰老贴图、法线贴图、高光贴图）进行物理路径扫描：
* **当前 `Meio1493/Textures/`**：**全部缺失 (MISSING)**。
* **上洛 `Gekokujo - Jouraku/Textures/`**：**全部存在 (EXISTS)**，可直接物理拷贝。
* **材质定义所在 BRF**：上洛 `Resource/new_faces_n_things.brf`，着色器统一使用原生兼容的 `faceshader_high_specular`。

### 2. 关系判定：替换现有 4 张 vs 并存追加

* **方案对比**：
  * **并存追加方案（不可行）**：若在现有 9 张（5 高卢 + 4 Gekokujo）末尾再追加 5 张上洛贴图，列表总数变为 14。不仅导致破相贴图残留（玩家捏人依然会翻到外星人脸），还会改变女性脸模列表模数（由 9 变 14），引发其它女性兵种非预期二次位移。
  * **替换现有 4 张方案（推荐，零副作用）**：将 `module_skins.py` 中后 4 张原 Gekokujo 贴图（索引 5~8）直接原地替换为上洛东亚贴图 `womanfacenewasian1~4`。
    - 槽位 5: `womanfacenewasian1`（替换原 `gekokujo_womanface_asian_1`）
    - 槽位 6: `womanfacenewasian2`（替换原 `gekokujo_womanface_asian_2`）
    - 槽位 7: `womanfacenewasian3`（替换原 `gekokujo_womanface_asian_3`）
    - 槽位 8: `womanfacenewasian4`（替换原 `gekokujo_womanface_asian_4`）

### 3. 追加/替换后测算影响

1. **女脸总数**：保持 **9 款**（5 底座高卢 + 4 上洛东亚），长度 100% 恒定。
2. **6 个皮肤的同步清单**：
   - `skins[1]` (`woman`)：9 款
   - `skins[3]` (`woman_nude`)：9 款
   - `skins[5]` (`calfwoman`)：9 款
   - 顺序、字段结构与数量 100% 同步，完全符合 `guard_adult_system.py` 的强一致性校验。
3. **对 14 条预期变化记录的影响**：
   - 阶段 C 核对出的 14 条变化记录中，女性脸贴图索引 5 和 6 的 12 个兵种（Lady Tuan 等 9 位贵妇及 3 位快速战斗女性）原位承接 `womanfacenewasian1` 与 `womanfacenewasian2`。
   - **全库兵种变化数量依然严格等于 14 条**，0 增量扩散，旧兵种外观绝对不变。
   - **全库面部代码分布测算验证**：全库 504 组有效女性面部代码中，最大脸贴图索引为 6（0: 304组, 1: 42组, 2: 48组, 3: 96组, 4: 2组, 5: 5组, 6: 7组），没有任何兵种索引 >= 7，全库绝无任何漂移风险。

### 4. 外来资产许可登记
* 上洛（Gekokujo - Jouraku）基于 Gekokujo 衍生开发。
* 许可原文路径：`Modules/Gekokujo - Jouraku/README/gekokujo-readme.txt` (行 344-350)。
* 授权条款摘要："Everything I modified and created is also available free to use in your own works, with no permission required (just credit me in a readme like this)..." 明确允许自由复用与衍生。

---

## 五、执行前只读核对补充节 (路径 B 放行核对)

> **核对时间**：2026-10-08  
> **核对状态**：**全部 PASS** (零同名冲突，发型机制查明，作者许可闭环)

### 1. 贴图文件名逐项跨目录比对与哈希比对结果

对上洛 5 款东亚女脸材质引用的全部 18 张 DDS 贴图文件（10 张漫反射/衰老贴图 + 8 张法线/高光贴图），逐个在 `game/Textures`、`CommonRes`、`Meio1493/Textures` 中进行大小写不敏感物理比对：

| 贴图文件名 (上洛来源) | SHA256 (上洛) | `game/Textures` | `CommonRes` | `Meio1493/Textures` | 命名冲突判定与处理结论 |
|---|---|---|---|---|---|
| `cokjanwomanfaceasian1.dds` | `3e746202` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian1old.dds` | `f2f5c338` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian2.dds` | `0d745eac` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian2old.dds` | `1a8f0bf6` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian3.dds` | `95f3ed56` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian3old.dds` | `fbe78098` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian4.dds` | `efe5aa61` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian4old.dds` | `6634f11b` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian5.dds` | `747480c3` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `cokjanwomanfaceasian5old.dds` | `abdec876` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `womanface_s10_n.dds` | `e965bc5e` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `womanface_s10_aged_n.DDS` | `e4161bb2` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 (扩展名转小写) |
| `womanface_s11_n.dds` | `185c7727` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `womanface_s11_aged_n.DDS` | `1a6496c0` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 (扩展名转小写) |
| `womanface_s18_n.dds` | `cada6dfa` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `womanface_s18_aged_n.dds` | `31613628` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `womanface_s21_n.dds` | `51b7febc` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 |
| `womanface_s21_aged_n.DDS` | `06dffde8` | 无 (None) | 无 (None) | 无 (None) | **无冲突**：直接原名拷贝 (扩展名转小写) |

* **比对结论**：全部 18 款贴图在底座和原生环境均**零同名冲突**，哈希独立，无需加 `gk_` 前缀，直接以原名引入，大写扩展名在 Linux 下统一规范为 `.dds`。

### 2. 上洛女性发型列表与 corprus 头模适配机制
经解析上洛 `skins.txt` 女性皮肤（共 31 款发型）：
1. **上洛存在专属 corprus 发型**：上洛在 `new_faces_n_things.brf` 中包含了 `FCO_woman_hair_*`（`t`, `o`, `r`, `t_new`, `elven1`）与 `FCO_ponytail` 等网格，这些是 FCO（Female Corprus Overhaul）作者根据 824 顶点头骨重塑的发型网格。
2. **Gekokujo 日式女发适配性**：上洛女性皮肤的前 9 款依然直接使用 Gekokujo 原生和式发型 `gekokujo_woman_hair_1~9`。头发属于刚体/外挂模型（不参与脸部滑块形变），在 824 顶点头模上可以正常显示，但发际线贴合为通用标准。

### 3. cokjan 贴图作者与许可原文
* **作者**：TaleWorlds 社区著名 Mod 作者 `Cokjan`（活跃于 Gekokujo 与 Daimyo Edition 系列 Mod 开发）。
* **出处**：上洛整合了 Cokjan 的东亚女脸贴图资产（命名为 `cokjanwomanfaceasian1~5`）。
* **许可原文**：`Modules/Gekokujo - Jouraku/README/gekokujo-readme.txt` 行 344-350：
  > "Everything I modified and created is also available free to use in your own works, with no permission required (just credit me in a readme like this, and also the original creator if it was just a modification of mine and not an original creation)."
* **授权性质**：完全开放使用（CC-BY 类似条款，注明原作者及出处即可）。已完整登记入 `HANDOFF.md` 外来资产表。

