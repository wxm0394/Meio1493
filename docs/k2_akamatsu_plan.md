# K2 越中公方 → 赤松 改动方案（草案）

> 状态：待用户批准。本文件只记录调研和方案，不含任何代码改动。
> 作者：Perplexity（研究与审查角色）。基准：main @ f934479，日期 2026-10-16。
> 规则对照：D3（id 不改）、D7（可靠/待核对）、D11、D14、D15、D16、D17、D18。不触碰 HANDOFF 红线清单中的任何文件。

## 1. 依据

- `docs/nine_factions.md`（用户定稿，D2'）的九家为：细川、大内、山名、赤松、畠山总州家、畠山尾州家、六角、尼子、朝仓。其中没有越中公方。
- 当前槽位（读自 `module_factions.py` 与 `languages/cns/factions.csv`）：

| 槽位 | 代码英文名 | 中文显示名 | 对应定稿 |
|---|---|---|---|
| kingdom_1 | Rokkaku Clan | 六角家 | 六角 |
| **kingdom_2** | **Ashikaga Shogunate** | **越中公方** | **无（赤松缺位）** |
| kingdom_3 | Hatakeyama Clan | 畠山家 | 畠山尾州家（君主为畠山尚顺） |
| kingdom_4 | Asakura Clan | 朝仓家 | 朝仓 |
| kingdom_5 | Ouchi Clan | 大内家 | 大内 |
| kingdom_6 | Yamana Clan | 山名家 | 山名 |
| kingdom_7 | Hosokawa Clan | 细川京兆家 | 细川 |
| kingdom_8 | Hatakeyama Soshu Clan | （读取时无中文名） | 畠山总州家 |
| kingdom_9 | Amago Clan | （读取时无中文名） | 尼子 |

- 结论：其余八家各占一槽，kingdom_2 是赤松唯一可用的位置。（Muse 10 月 11 日提交 "faction expansion plan for K8/K9 and K2 replacement" 与此一致。）
- 注意：K8/K9 在 10 月 15 日已有"完整实装"提交，上表中它们的中文名是读取当时的状态，需以最新 main 为准。

## 2. 显示层改动（低风险，只改名字，id 不动）

| 文件 | 现值 | 建议值 |
|---|---|---|
| `module_factions.py` kingdom_2 | `"Ashikaga Shogunate"`，颜色 `0xCCBB99` | 英文名改 `"Akamatsu Clan"`；颜色待定（定稿色系：纯白、银灰；D15 要求同势力色系统一且不与他家冲突，需核对后定） |
| `module_factions.py` culture_2 | `"Ashikaga"` | `"Akamatsu"` |
| `languages/cns/factions.csv` | `fac_kingdom_2\|越 中 公 方` | `赤 松 家`（D16：汉字间加空格） |
| `languages/cns/factions.csv` | `fac_culture_2\|越 中 文 化` | `赤 松 文 化` |

未核对：其他语言目录（cnt、en 等）、`d2026_*.py` 中引用 kingdom_2 或 Ashikaga 的位置。

## 3. 君主与武将（D7 标注）

| 槽位 | 现名 | 建议 | 标注 | 说明 |
|---|---|---|---|---|
| `trp_kingdom_2_lord` | 足利义材 | 赤松政则 | 可靠 | 播磨、备前、美作守护；1469 年筑置塩城；1496 年 4 月去世 |
| `trp_knight_2_*` | 神保长诚、椎名庆胤等 20 人 | 待补 | 见下 | 目前仅以下人物有出处 |

有出处的赤松家臣候选：

- 浦上则宗：赤松氏重臣，侍所所司代。标注：可靠。
- 别所则治：东播磨守护代。标注：可靠。
- 宇野政秀：西播磨守护代。标注：可靠。
- 小寺重职：仅在一份论文片段中与浦上、别所并列出现。标注：待核对（姓名与身份）。

其余槽位本文不编造名字（D7：拿不准标待核对，不阻断；D14：宁缺毋滥）。补齐前，这些槽位是保留原名还是用占位名，由用户决定。

其他发现：

- `trp_kingdom_2_pretender` 现为足利义澄，而 `trp_knight_1_13` 也是足利义澄（细川方），同一人物出现两次，需要处理。
- `trp_vaegir_*` 系列兵种显示名是神保、放生津、越中，需按赤松兵线重命名。定稿描述：单手太刀精锐、人少质高；弱点是数量少、招募贵；直垂加乌帽子；纯白、银灰。具体兵种名需另行设计，本文不拟定。

## 4. 据点

- 现状（`docs/s5_status_audit.md`，早于 K8/K9 实装，需重新核对）：kingdom_2 开局 4 城 8 堡 0 村。
- `languages/cns/parties.csv` 中的越中据点：放生津城（town_8）、富山城（town_9）、增山城（town_11）、松仓城（town_13）。城堡的归属未逐一核对。
- 赤松史实本城：置塩城（播磨国，1469 年赤松政则所筑，其后赤松氏五代居城）；旧本城为白旗城。
- 问题：现有 22 座城镇里没有播磨、备前的据点。需要地图决策：
  - a. 把若干现有城镇改名并迁到播磨、备前；
  - b. 新增据点（涉及地图与 D5）；
  - c. 暂把赤松放在距离最近的现有据点，之后再调。
- D17 规定地图选定前不改据点分配。10 月 12 日 `map-migration` 已合并，是否视为"地图已选定"，需用户确认。
- 越中四城的去向建议（设计建议，待批准）：划给 kingdom_3（畠山尾州家）。理由：神保长诚是畠山政长的重臣，义材投奔神保；`troops.csv` 中神保庆宗已在 kingdom_3 名单里。

## 5. 足利义材的处置（三选一，待用户决定）

事实：1493 年政变后被幽禁，6 月 29 日夜逃出，7 月抵达越中放生津，在放生津约 5 年。

- A. 作为 kingdom_7 的僭位者。未核对 kingdom_7 是否已有僭位者槽位。
- B. 作为事件人物或流亡 NPC，驻畠山尾州家境内。
- C. 不入游戏。

涉及机制的方案须遵守 D18：先做最小实验，逐项经用户批准。

## 6. 其他影响

- 开局日期：赤松取代越中公方后，开局不必卡在义材抵达越中之后。
- 外交配对：定稿为赤松对山名，不变。
- 赤松政则 1496 年 4 月去世，可作后续事件（不在本方案范围内）。

## 7. 验证清单（D12：静态与实机分开单列）

静态（由脚本输出为准）：

- `python2 compile.py` 0 错误；
- `python3 tools/guard_adult_system.py` PASS；
- 全仓库检索 `越 中 公 方`、`Ashikaga Shogunate`、`越 中 文 化` 无残留（范围需先确认）。

实机（用户亲自验证）：

- 新档中势力列表、外交界面、兵种树界面显示为赤松；
- 原越中据点归属符合预期；
- 君主名正确；无英文或旧名残留。

## 8. 本地取用方式

```
git fetch origin perplexity/k2-akamatsu-plan
git show origin/perplexity/k2-akamatsu-plan:docs/k2_akamatsu_plan.md
```

本分支只含本文件，合并前不会改变任何游戏数据。

## 9. 未核实与风险

- 赤松政则 1493 年的具体处境及与细川的关系：未核实。
- 小寺重职的姓名与身份：待核对。
- 据点归属写在 `module_scripts.py` 与 `d2026_scripts.py` 的 game_start 中，因文件过大本人无法完整读取，需由 Antigravity 导出。
- 重复人物、其他语言目录的 kingdom_2 引用：未全面核对。

## 10. 参考来源

- 姫路市，置塩城跡：https://www.city.himeji.lg.jp/kanko/0000001839.html
- 兵庫県立歴史博物館，置塩城：https://rekihaku.pref.hyogo.lg.jp/castle/okishio/
- 赤松政則（日文维基）：https://ja.wikipedia.org/wiki/%E8%B5%A4%E6%9D%BE%E6%94%BF%E5%89%87
- 播磨戦国史 通史：http://www2.harimaya.com/sengoku/sengokusi/harim_01.html
- 赤松一族 置塩城下散策記：http://www2.harimaya.com/akamatu/html/ak_okijoka.html
- 京都大学学術リポジトリ（小寺重職的出处）：https://repository.kulib.kyoto-u.ac.jp/bitstreams/9c138f7c-93f6-4427-a8d0-553a8e47e837/download
- 放生津幕府 年表（射水市新湊博物館）：https://shinminato-museum.jp/_wp/wp-content/uploads/2023/11/770d170e30e69424ec6c1538be1e941c.pdf
- 放生津八幡宮 略記：https://www.houjyoudu.com/new-page-csyw
- 射水商工会議所，放生津城散歩：https://imizucci.jp/wp/wp-content/uploads/historia7-houjyoudujyoukasanpo.pdf
