# S4 七大日本势力兵种平衡性与横向对比报告 (docs/s4_balance.md)
> **阶段说明**：本报告由 `tools/compare_troops.py` 自动分析生成，严格遵循 D1~D10 与阶段 2 平衡性指标。
---
## 1. 七大势力战术定位与核心指标横向总表

| 势力名称 | 战术标签 | 兵种数 | 均级 (Lv) | 平均 HP | 综合甲防均值 | 骑兵数量 / 占比 | 估算周俸均值 | 核心战术优缺点 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **南近江六角氏 (Rokkaku Clan)** | `枪阵克骑 / 零骑兵` | 10 | 15.4 | **51.6** | **85.3** | **0 (0.0%)** | ~37 贯 | 长枪大阵克骑、甲贺忍军游击暗杀，完全零骑兵（纯步兵集团） |
| **越中公方·正统幕府派 (Ashikaga Shogunate)** | `薙刀僧兵 / 少数精锐骑` | 10 | 15.4 | **51.2** | **94.0** | **1 (10.0%)** | ~37 贯 | 北陆严寒重铠、薙刀僧兵集团突击、放生津御供众单骑兵精英 |
| **河内纪伊畠山氏 (Hatakeyama Clan)** | `僧兵钝器 / 狂热死斗` | 6 | 14.7 | **51.8** | **89.8** | **0 (0.0%)** | ~35 贯 | 根来寺僧兵金刚铁棒钝器众、杂贺狙击猎师、死斗高士气，完全零骑兵 |
| **越前朝仓氏 (Asakura Clan)** | `重步强慢 / 野太刀` | 9 | 15.0 | **52.4** | **99.1** | **1 (11.1%)** | ~36 贯 | 一乘谷奉公众重步兵坚不可摧但移速慢、太刀头野太刀破甲、宗滴先锋单骑兵 |
| **周防大内氏 (Ouchi Clan)** | `弓强步弱 / 水军海贼` | 9 | 15.0 | **51.2** | **99.9** | **1 (11.1%)** | ~36 贯 | 西国弓术超群、警固水军海贼标枪战斧突袭、陶氏鹿装先锋具装骑兵 |
| **但马山名氏 (Yamana Clan)** | `铁壁坚盾 / 纯步山岳` | 10 | 15.4 | **52.9** | **96.0** | **0 (0.0%)** | ~37 贯 | 但马铁壁坚盾士（战锤+大木盾）、竹田山岳步兵高血厚甲、完全零骑兵 |
| **京都细川京兆家 (Hosokawa Clan)** | `平衡昂贵 / 龙马旗本` | 9 | 17.2 | **52.3** | **110.2** | **1 (11.1%)** | ~41 贯 | 畿内正规军全兵种平衡但军费极昂贵、龙面甲旗本重骑兵 |

---

## 2. 战术长短板与无全能势力检查 (Pass/Fail)

1. **六角氏 (`fac_kingdom_1`)**: [PASS]
   - **优势**: 枪方阵（超长枪反骑极强）、甲贺忍军（高机动与高伤手里剑暗杀）。
   - **短板**: **0 骑兵**，大地图野战遇高机动轻骑需依托枪阵防守，缺乏大纵深追击能力。

2. **越中公方 (`fac_kingdom_2`)**: [PASS]
   - **优势**: 越中薙刀僧兵与金刚头长柄范围杀伤强，寒地步甲厚重。
   - **短板**: 骑兵仅 1 款放生津御供众（占比 10%），步战动作略慢，射手成型成本高。

3. **畠山氏 (`fac_kingdom_3`)**: [PASS]
   - **优势**: 根来僧兵手持铁棒/钝器，破盾敲甲极强且俘虏率极高；杂贺猎师精准狙杀；高昂决死士气。
   - **短板**: **0 骑兵**，成建制兵种树仅 6 款，战术纵深窄，面对射手齐射缺乏坚盾遮蔽。

4. **朝仓氏 (`fac_kingdom_4`)**: [PASS]
   - **优势**: 一乘谷奉公众重甲重步阵极硬，野太刀头双手近战爆发极高，大弓士长弓破甲。
   - **短板**: 步兵移动速度普遍迟缓（敏捷低/甲重），骑兵仅朝仓宗滴先锋旗本 1 款（占比 11.1%）。

5. **大内氏 (`fac_kingdom_5`)**: [PASS]
   - **优势**: 弓箭火力冠绝西国；水军海贼配备投掷战斧与圆盾近战骁勇；陶氏骑兵乘 deer_horse 冲击强劲。
   - **短板**: 常规正规枪步兵护甲薄弱，若弓手与水军被突进贴脸极易溃败。

6. **山名氏 (`fac_kingdom_6`)**: [PASS]
   - **优势**: 但马铁壁坚盾士持有厚重木盾与战锤，抗线推进坚韧，阵线稳固。
   - **短板**: **0 骑兵**，缺乏重型爆发武器，杀伤效率较低，多为消耗肉搏战。

7. **细川氏 (`fac_kingdom_7`)**: [PASS]
   - **优势**: 兵种结构严整完备，大铠重甲精良，配有龙面甲战马旗本骑兵。
   - **短板**: 招募与升级维护周俸极其昂贵，一旦遭受重大折损极难快速恢复。

---

## 3. 各势力全兵种详细数据矩阵

### 3.1 南近江六角氏 (Rokkaku Clan)

| 兵种 ID | 显示名 | 等级 | HP | 头部甲防 | 身体甲防 | 腿部甲防 | 是否骑兵 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `swadian_recruit` | Rokkaku Ashigaru Recruit | Lv.4 | 42 | 3 | 7 | 4 | 🛡️ 步兵 |
| `swadian_militia` | Rokkaku Yari Ashigaru | Lv.9 | 46 | 21 | 10 | 10 | 🛡️ 步兵 |
| `swadian_skirmisher` | Rokkaku Yumi Ashigaru | Lv.9 | 43 | 21 | 10 | 10 | 🛡️ 步兵 |
| `swadian_footman` | Rokkaku Nobushi Jizamurai | Lv.14 | 50 | 22 | 40 | 38 | 🛡️ 步兵 |
| `swadian_crossbowman` | Rokkaku Koga Shinobi | Lv.15 | 50 | 14 | 10 | 10 | 🛡️ 步兵 |
| `swadian_infantry` | Rokkaku Kannonji Spearman | Lv.15 | 53 | 44 | 44 | 40 | 🛡️ 步兵 |
| `swadian_sergeant` | Rokkaku Yari Phalanx Master | Lv.21 | 58 | 46 | 46 | 42 | 🛡️ 步兵 |
| `swadian_sharpshooter` | Rokkaku Koga Jonin | Lv.22 | 55 | 16 | 12 | 24 | 🛡️ 步兵 |
| `swadian_man_at_arms` | Rokkaku Veteran Samurai | Lv.20 | 57 | 46 | 46 | 42 | 🛡️ 步兵 |
| `swadian_knight` | Rokkaku Hatamoto Master | Lv.25 | 62 | 45 | 70 | 60 | 🛡️ 步兵 |

### 3.2 越中公方·正统幕府派 (Ashikaga Shogunate)

| 兵种 ID | 显示名 | 等级 | HP | 头部甲防 | 身体甲防 | 腿部甲防 | 是否骑兵 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `vaegir_recruit` | Ashikaga Ashigaru Recruit | Lv.4 | 42 | 3 | 7 | 4 | 🛡️ 步兵 |
| `vaegir_footman` | Ashikaga Yari Ashigaru | Lv.9 | 46 | 21 | 10 | 10 | 🛡️ 步兵 |
| `vaegir_skirmisher` | Ashikaga Yumi Ashigaru | Lv.9 | 43 | 21 | 10 | 10 | 🛡️ 步兵 |
| `vaegir_veteran` | Jinbo Kokujin Samurai | Lv.15 | 53 | 44 | 38 | 36 | 🛡️ 步兵 |
| `vaegir_archer` | Ashikaga Huntsman Bowman | Lv.14 | 45 | 21 | 10 | 24 | 🛡️ 步兵 |
| `vaegir_infantry` | Etchu Naginata Sohei | Lv.16 | 54 | 22 | 40 | 38 | 🛡️ 步兵 |
| `vaegir_guard` | Etchu Master Naginata Sohei | Lv.22 | 61 | 46 | 46 | 42 | 🛡️ 步兵 |
| `vaegir_marksman` | Hojozu Master Archer | Lv.21 | 54 | 44 | 44 | 40 | 🛡️ 步兵 |
| `vaegir_horseman` | Hojozu Retainer | Lv.19 | 54 | 44 | 46 | 42 | 🛡️ 步兵 |
| `vaegir_knight` | Hojozu Gokoshu Cavalry | Lv.25 | 60 | 46 | 71 | 60 | 🐎 骑兵 |

### 3.3 河内纪伊畠山氏 (Hatakeyama Clan)

| 兵种 ID | 显示名 | 等级 | HP | 头部甲防 | 身体甲防 | 腿部甲防 | 是否骑兵 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `khergit_tribesman` | Hatakeyama Ashigaru Recruit | Lv.4 | 42 | 3 | 7 | 4 | 🛡️ 步兵 |
| `khergit_skirmisher` | Hatakeyama Yumi Ashigaru | Lv.9 | 43 | 21 | 10 | 10 | 🛡️ 步兵 |
| `khergit_horseman` | Yusa Assault Samurai | Lv.15 | 54 | 22 | 44 | 40 | 🛡️ 步兵 |
| `khergit_horse_archer` | Negoroji Tetsubo Sohei | Lv.16 | 58 | 15 | 40 | 38 | 🛡️ 步兵 |
| `khergit_veteran_horse_archer` | Saika Elite Bowman | Lv.22 | 55 | 21 | 46 | 42 | 🛡️ 步兵 |
| `khergit_lancer` | Hatakeyama Vanguard Master | Lv.22 | 59 | 46 | 70 | 60 | 🛡️ 步兵 |

### 3.4 越前朝仓氏 (Asakura Clan)

| 兵种 ID | 显示名 | 等级 | HP | 头部甲防 | 身体甲防 | 腿部甲防 | 是否骑兵 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `nord_recruit` | Asakura Ashigaru Recruit | Lv.4 | 42 | 3 | 7 | 4 | 🛡️ 步兵 |
| `nord_footman` | Asakura Yari Ashigaru | Lv.9 | 49 | 21 | 10 | 10 | 🛡️ 步兵 |
| `nord_huntsman` | Asakura Yumi Ashigaru | Lv.9 | 43 | 21 | 10 | 10 | 🛡️ 步兵 |
| `nord_trained_footman` | Asakura Jizamurai | Lv.14 | 53 | 15 | 38 | 36 | 🛡️ 步兵 |
| `nord_archer` | Asakura Yumi Samurai | Lv.15 | 50 | 15 | 40 | 38 | 🛡️ 步兵 |
| `nord_warrior` | Asakura Tachi Group | Lv.16 | 55 | 44 | 44 | 40 | 🛡️ 步兵 |
| `nord_veteran` | Ichijodani Hoko-shu | Lv.21 | 61 | 46 | 71 | 60 | 🛡️ 步兵 |
| `nord_champion` | Asakura Soteki Vanguard | Lv.25 | 63 | 45 | 71 | 60 | 🐎 骑兵 |
| `nord_veteran_archer` | Ichijodani Master Bowman | Lv.22 | 56 | 45 | 46 | 42 | 🛡️ 步兵 |

### 3.5 周防大内氏 (Ouchi Clan)

| 兵种 ID | 显示名 | 等级 | HP | 头部甲防 | 身体甲防 | 腿部甲防 | 是否骑兵 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `rhodok_tribesman` | Ouchi Ashigaru Recruit | Lv.4 | 42 | 3 | 7 | 4 | 🛡️ 步兵 |
| `rhodok_spearman` | Ouchi Yari Ashigaru | Lv.9 | 46 | 21 | 10 | 10 | 🛡️ 步兵 |
| `rhodok_crossbowman` | Ouchi Yumi Ashigaru | Lv.9 | 43 | 21 | 10 | 10 | 🛡️ 步兵 |
| `rhodok_trained_spearman` | Ouchi Keigo-shu Marine | Lv.15 | 51 | 21 | 38 | 36 | 🛡️ 步兵 |
| `rhodok_veteran_spearman` | Ouchi Samurai | Lv.16 | 54 | 44 | 44 | 40 | 🛡️ 步兵 |
| `rhodok_sergeant` | Ouchi Kango Elite Guard | Lv.21 | 58 | 46 | 71 | 60 | 🛡️ 步兵 |
| `rhodok_trained_crossbowman` | Ouchi Yumi Samurai | Lv.15 | 50 | 15 | 40 | 38 | 🛡️ 步兵 |
| `rhodok_veteran_crossbowman` | Ouchi Master Bowman | Lv.21 | 54 | 46 | 46 | 42 | 🛡️ 步兵 |
| `rhodok_sharpshooter` | Sue Vanguard Cavalry | Lv.25 | 63 | 45 | 71 | 60 | 🐎 骑兵 |

### 3.6 但马山名氏 (Yamana Clan)

| 兵种 ID | 显示名 | 等级 | HP | 头部甲防 | 身体甲防 | 腿部甲防 | 是否骑兵 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `sarranid_recruit` | Yamana Ashigaru Recruit | Lv.4 | 42 | 3 | 7 | 4 | 🛡️ 步兵 |
| `sarranid_footman` | Yamana Yari Ashigaru | Lv.9 | 49 | 21 | 10 | 10 | 🛡️ 步兵 |
| `sarranid_skirmisher` | Inaba Huntsman Bowman | Lv.9 | 43 | 21 | 10 | 10 | 🛡️ 步兵 |
| `sarranid_veteran_footman` | Tajima Jizamurai | Lv.14 | 53 | 15 | 38 | 36 | 🛡️ 步兵 |
| `sarranid_archer` | Inaba Trained Bowman | Lv.15 | 50 | 15 | 40 | 38 | 🛡️ 步兵 |
| `sarranid_infantry` | Tajima Iron Shieldman | Lv.16 | 57 | 21 | 44 | 40 | 🛡️ 步兵 |
| `sarranid_guard` | Takeda Mountain Samurai | Lv.21 | 61 | 46 | 46 | 42 | 🛡️ 步兵 |
| `sarranid_master_archer` | Inaba Master Bowman | Lv.21 | 54 | 44 | 46 | 42 | 🛡️ 步兵 |
| `sarranid_horseman` | Yamana Veteran Defender | Lv.20 | 58 | 46 | 46 | 42 | 🛡️ 步兵 |
| `sarranid_mamluke` | Yamana Master Defender | Lv.25 | 62 | 46 | 71 | 60 | 🛡️ 步兵 |

### 3.7 京都细川京兆家 (Hosokawa Clan)

| 兵种 ID | 显示名 | 等级 | HP | 头部甲防 | 身体甲防 | 腿部甲防 | 是否骑兵 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `hosokawa_ashigaru_recruit` | Hosokawa Ashigaru Recruit | Lv.4 | 42 | 21 | 7 | 4 | 🛡️ 步兵 |
| `hosokawa_ashigaru` | Hosokawa Ashigaru | Lv.9 | 45 | 21 | 10 | 10 | 🛡️ 步兵 |
| `hosokawa_yari_ashigaru` | Hosokawa Yari Ashigaru | Lv.14 | 50 | 22 | 44 | 40 | 🛡️ 步兵 |
| `hosokawa_yumi_ashigaru` | Hosokawa Yumi Ashigaru | Lv.14 | 45 | 21 | 10 | 10 | 🛡️ 步兵 |
| `hosokawa_samurai_retainer` | Hosokawa Samurai Retainer | Lv.19 | 55 | 46 | 46 | 42 | 🛡️ 步兵 |
| `hosokawa_yumi_samurai` | Hosokawa Yumi Samurai | Lv.19 | 52 | 16 | 46 | 42 | 🛡️ 步兵 |
| `hosokawa_samurai` | Hosokawa Samurai | Lv.24 | 60 | 46 | 71 | 60 | 🛡️ 步兵 |
| `hosokawa_master_bowman` | Hosokawa Master Bowman | Lv.24 | 57 | 45 | 71 | 60 | 🛡️ 步兵 |
| `hosokawa_hatamoto_cavalry` | Hosokawa Hatamoto Cavalry | Lv.28 | 65 | 45 | 74 | 62 | 🐎 骑兵 |

