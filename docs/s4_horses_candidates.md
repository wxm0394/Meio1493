# S4 日本战马与马具资产调查与候选清单

> **阶段说明**：本文件为 **纯调查规划文档**（只调查出清单与数值设计，不执行导入与注册操作）。

---

## 1. 调查概述与资产库比对

针对 1493 明应战国早期日本战场对战马、和鞍及具装的需求，对环境内可用 Mod 资源进行了穷举筛查：

| 来源 Mod | 资产定位与契合度 | 网格与贴图特点 | 许可与可用性评级 |
| :--- | :--- | :--- | :--- |
| **Onin no Ran (应仁之乱)** | **极高**（1467~1477 应仁之乱，与 1493 明应几乎无缝衔接） | 正规日本和鞍、胸悬、马面甲（龙纹/鹿角）、马身具装 | **S 级**：S2 阶段已整体引入，**核心网格与贴图物理已在 Meio1493 库中**！ |
| **Gekokujo (下克上)** | **高**（战国中晚期 1560s） | 原版复用 Native 骨骼与体型重命名 7 大名马；Daimyo 版拓展了具装马与名马网格 | **A 级**：原版为 OSP 开源；Daimyo 版网格集中在 `sugoroku.brf`，需留意子作者声明 |
| **East1135 (风云三国/1135)** | **低**（宋金辽夏大理吐蕃 12 世纪） | 以中原札甲、辽金铁浮屠甲骑、蒙古具装为主，缺乏战国和鞍和马装具 | **C 级**：风格不合，不建议选调 |

---

## 2. 核心突破发现：Onin no Ran 战马物理已在库中

经静态取证，在 S2 阶段引入 Onin no Ran 资产时，以下三款高品质日本战马已经随 `Meio1493/Resource/onr_items1.brf` 导入，对应纹理亦已存入 `Meio1493/Textures/`：

1. `dragon_horse`（网格与材质名）：对应 `Textures/dragon_horse.dds`（带有日式家纹布障与龙纹面甲的重装战马）。
2. `deer_horse`（网格与材质名）：对应 `Textures/deer_horse.dds`（带有朱漆和具装与鹿角立物面甲的精锐战马）。
3. `samurai_horse`（网格与材质名）：对应 `Textures/samurai_horse.dds`（标准室町/战国武士和鞍与漆器马具装，无重铠甲的清爽和马）。

以上 3 件资产**骨骼完全挂接战团战马骨骼**，在 BRF 中无缺失、无冲突，仅因 S2/S3 未在 `module_items.py` 中写条目而未激活。**这是 1493 骑兵最优先、零风险的现成方案！**

---

## 3. 候选清单 (8 款精选方案)

规范格式：`[物品 id | 来源 mod | BRF | 贴图 | 许可路径 | 是否已导入]`

| 物品 ID (规划) | 来源 Mod | 所在 BRF | 贴图文件 | 许可路径 | 是否已导入 | 战术定位 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `itm_onr_samurai_horse` | Onin no Ran | `onr_items1.brf` | `samurai_horse.dds` | Onin no Ran 授权协议 (S2 已登记) | **已物理导入** (待在 module 激活) | 武士中阶骑乘马 (替换 hunter) |
| `itm_onr_dragon_warhorse` | Onin no Ran | `onr_items1.brf` | `dragon_horse.dds` | Onin no Ran 授权协议 (S2 已登记) | **已物理导入** (待在 module 激活) | 旗本具装战马 (替换 warhorse) |
| `itm_onr_deer_warhorse` | Onin no Ran | `onr_items1.brf` | `deer_horse.dds` | Onin no Ran 授权协议 (S2 已登记) | **已物理导入** (待在 module 激活) | 领主/大将精锐具装战马 |
| `itm_gk_kiso_horse` | Gekokujo | 原生/或 `sugoroku.brf` | `Kiso_horse.dds` | Gekokujo (CC-BY-NC-SA OSP) | 否 (待抽调) | 木曾马 (中体型、耐力卓越山地战马) |
| `itm_gk_nanbu_horse` | Gekokujo | 原生/或 `sugoroku.brf` | `huangma.dds` | Gekokujo (OSP) | 否 (待抽调) | 南部马 (奥州产大体型高速骑乘马) |
| `itm_gk_taishu_horse` | Gekokujo | 原生网格 | 原生贴图 | Native / Gekokujo OSP | 否 (仅配方) | 对马马 (轻装斥候/轻骑兵马) |
| `itm_gk_dosanko_horse` | Gekokujo | 原生网格 | 原生贴图 | Native / Gekokujo OSP | 否 (仅配方) | 道产子 (极高生命力、低速耐磨马) |
| `itm_gk_hujiama` | Gekokujo Reimagined | `sugoroku.brf` | `hujiama.dds` | Gekokujo Daimyo (待核验许可) | 否 (待审定) | 具足重装战马 (备选) |

---

## 4. 数值对比与设计提案

### 4.1 基线参考：原版 Native 战马
- **猎马 (`itm_hunter`)**：
  - 价值: 810
  - 生命: 160 | 护甲: 18 | 骑术需求: 3
  - 速度: 43 | 操纵: 44 | 冲撞: 24 | 缩放比例: 108
- **战马 (`itm_warhorse`)**：
  - 价值: 1224
  - 生命: 165 | 护甲: 40 | 骑术需求: 4
  - 速度: 40 | 操纵: 41 | 冲撞: 28 | 缩放比例: 110

### 4.2 1493 日本和马的生理与战术特点
- **体型略低矮**：战国和马体高普遍在 120~135cm，应将 `horse_scale` 设为 `98~105`，符合矮种马与山地马特征，与欧洲高头大马形成视觉区隔。
- **高操纵与山地适应**：日本地形多山峦梯田，和马操控性（Maneuver）普遍偏高（42~46），但绝对极速（Speed）略逊于草原马或阿拉伯马。
- **具装马护甲与冲撞**：日本室町幕府后期骑兵多用长枪与弓箭打骑射与突刺，鹿角与龙纹具装提供 45~48 点躯干防护。

### 4.3 建议数值表

| 物品 ID | 价格 | 生命 (HP) | 护甲 (Armor) | 骑术 (Req) | 速度 (Spd) | 操控 (Man) | 冲撞 (Chg) | 缩放 (Scale) | 对应 Native / 适用兵种 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `itm_onr_samurai_horse` | 880 | 155 | 22 | 3 | 42 | 45 | 22 | 102 | 替代 `itm_hunter`，细川旗本骑兵标配 |
| `itm_onr_dragon_warhorse` | 1350 | 170 | 46 | 4 | 39 | 42 | 27 | 104 | 替代 `itm_warhorse`，细川旗本精英/将领 |
| `itm_onr_deer_warhorse` | 1500 | 175 | 48 | 4 | 40 | 43 | 28 | 105 | 细川氏纲/细川政元亲卫与重装武士 |
| `itm_gk_kiso_horse` | 920 | 160 | 25 | 3 | 41 | 46 | 23 | 100 | 信浓/中部武士名马，高操控山地特性 |
| `itm_gk_nanbu_horse` | 960 | 150 | 20 | 3 | 44 | 43 | 21 | 103 | 陆奥高速马，轻骑突袭 |
| `itm_gk_taishu_horse` | 420 | 130 | 14 | 2 | 41 | 42 | 16 | 98 | 杂兵/平民马，对马岛和马 |

---

## 5. 导入路径与后续步骤建议

1. **第一批次（零资产引入风险）**：
   直接使用库内现存的 `onr_items1.brf` 中的 3 件和马：
   - `dragon_horse`
   - `deer_horse`
   - `samurai_horse`
   无需搬运任何新 DDS/BRF，只需在 `module_items.py` 中增加条目并挂载至 `hosokawa_hatamoto_cavalry` 与未来领主即可。
2. **第二批次（若需拓展品种）**：
   从 Gekokujo OSP 提取木曾马、南部马等名称与贴图，丰富马商出售列表。
