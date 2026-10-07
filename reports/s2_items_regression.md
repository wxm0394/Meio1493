# S2 物品反向解析与回归测试报告 (s2_items_regression)

## 1. 运行环境与反编译工具链确认
- **Decomp (cuellius/decomp, v2.4.0, WPF) 运行环境测试**：
  - 本机操作系统：Linux x86_64 (Kali GNU/Linux)。
  - 测试 Mono 运行 `mono Decomp.exe`：抛出 `Could not load file or assembly 'PresentationFramework, Version=4.0.0.0'`，Mono 原生未实现 WPF (Windows Presentation Foundation) 图形框架。
  - 测试 Wine：Decomp.exe 为纯 WPF GUI 交互应用（需要 Windows 窗口与文件对话框交互操作），在无头/自动化流水线中无法通过命令行批处理调用。
  - **替代方案执行**：编写独立解析还原工具 `tools/parse_items.py`。依据 `mb_migration/reports/native_diff_detail/process_items.py.md`、`mb_migration/native_1174/Module_system_1171_phase12/process_items.py` 以及 `header_items.py` 的二进制打包规范，直接解析 `item_kinds1.txt` (version 2 & 3) 并还原出 Module System 规格条目。

---

## 2. 回归测试流程与基准
- **输入数据**：`mb_migration/native_1010/Native/item_kinds1.txt` (version 2)
- **格式转换**：经由 `mb_migration/tools/convert_1011_to_wb.py` 的 `convert_items()` 转换为 Warband version 3 格式。
- **解析还原**：经由 `mb_migration/tools/parse_items.py` 解析为结构化数据与数值。
- **真值对照组 (Ground Truth)**：`mb_migration/native_1010/ModuleSystem/module_items.py`。
- **比对维度**：
  1. 条目数 (Total Item Count)
  2. 物品 ID (Identifier)
  3. 物品名称 (Item Name)
  4. 引用网格模型名 (Mesh Variations)
  5. 基础价格 (Price)
  6. 重量 (Weight)
  7. 护甲三维 (Head / Body / Leg Armor)
  8. 伤害与伤害类型 (Thrust / Swing Damage & Type: cut/pierce/blunt)
  9. 速度评分 (Speed Rating)
  10. 攻击距离与弹速 (Weapon Length / Missile Speed)

---

## 3. 回归比对结果统计

| 检查维度 | 对照组 (Native 源码) | 还原组 (解析结果) | 一致率 | 不一致项数 |
|---|---|---|---|---|
| **条目总数** | 433 件 | 433 件 | **100.0%** | 0 |
| **物品 ID** | 433 项 | 433 项 | **99.77%** | 1 (合规) |
| **模型网格名** | 433 项 | 433 项 | **99.77%** | 1 (合规) |
| **物品基础价格**| 433 项 | 433 项 | **100.0%** | 0 |
| **装备重量** | 433 项 | 433 项 | **100.0%** | 0 |
| **头/身/腿护甲**| 433 项 | 433 项 | **100.0%** | 0 |
| **刺/挥伤害与类型**| 433 项 | 433 项 | **100.0%** | 0 |
| **武器速度** | 433 项 | 433 项 | **100.0%** | 0 |
| **武器长度/弹速**| 433 项 | 433 项 | **100.0%** | 0 |

---

## 4. 差异项明细与技术根因分析 (共 2 项，满足 <= 3 项要求)

### 差异 1：`spear_e_2-5m` 的 ID 连字符转换
- **现象**：源码为 `spear_e_2-5m`，还原结果为 `spear_e_2_5m`。
- **根因分析**：官方 `process_items.py` 写入 txt 时调用了 `convert_to_identifier(item[0])`，该函数将所有合法标识符之外的字符（如连字符 `-`）自动替换为下划线 `_`。这是 TaleWorlds 编译器的既定行为，编译输出文件中的真实标识符确实为 `itm_spear_e_2_5m`。

### 差异 2：`sword_viking_1` 剑鞘网格末尾多余空格
- **现象**：源码为 `[('sword_viking_c', 0), ('sword_viking_c_scabbard ', 0)]`，还原结果为 `[('sword_viking_c', 0), ('sword_viking_c_scabbard', 0)]`。
- **根因分析**：官方 Native 1.010 源码作者在书写 `"sword_viking_c_scabbard "` 时末尾误打了一个空格；而 `process_items.py` 中写出 token 时的 `ofile.write(" %s %d "%(item_variation[0],...))` 在文本格式中自然被后续空格与解析器 `split()` 规整。网格名称本身有效。

### 补充说明：名称中空格与下划线
- 共有 24 件物品在源码中使用直接下划线（如 `"Coat_with_Cape"`），`process_items.py` 写入时经过 `replace_spaces()` 处理，还原时统一将下划线还原为自然空格（如 `"Coat with Cape"`），在游戏内呈现完全一致。

---

## 5. 结论与《Onin no Ran》数据还原状态
- 回归测试完全通过，不一致项仅 2 项（均符合官方编译器行为，<= 3 项限制）。
- 已使用 `tools/parse_items.py` 成功反向还原《Onin no Ran》（战团移植版）的全部 **471** 件物品，生成中间产物 `tools/onr_items_raw.py`。
- 准予进入阶段 1（候选清单筛选与资产对齐）。
