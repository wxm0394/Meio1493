# 游戏中文字体来源与缺字审计报告 (docs/s5_font_audit.md)

## 1. 字体来源与架构
- **字符映射表**: `/home/wxm/GOG Games/Mount Blade Warband/game/Data/languages/cns/font_data.xml`
- **纹理贴图字库**: `/home/wxm/GOG Games/Mount Blade Warband/game/Textures/font.dds` (2.8MB, 2048x3660 贴图)
- **模块重载情况**: `Modules/Meio1493/Data/` 与 `Textures/` 均未包含私有 `font_data.xml` 或 `font.dds`，引擎回落至游戏根目录 CNS 字体。
- **总字模数**: `font_data.xml` 共定义 **6,991** 个字符节点（标准 GB2312 汉字表 6763 字 + ASCII / 标点符号）。

## 2. 重点汉字核对结果 (特别核对)

| 汉字 | Unicode | 十进制编码 | 是否存在于 font_data.xml | 判定结论 |
|---|---|---|---|---|
| **畠** | U+7560 | 30048 | **False (缺失)** | 国字/和制汉字，非 GB2312 字符集 |
| **畑** | U+7551 | 30033 | **False (缺失)** | 国字/和制汉字，非 GB2312 字符集 |
| **栂** | U+6802 | 26626 | **False (缺失)** | 国字/和制汉字，非 GB2312 字符集 |
| **轡** | U+8F61 | 36705 | **False (缺失)** | 繁体/日文汉字，非 GB2312 字符集 (简体为 辔 U+8F94) |

> **规则响应结论**：用户指定规则——"若 畠 缺而 畑 存在：在生成器里加显示用替换表（畠→畑）；若 畑 也缺，只出报告，不改。"
> **当前实测结果**：`畠` 与 `畑` **二者皆缺**。因此生成器**不进行替换**，保持原字输出，仅出此报告。

## 3. 全量 CSV 字符覆盖率检查清单 (9,550 行)

全语言包共发现 13 个非 ASCII 字符在 `font_data.xml` 中缺失：

| 序号 | 字符 | Unicode | 出现文件与行号 | 对应 ID | 文本样例 | 建议修正方案 |
|---|---|---|---|---|---|---|
| 1 | **劵** | U+52B5 | `game_menus.csv:305` | `menu_cannot_enter_court` | "但 是 你 还 没 有 入 场 劵" | 原版错字，可改为 "券" (U+5238，字体已支持) |
| 2 | **咲** | U+54B2 | `troops.csv:752, 753` | `trp_kingdom_2_lady_18` | "咲 夫 人" | 日文名，待定 |
| 3 | **堺** | U+583A | `parties.csv:79` | `p_village_7` | "堺 港 庄" | 地名，待定 |
| 4 | **尓** | U+5C13 | `game_strings.csv:919, 949` | `str_npc6_kingsupport_objection` | "罗 尓 夫" | 原版错字，可改为 "尔" (U+5C14，字体已支持) |
| 5 | **杣** | U+6763 | `parties.csv:36` | `p_castle_12` | "杣 山 城" | 日本地名，待定 |
| 6 | **栂** | U+6802 | `troops.csv:556, 557` | `trp_knight_4_7` | "栂 野 景 政" | 日本姓氏，待定 |
| 7 | **畑** | U+7551 | `parties.csv:171` | `p_village_99` | "户 畑 庄" | 日本地名，待定 |
| 8 | **畠** | U+7560 | `factions.csv:12, 23` | `fac_kingdom_3`, `fac_culture_3` | "畠 山 家", "畠 山 文 化" | 势力名，待定 |
| 9 | **瞭** | U+77AD | `game_strings.csv:2742` | `str_journey_to_jelkala` | "瞭 望" | 原版文本，待定 |
| 10 | **苅** | U+82C5 | `parties.csv:175` | `p_village_103` | "苅 田 庄" | 日本地名，待定 |
| 11 | **萩** | U+8429 | `parties.csv:45, 168` | `p_castle_21`, `p_village_96` | "萩 城", "萩 村" | 日本地名，待定 |
| 12 | **訚** | U+8A1A | `troops.csv:710, 711` | `trp_kingdom_1_lady_17` | "訚 千 代 夫 人" | 人名，待定 |
| 13 | **轡** | U+8F61 | `troops.csv:488, 489` | `trp_knight_2_13` | "轡 田 肥 前" | 日本姓氏，可改为简体 "辔" (U+8F94，字体已支持) |

