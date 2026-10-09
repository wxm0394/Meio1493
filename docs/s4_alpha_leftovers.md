# S4 阿尔法文字日本化残余项清单 (Leftovers Report)

> **阶段说明**：本文件为 **阶段 1 交付报告**，记录势力、人物与据点日本化后的完成项与残余项扫描结果。

---

## 1. 阶段 1 已完成日本化项目

1. **国家势力与文化 (7国完整覆盖)**：
   - `fac_kingdom_1`: Rokkaku Clan (南近江六角氏)
   - `fac_kingdom_2`: Ashikaga Shogunate (越中公方·正统幕府派)
   - `fac_kingdom_3`: Hatakeyama Clan (河内纪伊畠山氏)
   - `fac_kingdom_4`: Asakura Clan (越前朝仓氏)
   - `fac_kingdom_5`: Ouchi Clan (周防大内氏)
   - `fac_kingdom_6`: Yamana Clan (但马山名氏)
   - `fac_kingdom_7`: Hosokawa Clan (京都细川京兆家政权)
   - 文化 1~6 (`culture_1`~`culture_6`) 均已更名为对应日本大名家族名。
   - 7 大形容词 (`str_kingdom_1_adjective` ~ `str_kingdom_7_adjective`) 均更新为日本势力名。
2. **君主与领主、贵妇 (154 人全覆盖)**：
   - 7 位君主：六角高赖、足利义材、畠山尚顺、朝仓贞景、大内政弘、山名政丰、细川政元。
   - 6 位王位觊觎者：六角次郎、足利义澄、畠山基家、斯波义宽、大内重弘、山名俊丰。
   - 120 位正式领主（含细川 7 位宿老重臣在内的全日本名册）。
   - 121 位贵妇全部替换为日式女性名（Aya, Chiyo, Sen, Yodo, Oichi, Matsu 等）。
3. **据点地名 (180 处全覆盖)**：
   - 22 个城镇（一乘谷、敦贺、门司、芥川山、山口馆、室町第、观音寺、放生津、富山、和歌山、增山、金崎、松仓、高屋、下关、水口、饭盛山、根来寺、此隅山、出石、鸟取、米子）。
   - 48 座城堡（永原城、竹田城、浅井城、淀城、越水城、茨木城、伊丹城等）。
   - 110 个村庄（全部替换为日本各令制国对应庄、村名）。
4. **称号体系 (Title System)**：
   - 彻底废除 Count, Jarl, Boyar, Sultan, Emir, Noyan 等欧洲/中东头衔。
   - 君主对应头衔：Daimyo (大名), Shogun (将军/公方), Kanrei (管领)。
   - 领主与贵妇对应头衔：Lord {s0} (殿) / Lady {s0} (御前/方)。

---

## 2. 词表扫描残余项 (Leftovers)

经对编译产物 `conversation.txt`、`factions.txt`、`quick_strings.txt` 全局扫描：

| 残余类别 | 残余项位置 | 涉及词汇与内容 | 后续处理建议 |
| :--- | :--- | :--- | :--- |
| **同伴NPC背景故事** | `conversation.txt` (约 28 处) | 同伴（如 Marnid, Ymira, Rolf 等）提及 Calradia、Suno、Praven 等旧世界出生地。 | 后续同伴日本化阶段统一改写生平列传。 |
| **旅行者/村民闲聊传闻** | `conversation.txt` (约 20 处) | 平民日常闲聊中提到 Calradia 传说或旧卡拉迪亚地理。 | 后续对话润色阶段统一批量替换为战国日本地理与幕府传闻。 |
| **未启用旧野怪势力** | `factions.txt` (2 处) | `fac_black_khergits`, `fac_khergits`（Native 遗留隐藏势力，不出现在游戏世界地图中）。 | 不影响游戏内显示，可保留为内部占位。 |

---

## 3. 验收结论
阶段 1 核心目标（7大势力、君主、领主、据点、称号全面日本化，地图与界面无欧洲领主/据点名称）已 100% 达成，编译 0 错误，成人红线守卫 100% 通过。
