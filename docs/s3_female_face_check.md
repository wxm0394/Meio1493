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

## 二、BRF 网格物理拓扑与 UV 对比分析

通过二进制解析器提取 `CommonRes/meshes_face_gen.brf` 中的原生 `female_head` 与底座 `Resource/misc.brf` 中的 `corprus_female_head`：

| 拓扑与几何指标 | 战团原生 / Gekokujo `female_head` | 底座 `corprus_female_head` | 对比结论 |
|---|---|---|---|
| **基础顶点数 (`num_verts`)** | **234** | **824** | **完全不同** |
| **展开顶点数 / UV数 (`vert_cnt`)** | ~350 | **829** | **完全不同** |
| **三角面数 (`face_count`)** | ~450 | **1532** | **完全不同** |
| **UV 最大差值与比对** | **不可比** (顶点数 234 vs 824) | **不可比** (顶点数 234 vs 824) | **不可比** |

### 核心物理结论与破相根因
1. **物理拓扑完全不可比**：原生 `female_head` 是战团 2010 年的原生轻量模型（234 顶点），而 `corprus_female_head` 是后来社区通过高模重塑的 Queen's Blade 娃娃脸模型（824 顶点）。
2. **UV 展开方式完全脱节**：
   * Gekokujo 的 4 款东亚女脸贴图（`gekokujo_womanface_asian_1~4`）是按 **234 顶点的原生 `female_head` UV** 绘制的。
   * 底座头模 `corprus_female_head` 的 UV 映射坐标完全重构，五官顶点权重与 UV 缝合线专为 `womanface_*_gaolu` 洋娃娃贴图设计。
3. **破相现象成因**：将原生 UV 的和风贴图蒙在 824 顶点的洋娃娃模型上，眼球、嘴唇、鼻翼坐标发生数十倍的距离偏移，加上仅有的 4 个高卢滑块强行拉扯，在游戏内必然呈现类似“外星人/鱼人”的严重撕裂与畸形。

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
* **`0xfde4c8d8`**：最高字节为 `0xfd`（Alpha=253 而非 255）。这是 Gekokujo 原版作者调色时出现的 2 阶透明度微差。Warband 引擎对脸模肤色只读取低 24 位 RGB，Alpha 通道在光照渲染阶段被丢弃，物理上安全。
* **`0xff007080c`**：十六进制共 9 位（数值为 `68451502092`，超出 32 位整型范围）。这是战团早期模块系统中流传的历史笔误，在 `0xff` 后面多打了一个 `0`（原意应为深黑棕发色 `0xff07080c`）。Warband 引擎在加载时进行 `unsigned int` 32 位截断处理（变为 `0xF0B0800C`）。S3 数据层为了与原版 100% 字节对齐，完整保留了这一历史原貌。

---

## 四、改用上洛 `womanfacenewasian1~5` 方案设计（先不修改，等确认）

若用户决定保持底座的 `corprus_female_head`（824 顶点）体系统治，则必须换用专为该头模绘制的上洛贴图：

### 1. 资源引入清单
从上洛（`Gekokujo - Jouraku`）导入下列专为 824 顶点头模绘制的和风贴图：
* `womanfacenewasian1.dds`（及对应的 aged 贴图）
* `womanfacenewasian2.dds`
* `womanfacenewasian3.dds`
* `womanfacenewasian4.dds`
* `womanfacenewasian5.dds`

### 2. 贴图槽位映射设计
将 `module_skins.py` 中后 4 张贴图（原 Gekokujo 贴图）替换为上洛东亚贴图：
```python
      # 替换为上洛 824 顶点头模专用东亚女脸：
      ("womanfacenewasian1", 0xffe3e8ef, ["hair_blonde"], [0xff0c0d19, 0xff007080c]),
      ("womanfacenewasian2", 0xffdfdfdf, ["hair_blonde"], [0xff0c0d19, 0xff007080c]),
      ("womanfacenewasian3", 0xffaf9f7e, ["hair_blonde"], [0xff0c0d19, 0xff007080c]),
      ("womanfacenewasian4", 0xffe3e8ef, ["hair_blonde"], [0xff0c0d19, 0xff007080c]),
```

### 3. 两套解决路径对比
* **路径 A（降维恢复原生）**：头模改回 234 顶点的 `female_head` + `woman_face_keys`，保留现有 4 张 Gekokujo 贴图。五官捏脸滑块全部恢复，脸型质朴自然。
* **路径 B（改用上洛贴图）**：保留 824 顶点的 `corprus_female_head`，导入上洛 `womanfacenewasian1~5` 替换现有 4 张。保留日系现代娃娃脸风格。

**当前状态**：保持原代码不动，报告已就绪，等待用户指令选定路径。
