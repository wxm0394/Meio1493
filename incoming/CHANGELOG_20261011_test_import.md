# Meio1493 素材实机验货：本次修改完整记录

**日期**: 2026-10-11
**目标**: 将 `incoming/opensource/` 的 47 个素材包临时导入游戏，玩家亲眼验货后再决定删留
**状态**: ✅ 编译通过，游戏可启动，物品/场景可见

---

## 一、修改总览

| # | 文件 | 改动 | 提交 |
|---|------|------|------|
| 1 | `incoming_items.py` (新建) | 288 个测试物品定义 | df0f3c1, d5dbde9, cadf208, 6d75ffb |
| 2 | `module_items.py` | 注入 `incoming_items` | df0f3c1, d5dbde9 |
| 3 | `module_scenes.py` | 新增 3 个测试城镇场景 | df0f3c1, 08c68d2 |
| 4 | `module_parties.py` | 新增 3 个测试城镇 party | df0f3c1, 08c68d2, 5eb4666 |
| 5 | `incoming/opensource/extract_incoming.py` (新建) | 一键解压脚本 | 2cd5bfd, 8f4c90d |
| 6 | `incoming/opensource/register_brfs.py` (新建) | BRF 注册脚本 | 0f3322d, ea2eedf |
| 7 | `module.ini` (用户本地) | 追加 109 条 `load_mod_resource` | 手动执行脚本生成 |

---

## 二、物品系统：288 件测试装备

### 2.1 新增文件：`incoming_items.py`

- **位置**: 源码根目录 (`Meio1493_source/incoming_items.py`)
- **内容**: 288 个物品定义，覆盖 278 个唯一 mesh
- **来源**: 22 个装备类 BRF（从 47 个素材包中提取）
- **注意**: 数值（价格/护甲/伤害）为自动生成的默认值，**未人工复核**，仅用于外观验货

### 2.2 修改：`module_items.py`

在文件末尾、`items_end` 之前注入：

```python
# === MEIO 1493: INCOMING ASSET REVIEW INJECTION (TEST, to be removed after user verification) ===
from incoming_items import incoming_items
items_end_index = -1
for i in range(len(items)-1, -1, -1):
    if items[i][0] == "items_end":
        items_end_index = i
        break
if items_end_index >= 0:
    items[items_end_index:items_end_index] = incoming_items
else:
    items.extend(incoming_items)
# === END INCOMING INJECTION ===
```

### 2.3 修复记录

| 问题 | 原因 | 修复 |
|------|------|------|
| `from tools.incoming_items import` 失败 | WRECK/Python2 不认 `tools.` 包路径 | 移到根目录，改用 `from incoming_items import` |
| `NameError: itp_type_body_armor` | `incoming_items.py` 缺 import | 补 `from header_items import *` + `from header_common import *` |
| `NameError: imodbits_shield` | `imodbits_*` 在 `module_items.py` 定义，不在 header | 在文件头补全 8 个 `imodbits_*` 定义 |
| `NameError: itc_pistol` 等 | 子代理编造了不存在的 capability | 替换为真实存在的：`itcf_shoot_bow\|itcf_carry_bow_back`、`itcf_throw_knife`、`itcf_shoot_pistol` |

---

## 三、场景系统：3 个测试城镇

### 3.1 新增场景：`module_scenes.py` (1404-1408 行)

```python
("town_26_center",sf_generate,"none", "none", (0,0),(100,100),-100,"0x000000003002498000035cd50000104100005e940000147b", ...),
("town_27_center",sf_generate,"none", "none",(0,0),(100,100),-100,"0x00000000300214100003ecfb00002b930000051900002c29", ...),
("town_28_center",sf_generate,"none", "none",(0,0),(100,100),-100,"0x00000000200016da000364d9000060f500007591000064e7", ...),
```

- 使用 `sf_generate` 自动生成地形（复用现有 terrain code）
- **注意**: 目前是空场景，Hubiis 日式建筑、praven 庭园等模型尚未摆入

### 3.2 新增 Party：`module_parties.py` (90-92 行)

```python
("town_26","Test_Town_Japan",   icon_town|pf_town, no_menu, pt_none, fac_neutral,0,ai_bhvr_hold,0,(150, 100),[], 170),
("town_27","Test_Town_Garden",  icon_town|pf_town, no_menu, pt_none, fac_neutral,0,ai_bhvr_hold,0,(160, 90),[], 120),
("town_28","Test_Town_Village", icon_town|pf_town, no_menu, pt_none, fac_neutral,0,ai_bhvr_hold,0,(170, 80),[], 90),
```

- 地图位置：东北角 (150,100)、(160,90)、(170,80)
- 阵营：`fac_neutral`（中立）

### 3.3 修复记录

| 问题 | 原因 | 修复 |
|------|------|------|
| `duplicate entity: p.town_23` 编译警告 | `d2026_parties.py` 已有 `town_23` (Zendar) | 改名为 `town_26/27/28` |
| 城镇无法进入（点进去是首相政务对话） | Party 加在文件末尾，落在 `towns_end` 范围外，游戏不认作城镇 | 移到 `town_10` 之后、`castle_1` 之前，进入 `towns_begin..towns_end` 范围 |

---

## 四、资源解压：`extract_incoming.py`

### 4.1 功能

- 遍历 `incoming/opensource/` 下所有 `.rar`/`.zip`/`.7z`
- 提取 `.brf` → `Meio1493/Resource/`
- 提取 `.dds` → `Meio1493/Textures/`
- 提取 `.sco` → `Meio1493/Resource/`（**注意**: 正确位置应为 `SceneObj/`，待修正）
- 按 basename 去重（**注意**: 同名文件会被静默跳过，待改进为冲突清单）

### 4.2 修复记录

| 问题 | 原因 | 修复 |
|------|------|------|
| 文件解到错误位置 | `BASE / "../../Resource"` 解析为 `Meio1493_source/incoming/Resource/` | 改为 `BASE / "../../../Resource"` → `Meio1493/Resource/` |

### 4.3 提取结果

- BRF/SCO: 862 个
- DDS: 840 个

---

## 五、BRF 注册：`register_brfs.py`

### 5.1 背景

游戏启动时只加载 `module.ini` 中 `load_mod_resource` 列出的 BRF。解压的 109 个新 BRF 未注册，导致 `Unable to find mesh` 红字刷屏。

### 5.2 功能

- 扫描 `Meio1493/Resource/*.brf`
- 对比 `module.ini` 已注册项
- 备份 `module.ini`（`module.ini.bak.YYYYMMDD_HHMMSS`）
- 追加未注册项到 `# === MEIO1493 INCOMING TEST RESOURCES ===` 区块

### 5.3 修复记录

| 问题 | 原因 | 修复 |
|------|------|------|
| 游戏崩溃：`Unable to open file: ...brf.brf` | `load_mod_resource` 的值不应带 `.brf` 后缀，游戏会自动追加 | 去掉后缀：`load_mod_resource = Coatroom_for_Alisabody1` 而非 `...brf` |

### 5.4 执行结果

- 已注册：32 → 新增 109 → 共 141 个 BRF

---

## 六、用户本地执行步骤（已完成）

```bash
# 1. 解压资源
cd "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Meio1493_source/incoming/opensource/"
python3 extract_incoming.py
# → BRF/SCO=862, DDS=840

# 2. 注册 BRF
python3 register_brfs.py
# → 新增 109 条 load_mod_resource

# 3. 修复双重后缀（手动）
sed -i 's/\.brf\.brf/.brf/g' "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/module.ini"
sed -i '517,$ s/load_mod_resource = \(.*\)\.brf$/load_mod_resource = \1/' "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/module.ini"

# 4. 编译
cd "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Meio1493_source/"
python2 compile.py
# → COMPILATION SUCCESSFUL

# 5. 启动游戏
cd "$HOME/GOG Games/Mount Blade Warband/game"
./mb_warband_linux
# → 正常启动，无 mesh 红字
```

---

## 七、已知局限与待办

### 7.1 本次未覆盖的资源

- **剑网3、艾尔登法环**：用户要求全部导入验货，但 288 物品生成时排除了这两包，需补
- **场景模型**（Hubiis 建筑、praven 庭园、孤独的狼村庄）：BRF 已解压，但未注册为 `scene_props`，也未摆入测试城镇场景
- **SCO 文件**：解压到了 `Resource/`，正确位置是 `SceneObj/`
- **音效**（信长OL 女性音效）：未处理

### 7.2 物品数值

- 288 件的价格/护甲/伤害/重量均为自动默认值，**未人工平衡**，正式采用前必须重调

### 7.3 测试城镇

- 3 个城镇目前是空地形，无建筑、无 NPC、无商店
- 要验货场景模型，需在 `module_scene_props.py` 注册后进游戏编辑器摆放，或由代码生成 SCO

### 7.4 许可

- 本次为**临时验货**，正式版保留前必须按 `incoming/REVIEW.md` 复核许可
- 5 个商业游戏来源（信长OL/信长野望/无双3/剑网3/艾尔登法环）已标高风险，用户已确认"先验货后决定删留"

---

## 八、回滚方法

所有测试代码均有明确标记，删除即可回滚：

1. `module_items.py`：删除 `# === MEIO 1493: INCOMING ASSET REVIEW INJECTION ===` 区块
2. 删除 `incoming_items.py`
3. `module_scenes.py`：删除 `town_26/27/28_center` 三行
4. `module_parties.py`：删除 `town_26/27/28` 三行
5. `module.ini`：删除 `# === MEIO1493 INCOMING TEST RESOURCES ===` 区块（或从 `.bak` 恢复）
6. `Meio1493/Resource/`、`Textures/`：删除解压的新文件（对照 `extract_incoming.py` 的输出清单）

---

## 九、提交记录

```
ea2eedf fix: register_brfs without .brf extension (game appends it)
0f3322d add: register_brfs.py to auto-register new BRFs in module.ini
5eb4666 fix: move test towns into towns_begin..towns_end range
8f4c90d fix: correct extract paths to Meio1493/Resource
08c68d2 fix: rename test towns to town_26/27/28 (avoid d2026 conflict)
6d75ffb fix: replace invalid itc_* with valid capabilities
cadf208 fix: add missing imports to incoming_items.py
d5dbde9 fix: move incoming_items.py to root (fix import path)
2cd5bfd tool: one-click extractor for incoming assets
df0f3c1 test: import incoming assets for in-game review (288 items, 3 test towns)
```
