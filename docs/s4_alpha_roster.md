# S4 阿尔法势力与领主名册及地理映射规划表

> **阶段说明**：本文件为 **阶段 0 纯只读规划设计表**。严守 D1~D10 与成人红线。

---

## 1. 七大日本势力映射关系（基于原版地理相对位置）

| 原势力 ID | 原显示名 | 卡拉迪亚地理方位 | 1493 日本映射势力 | 日本地理方位 | 代表家纹 / 颜色 | 文化 ID |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `fac_kingdom_1` | Swadia (斯瓦迪亚) | 中东部平原与丘陵 | **南近江六角氏** (Rokkaku) | 近畿南近江 (观音寺城) | 结笹龙胆 / 0xEE7744 (橙赤) | `fac_culture_1` |
| `fac_kingdom_2` | Vaegirs (维吉亚) | 东北部雪原与山林 | **越中公方·正统幕府派** (Ashikaga Exile) | 北陆道越中 (放生津幕府) | 足利二引两 / 0xCCBB99 (白雪) | `fac_culture_2` |
| `fac_kingdom_3` | Khergits (库吉特) | 东南丘陵草原 | **河内纪伊畠山氏** (Hatakeyama) | 近畿河内·纪伊 (高屋城) | 畠山金轮引 / 0xCC99FF (藤紫) | `fac_culture_3` |
| `fac_kingdom_4` | Nords (诺德) | 西北部峡湾海岸 | **越前朝仓氏** (Asakura) | 北陆道越前 (一乘谷城) | 三盛木瓜 / 0x33DDDD (浅葱青) | `fac_culture_4` |
| `fac_kingdom_5` | Rhodoks (罗多克) | 西南部高地与沿海港口 | **周防大内氏** (Ouchi) | 西国山阳周防长门 (山口馆) | 大内菱 / 0x33DD33 (若草绿) | `fac_culture_5` |
| `fac_kingdom_6` | Sarranids (萨兰德) | 南部广袤荒野海岸 | **但马山名氏** (Yamana) | 西国山阴但马因幡 (此隅山城) | 山名二引两 / 0xDDDD33 (金黄) | `fac_culture_6` |
| `fac_kingdom_7` | Hosokawa Clan (细川氏) | 中央西部枢纽 (原Swadia划分) | **京都细川京兆家政权** (Hosokawa) | 近畿山城京都·摄津 (胜龙寺城) | 细川九曜 / 0x2A52BE (群青蓝) | `fac_culture_1` (近畿) |

---

## 2. 细川家 (`fac_kingdom_7`) 补齐方案与据点割划说明

### 2.1 现状与问题
- S4 阶段 B 中实装了细川家兵种树（9 个兵种）与派系槽位，但**尚未分配任何君主、领主及城镇据点**。
- 地图上 Praven（帕拉汶）与 Suno（苏诺）属于原 Swadia，处于地图最核心的西欧风格大平原，正对应近畿山城国（京都）与摄津国。

### 2.2 据点割划方案
- **将原 Swadia (`fac_kingdom_1`) 拆分为近畿两强**：
  - **细川京兆家 (`fac_kingdom_7`)** 接收西半部近畿核心都市：
    - `p_town_6` (Praven) -> **京都·室町第 (Muromachi Gosho)**
    - `p_town_4` (Suno) -> **摄津·芥川山城 / 胜龙寺城 (Akutagawayama)**
    - 4 座城堡：`p_castle_20` (Haringoth Castle -> 淀城 Yodo)、`p_castle_26` (Kelredan Castle -> 越水城 Koshimizu)、`p_castle_27` (Tevarin Castle -> 茨木城 Ibaraki)、`p_castle_35` (伊丹城 Itami)。
    - 对应附属村庄（约 10 个村庄）。
  - **六角氏 (`fac_kingdom_1`)** 保留东半部南近江与关东要道：
    - `p_town_7` (Uxkhal) -> **南近江·观音寺城 (Kannonji)**
    - `p_town_16` (Dhirim) -> **近江·甲贺水口城 (Minakuchi)**
    - 4 座城堡：`p_castle_6` (Sungetche -> 永原城)、`p_castle_13` (Ryibelet -> 浅井城)、`p_castle_24` (Dhirim Castle -> 八幡山城)、`p_castle_25` (Vyincourd -> 佐佐木城)。
    - 对应附属村庄（约 11 个村庄）。

### 2.3 `game_start` 脚本改法 (在 `module_scripts.py`)
在 `game_start` 中：
1. 原先 `(call_script, "script_give_center_to_faction_aux", "p_town_6", "fac_kingdom_1")` 改为分配给 `"fac_kingdom_7"`。
2. 原先 `(call_script, "script_give_center_to_faction_aux", "p_town_4", "fac_kingdom_1")` 改为分配给 `"fac_kingdom_7"`。
3. 对应的城堡（`p_castle_20`, `p_castle_26`, `p_castle_27`, `p_castle_35`）改为分配给 `"fac_kingdom_7"`。
4. 设置细川君主与领主：
   - 细川君主 `trp_kingdom_7_lord`（细川政元）分配 `p_town_6`（京都室町第）。
   - 将 `knight_1_8` ~ `knight_1_14` 等领主在 `game_start` 或 `module_troops.py` 中归属改至 `fac_kingdom_7`，并分配细川所属城寨。

---

## 3. 全势力君主与领主名册及史实考据标注

### 势力 1：南近江六角氏 (`fac_kingdom_1`, 驻地观音寺城)
| 槽位 ID | 角色姓名 (显示名) | 称号/官位 | 史实考据标注 | 考据说明与历史定位 |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_1_lord` | 六角高赖 (Rokkaku Takayori) | 近江守护·大名 | 【史实可靠】 | 两次抵挡幕府大军征伐的游击战大师，南近江霸主。 |
| `trp_knight_1_1` | 山内就纲 (Yamauchi Naritsuna) | 守护代·宿老 | 【史实可靠】 | 高赖心腹重臣，参与两次幕府战役。 |
| `trp_knight_1_2` | 蒲生贞秀 (Gamo Sadahide) | 日野城主 | 【史实可靠】 | 近江日野城主，名将蒲生氏乡之高祖父，文武双全。 |
| `trp_knight_1_3` | 后藤高治 (Goto Takaharu) | 六角两藤·重臣 | 【史实可靠】 | 掌管内政与军事的六角首席重臣。 |
| `trp_knight_1_4` | 进藤贞治 (Shindo Sadaharu) | 六角两藤·宿老 | 【史实可靠】 | 六角家有力奉行众。 |
| `trp_knight_1_5` | 伴长信 (Tomo Naganobu) | 甲贺伴党头领 | 【史实可靠】 | 甲贺五十三家主要领袖，支持六角游击战。 |
| `trp_knight_1_6` | 望月吉栋 (Mochizuki Yoshimine) | 甲贺望月党头领 | 【史实可靠】 | 甲贺首领，善伏击与谍报。 |
| `trp_knight_1_7` | 三云定持 (Mikumo Sadamochi) | 菩提寺城主 | 【史实可靠】 | 甲贺三云党领袖，近江国人。 |

### 势力 2：越中公方·正统幕府派 (`fac_kingdom_2`, 驻地放生津城)
| 槽位 ID | 角色姓名 (显示名) | 称号/官位 | 史实考据标注 | 考据说明与历史定位 |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_2_lord` | 足利义材 (Ashikaga Yoshiki) | 征夷大将军 (流亡) | 【史实可靠】 | 1493年4月政变被俘，闰4月出逃越中建立放生津幕府，号召讨贼。 |
| `trp_knight_2_1` | 神保长诚 (Jinbo Nagakiyo) | 越中守护代 | 【史实可靠】 | 放生津幕府东道主，主要军事与经济庇护者。 |
| `trp_knight_2_2` | 椎名庆胤 (Shiina Yoshitane) | 松仓城主 | 【史实可靠】 | 越中东部守护代，效忠义材。 |
| `trp_knight_2_3` | 石黑光义 (Ishiguro Mitsuyoshi) | 砺波郡国人 | 【待核对】 | 越中国人家臣，神保同盟。 |
| `trp_knight_2_4` | 细川政春 (Hosokawa Masaharu) | 备中守护 | 【史实可靠】 | 备中细川当主，反政元的义材派骨干。 |
| `trp_knight_2_5` | 粟屋元贞 (Awaya Motozane) | 御供众 | 【待核对】 | 若狭武田同盟派将领。 |
| `trp_knight_2_6` | 鞍川清房 (Kurakawa Kiyofusa) | 越中武士 | 【待核对】 | 越中国人家臣。 |
| `trp_knight_2_7` | 杉原盛重 (Sugihara Morishige) | 放生津奉行 | 【虚构/借名】 | 代用国人将领。 |

### 势力 3：河内纪伊畠山氏 (`fac_kingdom_3`, 驻地高屋城)
| 槽位 ID | 角色姓名 (显示名) | 称号/官位 | 史实考据标注 | 考据说明与历史定位 |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_3_lord` | 畠山尚顺 (Hatakeyama Hisanobu) | 尾州家当主·大名 | 【史实可靠】 | 政长切腹后逃往纪伊，立誓复仇，统领尾州家。 |
| `trp_knight_3_1` | 游佐长直 (Yusa Naganao) | 尾州家守护代 | 【史实可靠】 | 尚顺首席重臣兼统帅，多次攻入河内对细川反扑。 |
| `trp_knight_3_2` | 汤川直春 (Yukawa Naoharu) | 纪伊国人领袖 | 【史实可靠】 | 纪南地方有力豪族，誓死追随尚顺。 |
| `trp_knight_3_3` | 野边庆光 (Nobe Yoshimitsu) | 纪伊武士 | 【待核对】 | 纪伊国人家臣。 |
| `trp_knight_3_4` | 根来寺玄意 (Negoroji Gen'i) | 根来寺僧兵总督 | 【待核对】 | 纪伊新义真言宗僧兵领袖。 |
| `trp_knight_3_5` | 铃木重胜 (Suzuki Shigekatsu) | 杂贺庄头领 | 【待核对】 | 杂贺众早期首领，善铁炮与伏击。 |
| `trp_knight_3_6` | 冈崎政重 (Okazaki Masashige) | 纪伊地侍 | 【虚构】 | 纪州地方武士代表。 |
| `trp_knight_3_7` | 芝山秀义 (Shibayama Hideyoshi) | 河内牢人众 | 【虚构】 | 追随尚顺的河内浪人领袖。 |
> **严正注记**：畠山政长已于 1493 年 4 月 25 日在河内正觉寺城切腹，**绝不出现在活领主名册中**！

### 势力 4：越前朝仓氏 (`fac_kingdom_4`, 驻地一乘谷城)
| 槽位 ID | 角色姓名 (显示名) | 称号/官位 | 史实考据标注 | 考据说明与历史定位 |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_4_lord` | 朝仓贞景 (Asakura Sadakage) | 越前守护代·大名 | 【史实可靠】 | 朝仓第9代当主，1493年巩固越前一乘谷霸权。 |
| `trp_knight_4_1` | 朝仓教景 (Asakura Norikage / 宗滴) | 名将·宗滴 | 【史实可靠】 | 战国一代名将朝仓宗滴（时年17岁初阵前后）。 |
| `trp_knight_4_2` | 朝仓景丰 (Asakura Kagetoyo) | 敦贺郡司 | 【史实可靠】 | 敦贺港守备，朝仓有力宗族。 |
| `trp_knight_4_3` | 前波景定 (Maeba Kagesada) | 宿老奉行 | 【史实可靠】 | 朝仓家首席奉行众。 |
| `trp_knight_4_4` | 鱼住景冬 (Uozumi Kagefuyu) | 府中城代 | 【史实可靠】 | 守护越前府中枢纽。 |
| `trp_knight_4_5` | 青木景康 (Aoki Kageyasu) | 谱代家臣 | 【待核对】 | 越前朝仓谱代武士。 |
| `trp_knight_4_6` | 山崎吉延 (Yamazaki Yoshinobu) | 山崎城主 | 【待核对】 | 越前山崎地方国人。 |
| `trp_knight_4_7` | 栂野景政 (Togano Kagemasa) | 越前武士 | 【虚构】 | 朝仓家臣代表。 |
> **史实考据标注**：朝仓氏正式接纳足利义材发生于明应八年（1499年），1493 年主要保持独立防御，此处设为北陆盟友属于【待核对 / 游戏性合理提早】。

### 势力 5：周防大内氏 (`fac_kingdom_5`, 驻地山口馆)
| 槽位 ID | 角色姓名 (显示名) | 称号/官位 | 史实考据标注 | 考据说明与历史定位 |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_5_lord` | 大内政弘 (Ouchi Masahiro) | 周防大内当主 | 【史实可靠】 | 1493年罹患中风退居幕后，西国老当主，1495年病逝。 |
| `trp_knight_5_1` | 大内义兴 (Ouchi Yoshioki) | 周防介·掌权大名 | 【史实可靠】 | 1493年实际总揽大内军政大权，战国早期西国霸主。 |
| `trp_knight_5_2` | 陶武护 (Sue Takehiro) | 周防宿老 | 【史实可靠】 | 陶晴贤祖辈，大内军团先锋大将。 |
| `trp_knight_5_3` | 内藤弘矩 (Naito Hironori) | 长门守护代 | 【史实可靠】 | 主持勘合贸易与长门政务的重臣。 |
| `trp_knight_5_4` | 杉重政 (Sugi Shigemasa) | 丰前代官 | 【史实可靠】 | 大内家四分众之一。 |
| `trp_knight_5_5` | 问田弘胤 (Toida Hirotane) | 石见守护代 | 【史实可靠】 | 大内一族重臣。 |
| `trp_knight_5_6` | 白井房胤 (Shirai Fusatane) | 警固众头领 | 【史实可靠】 | 大内水军主力将领。 |
| `trp_knight_5_7` | 弘中武良 (Hironaka Takeyoshi) | 安艺代官 | 【待核对】 | 弘中一族地方官。 |

### 势力 6：但马山名氏 (`fac_kingdom_6`, 驻地此隅山城)
| 槽位 ID | 角色姓名 (显示名) | 称号/官位 | 史实考据标注 | 考据说明与历史定位 |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_6_lord` | 山名政丰 (Yamana Masatoyo) | 但马守护·大名 | 【史实可靠】 | 应仁之乱西军总帅山名持丰（宗全）之子，山名当主。 |
| `trp_knight_6_1` | 山名致丰 (Yamana Munetoyo) | 嗣子·大名 | 【史实可靠】 | 政丰长子，后继当主。 |
| `trp_knight_6_2` | 垣屋续成 (Kakiya Tsugunari) | 但马守护代 | 【史实可靠】 | 垣屋四天王家，但马实权豪族。 |
| `trp_knight_6_3` | 太田垣光景 (Otagaki Mitsukage) | 竹田城主 | 【史实可靠】 | 天空之城竹田城守备，山名宿老。 |
| `trp_knight_6_4` | 八木丰信 (Yagi Toyonobu) | 八木城主 | 【待核对】 | 但马八木地方豪族。 |
| `trp_knight_6_5` | 庄原弘矩 (Shohara Hironori) | 因幡代官 | 【待核对】 | 因幡山名家臣。 |
| `trp_knight_6_6` | 矶部重清 (Isobe Shigekiyo) | 山阴武士 | 【虚构】 | 但马国人家臣。 |
| `trp_knight_6_7` | 奈佐日本助 (Nasa Nihonosuke) | 海贼众领袖 | 【虚构/借名】 | 但马沿海海贼众国人。 |

### 势力 7：京都细川京兆家政权 (`fac_kingdom_7`, 驻地室町第/胜龙寺城)
| 槽位 ID | 角色姓名 (显示名) | 称号/官位 | 史实考据标注 | 考据说明与历史定位 |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_7_lord` | 细川政元 (Hosokawa Masamoto) | 管领·“半将军” | 【史实可靠】 | 1493年明应政变主导者，时年28岁，独揽幕政。 |
| `trp_knight_1_8` | 香西元长 (Kozai Motonaga) | 山城守护代 | 【史实可靠】 | 细川四天王之一，政变实际执行统帅。 |
| `trp_knight_1_9` | 药师寺元一 (Yakushiji Motoichi) | 摄津守护代 | 【史实可靠】 | 细川四天王之一，摄津军团大将。 |
| `trp_knight_1_10` | 三好之长 (Miyoshi Yukinaga) | 阿波三好当主 | 【史实可靠】 | 阿波先锋勇将，细川政元最得力武力支柱。 |
| `trp_knight_1_11` | 安富元家 (Yasutomi Motoie) | 赞岐守护代 | 【史实可靠】 | 细川四天王之一，四国赞岐大将。 |
| `trp_knight_1_12` | 细川政贤 (Hosokawa Masakata) | 典厩家当主 | 【史实可靠】 | 细川分家典厩家，畿内亲卫军。 |
| `trp_knight_1_13` | 足利义澄 (Ashikaga Yoshizumi) | 征夷大将军 (傀儡) | 【史实可靠】 | 政变时名“足利义遐”，被政元拥立为第11代将军。 |
| `trp_knight_1_14` | 上野尚长 (Ueno Naonaga) | 奉公众头领 | 【史实可靠】 | 细川派幕臣，掌管室町第防务。 |

---

## 4. 各势力身份结构、特色兵种与差异化数据设计

| 势力 | 特色身份结构 | 专属特色兵种 (3~4个) | 专属非刀枪兵种 | 战马分配 | 领主部队偏向 | 初始据点与守军倾向 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **细川京兆家** (`kingdom_7`) | 幕府奉公众、京兆武士、摄津枪阵 | 细川奉公众、细川太刀侍从、摄津枪足轻方阵 | 细川大弓精锐 (Yumi) | `dragon_horse` (旗本少量) | 步兵 50%, 弓兵 35%, 骑兵 15% | 极富 (京都/摄津), 守军 300+, 装备精良 |
| **越中公方** (`kingdom_2`) | 放生津幕府御供众、神保国人众、北陆僧兵 | 放生津御供众、神保国人武士、越中薙刀僧兵 | 越中大薙刀僧兵 (Naginata) | `samurai_horse` (极少) | 步兵 60%, 弓兵 30%, 骑兵 10% | 中等, 守军 220, 寒地重甲 |
| **朝仓氏** (`kingdom_4`) | 越前一乘谷武士、朝仓太刀组、越前地侍 | 朝仓太刀组、一乘谷大弓士、越前地侍突击队 | 一乘谷大弓士 (长弓破甲) | `samurai_horse` (少量) | 步兵 45%, 弓兵 40%, 骑兵 15% | 富庶 (敦贺商业), 守军 260, 弓弩强大 |
| **周防大内氏** (`kingdom_5`) | 西国霸主水军众、警固众海贼、勘合旗本 | 大内警固水军众、大内勘合精锐武士、陶氏先锋骑兵 | 大内海贼水军 (斧+投枪) | `deer_horse` (大将/骑兵较多) | 步兵 40%, 弓兵 35%, 骑兵 25% | 巨富 (勘合贸易), 守军 280, 骑兵战马精良 |
| **但马山名氏** (`kingdom_6`) | 山阴坚盾众、因伯猎师、竹田山岳兵 | 但马铁壁坚盾众、因伯弓猎师、竹田山岳武士 | 但马铁壁坚盾众 (大盾+战锤) | `samurai_horse` (极少) | 步兵 65%, 弓兵 25%, 骑兵 10% | 较贫, 守军 200, 防御坚韧血厚 |
| **南近江六角氏** (`kingdom_1`) | 甲贺忍者、近江游击武士、观音寺长枪众 | 甲贺众 (暗杀/投掷)、观音寺长枪阵、近江野伏地侍 | 甲贺众 (手里剑/投掷+短刀) | `samurai_horse` (中等) | 步兵 55%, 弓兵 25%, 忍者/骑兵 20% | 稳健, 守军 240, 伏击机动力高 |
| **河内畠山氏** (`kingdom_3`) | 纪州根来僧兵、游佐先锋武士、杂贺猎师 | 根来寺僧兵、游佐突击武士、杂贺弓猎师 | 根来僧兵铁棒众 (金刚棒/钝器) | `dragon_horse` (少量) | 步兵 50%, 弓兵 35%, 僧兵 15% | 顽强, 守军 230, 士气高昂决死 |

---

## 5. 据点地名日本化对照表 (22 城镇、主要城堡)

| 原据点 ID | 原城镇名 | 新日本城镇名 | 对应所属势力 (1493) | 历史地理对应 |
| :--- | :--- | :--- | :--- | :--- |
| `p_town_1` | Sargoth | **一乘谷城 (Ichijodani)** | 朝仓氏 (`kingdom_4`) | 越前一乘谷 |
| `p_town_2` | Tihr | **敦贺港 (Tsuruga)** | 朝仓氏 (`kingdom_4`) | 越前敦贺若狭湾港口 |
| `p_town_3` | Veluca | **门司城 (Moji)** | 大内氏 (`kingdom_5`) | 丰前门司关门海峡 |
| `p_town_4` | Suno | **芥川山城 (Akutagawayama)** | 细川氏 (`kingdom_7`) | 摄津国枢纽 |
| `p_town_5` | Jelkala | **周防山口馆 (Yamaguchi)** | 大内氏 (`kingdom_5`) | 大内氏西京本据 |
| `p_town_6` | Praven | **京都·室町第 (Kyoto Muromachi)** | 细川氏 (`kingdom_7`) | 足利幕府与管领所在 |
| `p_town_7` | Uxkhal | **观音寺城 (Kannonji)** | 六角氏 (`kingdom_1`) | 南近江六角本城 |
| `p_town_8` | Reyvadin | **越中放生津城 (Hojozu)** | 越中公方 (`kingdom_2`) | 放生津幕府行所 |
| `p_town_9` | Khudan | **富山城 (Toyama)** | 越中公方 (`kingdom_2`) | 越中神通川重镇 |
| `p_town_10` | Tulga | **和歌山城 (Wakayama)** | 畠山尚顺 (`kingdom_3`) | 纪伊国秋月/和歌浦 |
| `p_town_11` | Curaw | **增山城 (Masuyama)** | 越中公方 (`kingdom_2`) | 越中砺波要塞 |
| `p_town_12` | Wercheg | **金崎城 (Kanegasaki)** | 朝仓氏 (`kingdom_4`) | 越前敦贺要害 |
| `p_town_13` | Rivacheg | **松仓城 (Matsukura)** | 越中公方 (`kingdom_2`) | 越中新川要塞 |
| `p_town_14` | Halmar | **高屋城 (Takaya)** | 畠山尚顺 (`kingdom_3`) | 河内守护所本据 |
| `p_town_15` | Yalen | **下关港 (Shimonoseki)** | 大内氏 (`kingdom_5`) | 长门赤间关交通要冲 |
| `p_town_16` | Dhirim | **甲贺水口城 (Minakuchi)** | 六角氏 (`kingdom_1`) | 东海道近江甲贺要冲 |
| `p_town_17` | Ichamur | **饭盛山城 (Iimoriyama)** | 畠山尚顺 (`kingdom_3`) | 河内生驹山脉要塞 |
| `p_town_18` | Narra | **根来寺 (Negoroji)** | 畠山尚顺 (`kingdom_3`) | 纪伊新义真言宗总本山 |
| `p_town_19` | Shariz | **此隅山城 (Konosumiyama)** | 山名氏 (`kingdom_6`) | 但马守护所山名本城 |
| `p_town_20` | Durquba | **出石城 (Izushi)** | 山名氏 (`kingdom_6`) | 但马重镇 |
| `p_town_21` | Ahmerrad | **鸟取城 (Tottori)** | 山名氏 (`kingdom_6`) | 因幡守护所重镇 |
| `p_town_22` | Bariyye | **米子城 (Yonago)** | 山名氏 (`kingdom_6`) | 伯耆重镇港口 |
