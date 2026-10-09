# S3 着色器降级事实报告 (Shader Downgrade Report)

## 1. 核心事实陈述
* **现象**：半边脸反白。在 Linux 32 位原生 OpenGL 客户端运行下，男性领主（如哈劳斯国王）及部分捏脸角色在特定视角或环境光照下，面部左/右一侧及颈部出现大面积纯白高光过暴渲染。
* **处理**：降级为 `faceshader`。采用精确对齐 32 位长度前缀的二进制替换，将全局 BRF 中的 `faceshader_high_specular` 降级为 Linux 原生广泛兼容且渲染稳定的 `faceshader`。
* **根因未证实**：推测为 Linux 客户端二进制（`mb_warband_linux`）内嵌的 OpenGL GLSL 着色器程序缺少对 Windows DirectX `faceshader_high_specular` 高光统一变量 (Uniforms) 的完整支持，导致镜像高光通道数值溢出。但由于引擎未开源，该根因未获最终证实。

---

## 2. 影响范围（受影响皮肤与材质）

### 2.1 涉及的皮肤 (Skins)
覆盖 `module_skins.py` 中所有调用相应材质的种族：
* `man` (0) 与 `man_nude` (2)：男性普通与脱衣状态
* `woman` (1) 与 `woman_nude` (3)：女性普通与脱衣状态
* `undead` (4)：复用男性材质的亡灵种族
* `calfwoman` (5)：女性特殊状态

### 2.2 涉及的 BRF 文件与材质分布 (共 84 处)
1. **`Resource/early_load.brf` (58 处)**：
   * 包含全模组底层的核心男女脸材质：`manface_young`, `manface_young_2`, `manface_young_3`, `manface_midage`, `manface_midage_2`, `manface_white1..3`, `manface_asian1..3`, `manface_black1..3`, `manface_mideast1..3`, `womanface_01..22`, `womanface_young`, `womanface_b`, `womanface_brown` 等。
2. **`Resource/gk_gekokujo_faces.brf` (7 处)**：
   * 包含下克上日式脸材质（如 `gekokujo_womanface_asian_1..4` 等）。
3. **`Resource/gk_new_faces_n_things.brf` (11 处)**：
   * 包含拓展新面孔材质。
4. **`Resource/woman.brf` (6 处)**：
   * 包含女性专属材质条目。
5. **`Resource/man.brf` (1 处)**：
   * 包含男性基础材质条目。
6. **`Resource/armours.brf` (1 处)**：
   * 包含 1 处头颈部关联盔甲材质。

---

## 3. 回退能力说明 (能否单独回退)
**结论：可以完全单独回退。**

1. **快照还原方式**：
   * 本轮操作前已在根目录生成完整时间戳归档 `snapshot_20261009_103048.tar`。
   * 若需回退任意单个文件（例如仅回退 `gk_gekokujo_faces.brf`），可使用 `tar -xf snapshot_20261009_103048.tar Resource/gk_gekokujo_faces.brf` 进行单文件精确还原。
2. **脚本反向替换方式**：
   * 由于字符串替换严格遵循 `0x0000000A + "faceshader"` 的标准二进制结构，可随时编写反向脚本将特定材质重新改回 `0x00000018 + "faceshader_high_specular"`，不会对网格或纹理段产生任何位移破坏。
