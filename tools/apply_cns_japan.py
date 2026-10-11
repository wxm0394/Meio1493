#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/apply_cns_japan.py
将 languages/cns/*.csv 中的势力、兵种、领主、贵妇、据点全面替换为日本化中文名，
并同步更新到 ../languages/cns/。
"""

import os
import re
import shutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CNS_DIR = os.path.join(BASE_DIR, "languages", "cns")
PARENT_CNS_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "languages", "cns"))

# 1. 势力映射
from gen_cns_names import spaced

FACTION_MAP = {
    "fac_kingdom_1": "六角家",
    "fac_kingdom_2": "越中公方",
    "fac_kingdom_3": "畠山家",
    "fac_kingdom_4": "朝仓家",
    "fac_kingdom_5": "大内家",
    "fac_kingdom_6": "山名家",
    "fac_kingdom_7": "细川京兆家",
    "fac_culture_1": "六角文化",
    "fac_culture_2": "越中文化",
    "fac_culture_3": "畠山文化",
    "fac_culture_4": "朝仓文化",
    "fac_culture_5": "大内文化",
    "fac_culture_6": "山名文化",
    "fac_culture_7": "细川文化",
}

# 2. 据点映射 (城镇 22, 城堡 48, 村庄 110)
TOWN_MAP = {
    "p_town_1": "一乘谷城",
    "p_town_2": "敦贺港",
    "p_town_3": "门司城",
    "p_town_4": "芥川山城",
    "p_town_5": "山口城",
    "p_town_6": "京都·室町第",
    "p_town_7": "观音寺城",
    "p_town_8": "放生津城",
    "p_town_9": "富山城",
    "p_town_10": "和歌山城",
    "p_town_11": "增山城",
    "p_town_12": "金崎城",
    "p_town_13": "松仓城",
    "p_town_14": "高屋城",
    "p_town_15": "下关港",
    "p_town_16": "水口城",
    "p_town_17": "饭盛山城",
    "p_town_18": "根来寺",
    "p_town_19": "此隅山城",
    "p_town_20": "出石城",
    "p_town_21": "鸟取城",
    "p_town_22": "米子城",
}

CASTLE_MAP = {
    "p_castle_1": "车折城",
    "p_castle_2": "根来山砦",
    "p_castle_3": "鱼津城",
    "p_castle_4": "宫崎城",
    "p_castle_5": "敦贺砦",
    "p_castle_6": "永原城",
    "p_castle_7": "岸和田城",
    "p_castle_8": "砺波城",
    "p_castle_9": "大分砦",
    "p_castle_10": "三隈野城",
    "p_castle_11": "越前府中城",
    "p_castle_12": "杣山城",
    "p_castle_13": "浅井城",
    "p_castle_14": "指月城",
    "p_castle_15": "小仓城",
    "p_castle_16": "益田城",
    "p_castle_17": "杂贺砦",
    "p_castle_18": "黑部砦",
    "p_castle_19": "亲不知关",
    "p_castle_20": "淀城",
    "p_castle_21": "萩城",
    "p_castle_22": "汤川城",
    "p_castle_23": "濑田城",
    "p_castle_24": "八幡山城",
    "p_castle_25": "佐佐木城",
    "p_castle_26": "越水城",
    "p_castle_27": "茨木城",
    "p_castle_28": "赤间关砦",
    "p_castle_29": "犬山城",
    "p_castle_30": "田边城",
    "p_castle_31": "守山城",
    "p_castle_32": "国吉城",
    "p_castle_33": "川棚砦",
    "p_castle_34": "熊川城",
    "p_castle_35": "伊丹城",
    "p_castle_36": "犬山砦",
    "p_castle_37": "森山砦",
    "p_castle_38": "新宫城",
    "p_castle_39": "冰见砦",
    "p_castle_40": "熊野砦",
    "p_castle_41": "竹田城",
    "p_castle_42": "八木城",
    "p_castle_43": "岩井城",
    "p_castle_44": "鹿野城",
    "p_castle_45": "若樱城",
    "p_castle_46": "养父砦",
    "p_castle_47": "香住砦",
    "p_castle_48": "大山砦",
}

VILLAGE_NAMES_CN = [
    "嵯峨庄", "宇治庄", "伏见庄", "淀村", "西冈庄", "尼崎庄", "堺港庄", "胜龙寺庄",
    "茨木庄", "伊丹庄", "坂本庄", "大津庄", "草津庄", "坚田庄", "守山庄", "八幡庄",
    "日野庄", "甲贺庄", "信乐庄", "膳所庄", "三国港庄", "芦原庄", "金津庄", "丸冈庄",
    "府中庄", "武生庄", "今立庄", "池田庄", "大野庄", "胜山庄", "敦贺村", "美滨庄",
    "若狭庄", "小浜庄", "高滨庄", "大饭庄", "放生津村", "小杉庄", "大门庄", "新凑庄",
    "高冈庄", "伏木庄", "冰见村", "砺波村", "福光庄", "城端庄", "井波庄", "小矢部庄",
    "富山村", "水桥庄", "滑川庄", "鱼津村", "黑部村", "入善庄", "朝日庄", "立山庄",
    "和歌浦庄", "杂贺庄", "纪三井寺庄", "海南庄", "下津庄", "有田庄", "汤浅庄", "广川庄",
    "由良庄", "日高庄", "御坊庄", "印南庄", "南部庄", "田边村", "白滨庄", "上富田庄",
    "周参见庄", "串本庄", "古座庄", "太地庄", "那智胜浦庄", "新宫村", "古座川庄", "龙神庄",
    "山口村", "汤田庄", "小郡庄", "阿知须庄", "防府庄", "三田尻庄", "德地庄", "秋穗庄",
    "下关村", "长府庄", "小月庄", "丰浦庄", "川棚庄", "长门庄", "仙崎庄", "萩村",
    "门司村", "小仓村", "户畑庄", "八幡村", "若松庄", "折尾庄", "苅田庄", "行桥庄",
    "此隅村", "丰冈庄", "城崎庄", "香住村", "滨坂庄", "新温泉庄", "出石村", "养父村",
    "朝来庄", "和田山庄", "山东庄", "生野庄", "鸟取村", "岩美庄", "智头庄", "若樱村"
]
VILLAGE_MAP = {f"p_village_{i+1}": VILLAGE_NAMES_CN[i] for i in range(min(110, len(VILLAGE_NAMES_CN)))}

# 3. 兵种映射 (7 大势力)
TROOP_MAP = {
    # 细川家 (fac_kingdom_7)
    "trp_hosokawa_ashigaru_recruit": "细川足轻新兵",
    "trp_hosokawa_ashigaru": "细川足轻",
    "trp_hosokawa_yari_ashigaru": "细川枪足轻",
    "trp_hosokawa_yumi_ashigaru": "细川弓足轻",
    "trp_hosokawa_samurai_retainer": "细川武士侍从",
    "trp_hosokawa_yumi_samurai": "细川弓武士",
    "trp_hosokawa_samurai": "细川武士",
    "trp_hosokawa_master_bowman": "细川宿老精弓手",
    "trp_hosokawa_hatamoto_cavalry": "细川旗本骑马武士",

    # 六角家 (fac_kingdom_1, swadian)
    "trp_swadian_recruit": "六角足轻新兵",
    "trp_swadian_militia": "六角长柄足轻",
    "trp_swadian_footman": "六角备前枪队",
    "trp_swadian_infantry": "六角重装枪武士",
    "trp_swadian_sergeant": "六角近江精锐武士",
    "trp_swadian_skirmisher": "六角投石野伏",
    "trp_swadian_crossbowman": "六角短弓足轻",
    "trp_swadian_sharpshooter": "六角近江强弓众",
    "trp_swadian_man_at_arms": "六角骑马武士",
    "trp_swadian_knight": "六角旗本骑兵",

    # 越中公方 (fac_kingdom_2, vaegir)
    "trp_vaegir_recruit": "越中足轻新兵",
    "trp_vaegir_footman": "越中荒武者",
    "trp_vaegir_skirmisher": "越中野伏弓手",
    "trp_vaegir_archer": "越中雪原弓武士",
    "trp_vaegir_marksman": "越中精锐弓奉行",
    "trp_vaegir_veteran": "越中长卷武士",
    "trp_vaegir_infantry": "越中野太刀重足轻",
    "trp_vaegir_guard": "越中正统幕府精锐",
    "trp_vaegir_horseman": "越中骑马武士",
    "trp_vaegir_knight": "越中御马回众",

    # 畠山家 (fac_kingdom_3, khergit)
    "trp_khergit_tribesman": "畠山足轻新兵",
    "trp_khergit_skirmisher": "畠山短枪足轻",
    "trp_khergit_horseman": "畠山纪伊骑兵",
    "trp_khergit_horse_archer": "畠山骑射武士",
    "trp_khergit_lancer": "畠山突击骑武士",
    "trp_khergit_veteran_horse_archer": "畠山精锐骑射众",

    # 朝仓家 (fac_kingdom_4, nord)
    "trp_nord_recruit": "朝仓足轻新兵",
    "trp_nord_footman": "朝仓越前众",
    "trp_nord_trained_footman": "朝仓手斧足轻",
    "trp_nord_warrior": "朝仓大刀武士",
    "trp_nord_veteran": "朝仓甲胄武士",
    "trp_nord_champion": "朝仓一乘谷精锐",
    "trp_nord_huntsman": "朝仓野山猎手",
    "trp_nord_archer": "朝仓弓足轻",
    "trp_nord_veteran_archer": "朝仓越前强弓手",

    # 大内家 (fac_kingdom_5, rhodok)
    "trp_rhodok_tribesman": "大内足轻新兵",
    "trp_rhodok_spearman": "大内枪足轻",
    "trp_rhodok_trained_spearman": "大内长枪侍从",
    "trp_rhodok_veteran_spearman": "大内重装枪武士",
    "trp_rhodok_sergeant": "大内西国方阵武士",
    "trp_rhodok_crossbowman": "大内勘合弓足轻",
    "trp_rhodok_trained_crossbowman": "大内水军熟练弓手",
    "trp_rhodok_veteran_crossbowman": "大内西国强弓众",
    "trp_rhodok_sharpshooter": "大内大弓名人",

    # 山名家 (fac_kingdom_6, sarranid)
    "trp_sarranid_recruit": "山名足轻新兵",
    "trp_sarranid_footman": "山名山地足轻",
    "trp_sarranid_skirmisher": "山名但马樵夫",
    "trp_sarranid_archer": "山名竹弓手",
    "trp_sarranid_master_archer": "山名山阴猎弓众",
    "trp_sarranid_veteran_footman": "山名甲胄枪武士",
    "trp_sarranid_infantry": "山名重装长卷武士",
    "trp_sarranid_guard": "山名山阴重臣卫队",
    "trp_sarranid_horseman": "山名骑马武士",
    "trp_sarranid_mamluke": "山名但马精锐骑兵",

    # 杂项守卫、商人、逃兵、联机AI
    "trp_swadian_messenger": "六角家传令兵",
    "trp_vaegir_messenger": "越中公方传令兵",
    "trp_khergit_messenger": "畠山家传令兵",
    "trp_nord_messenger": "朝仓家传令兵",
    "trp_rhodok_messenger": "大内家传令兵",
    "trp_sarranid_messenger": "山名家传令兵",
    "trp_swadian_deserter": "六角家溃卒",
    "trp_vaegir_deserter": "越中溃卒",
    "trp_khergit_deserter": "畠山家溃卒",
    "trp_nord_deserter": "朝仓家溃卒",
    "trp_rhodok_deserter": "大内家溃卒",
    "trp_sarranid_deserter": "山名家溃卒",
    "trp_swadian_prison_guard": "六角家牢房守卫",
    "trp_vaegir_prison_guard": "越中牢房守卫",
    "trp_khergit_prison_guard": "畠山家牢房守卫",
    "trp_nord_prison_guard": "朝仓家牢房守卫",
    "trp_rhodok_prison_guard": "大内家牢房守卫",
    "trp_sarranid_prison_guard": "山名家牢房守卫",
    "trp_swadian_castle_guard": "六角家城堡守卫",
    "trp_vaegir_castle_guard": "越中城堡守卫",
    "trp_khergit_castle_guard": "畠山家城堡守卫",
    "trp_nord_castle_guard": "朝仓家城堡守卫",
    "trp_rhodok_castle_guard": "大内家城堡守卫",
    "trp_sarranid_castle_guard": "山名家城堡守卫",
    "trp_black_khergit_horseman": "纪伊黑旗骑兵",
    "trp_swadian_crossbowman_multiplayer_ai": "六角短弓手",
    "trp_swadian_infantry_multiplayer_ai": "六角步兵",
    "trp_swadian_sergeant_multiplayer_ai": "六角军士",
    "trp_vaegir_archer_multiplayer_ai": "越中弓兵",
    "trp_vaegir_infantry_multiplayer_ai": "越中步兵",
    "trp_vaegir_guard_multiplayer_ai": "越中精锐",
    "trp_khergit_horse_archer_multiplayer_ai": "畠山骑射手",
    "trp_khergit_lancer_multiplayer_ai": "畠山枪骑兵",
    "trp_nord_archer_multiplayer_ai": "朝仓弓手",
    "trp_nord_footman_multiplayer_ai": "朝仓步兵",
    "trp_nord_veteran_multiplayer_ai": "朝仓武士",
    "trp_nord_champion_multiplayer_ai": "朝仓精锐",
    "trp_rhodok_crossbowman_multiplayer_ai": "大内弓手",
    "trp_rhodok_spearman_multiplayer_ai": "大内长枪手",
    "trp_rhodok_sergeant_multiplayer_ai": "大内军士",
    "trp_sarranid_archer_multiplayer_ai": "山名弓手",
    "trp_sarranid_footman_multiplayer_ai": "山名步兵",
    "trp_sarranid_guard_multiplayer_ai": "山名卫队",
    "trp_swadian_merchant": "京都商人",
    "trp_vaegir_merchant": "放生津商人",
    "trp_khergit_merchant": "和歌山商人",
    "trp_nord_merchant": "一乘谷商人",
    "trp_rhodok_merchant": "山口商人",
    "trp_sarranid_merchant": "此隅商人",
}

# 4. 君主与觊觎者映射
RULER_MAP = {
    "trp_kingdom_1_lord": "六角高赖",
    "trp_kingdom_2_lord": "足利义材",
    "trp_kingdom_3_lord": "畠山尚顺",
    "trp_kingdom_4_lord": "朝仓贞景",
    "trp_kingdom_5_lord": "大内政弘",
    "trp_kingdom_6_lord": "山名政丰",
    "trp_kingdom_7_lord": "细川政元",

    "trp_kingdom_1_pretender": "六角政尧",
    "trp_kingdom_2_pretender": "足利义澄",
    "trp_kingdom_3_pretender": "畠山义丰",
    "trp_kingdom_4_pretender": "朝仓景丰",
    "trp_kingdom_5_pretender": "大内义尊",
    "trp_kingdom_6_pretender": "山名致丰",
}

# 5. 120 位领主汉字名
LORD_MAP = {
    # 势力1 & 细川 (1..7 Rokkaku, 8..14 Hosokawa, 15..20 Rokkaku)
    "trp_knight_1_1": "山内就纲", "trp_knight_1_2": "蒲生贞秀", "trp_knight_1_3": "后藤高治",
    "trp_knight_1_4": "进藤贞治", "trp_knight_1_5": "伴长信", "trp_knight_1_6": "望月吉栋",
    "trp_knight_1_7": "三云定持", "trp_knight_1_8": "香西元长", "trp_knight_1_9": "药师寺元一",
    "trp_knight_1_10": "三好之长", "trp_knight_1_11": "安富元家", "trp_knight_1_12": "细川政贤",
    "trp_knight_1_13": "足利义澄", "trp_knight_1_14": "上野尚长", "trp_knight_1_15": "青地茂纲",
    "trp_knight_1_16": "永原重高", "trp_knight_1_17": "进藤贤盛", "trp_knight_1_18": "后藤贤丰",
    "trp_knight_1_19": "朽木元纲", "trp_knight_1_20": "驹井秀胜",

    # 势力2 (越中公方)
    "trp_knight_2_1": "神保长诚", "trp_knight_2_2": "椎名庆胤", "trp_knight_2_3": "石黑光义",
    "trp_knight_2_4": "细川政春", "trp_knight_2_5": "粟屋元贞", "trp_knight_2_6": "鞍川清房",
    "trp_knight_2_7": "杉原盛重", "trp_knight_2_8": "寺岛武盛", "trp_knight_2_9": "土肥政繁",
    "trp_knight_2_10": "井上恒秀", "trp_knight_2_11": "斋藤信利", "trp_knight_2_12": "小岛职镇",
    "trp_knight_2_13": "轡田肥前", "trp_knight_2_14": "饭田义久", "trp_knight_2_15": "唐人式部",
    "trp_knight_2_16": "光胜寺莲悟", "trp_knight_2_17": "瑞泉寺莲乘", "trp_knight_2_18": "本乡酒长",
    "trp_knight_2_19": "堀江景忠", "trp_knight_2_20": "鱼津长种",

    # 势力3 (畠山尚顺)
    "trp_knight_3_1": "游佐长直", "trp_knight_3_2": "汤川直春", "trp_knight_3_3": "野边庆光",
    "trp_knight_3_4": "根来寺玄意", "trp_knight_3_5": "铃木重胜", "trp_knight_3_6": "冈崎政重",
    "trp_knight_3_7": "芝山秀义", "trp_knight_3_8": "神保庆宗", "trp_knight_3_9": "杉坊明算",
    "trp_knight_3_10": "的场源四郎", "trp_knight_3_11": "津田算长", "trp_knight_3_12": "坂井直政",
    "trp_knight_3_13": "丹下盛贤", "trp_knight_3_14": "安见宗房", "trp_knight_3_15": "金田正成",
    "trp_knight_3_16": "本田三郎", "trp_knight_3_17": "萱振贤继", "trp_knight_3_18": "茨木长隆",
    "trp_knight_3_19": "走井盛秀", "trp_knight_3_20": "高屋重种",

    # 势力4 (朝仓贞景)
    "trp_knight_4_1": "朝仓宗滴", "trp_knight_4_2": "朝仓景丰", "trp_knight_4_3": "前波景定",
    "trp_knight_4_4": "鱼住景冬", "trp_knight_4_5": "青木景康", "trp_knight_4_6": "山崎吉延",
    "trp_knight_4_7": "栂野景政", "trp_knight_4_8": "朝仓景知", "trp_knight_4_9": "朝仓景宗",
    "trp_knight_4_10": "前波景纯", "trp_knight_4_11": "鱼住景贞", "trp_knight_4_12": "犬甘景时",
    "trp_knight_4_13": "久保田景政", "trp_knight_4_14": "堀江景胜", "trp_knight_4_15": "细吕木景信",
    "trp_knight_4_16": "福地长吉", "trp_knight_4_17": "织田常松", "trp_knight_4_18": "三木兼次",
    "trp_knight_4_19": "胜山宗春", "trp_knight_4_20": "敦贺三郎",

    # 势力5 (大内政弘 / 大内义兴)
    "trp_knight_5_1": "大内义兴", "trp_knight_5_2": "陶武护", "trp_knight_5_3": "内藤弘矩",
    "trp_knight_5_4": "杉重政", "trp_knight_5_5": "问田弘胤", "trp_knight_5_6": "白井房胤",
    "trp_knight_5_7": "弘中武良", "trp_knight_5_8": "陶兴房", "trp_knight_5_9": "内藤兴盛",
    "trp_knight_5_10": "杉兴运", "trp_knight_5_11": "弘中隆兼", "trp_knight_5_12": "问田隆盛",
    "trp_knight_5_13": "右田隆量", "trp_knight_5_14": "黑川昭久", "trp_knight_5_15": "饭田义武",
    "trp_knight_5_16": "江良房秀", "trp_knight_5_17": "桑原房直", "trp_knight_5_18": "忽那通显",
    "trp_knight_5_19": "仁保隆在", "trp_knight_5_20": "冷泉隆丰",

    # 势力6 (山名政丰)
    "trp_knight_6_1": "山名致丰", "trp_knight_6_2": "垣屋续成", "trp_knight_6_3": "太田垣光景",
    "trp_knight_6_4": "八木丰信", "trp_knight_6_5": "庄原弘矩", "trp_knight_6_6": "矶部重清",
    "trp_knight_6_7": "奈佐日本助", "trp_knight_6_8": "山名诚丰", "trp_knight_6_9": "垣屋丰信",
    "trp_knight_6_10": "太田垣宗富", "trp_knight_6_11": "八木宗赖", "trp_knight_6_12": "田公纲信",
    "trp_knight_6_13": "中村春续", "trp_knight_6_14": "森下道誉", "trp_knight_6_15": "草刈兼次",
    "trp_knight_6_16": "福岛正成", "trp_knight_6_17": "龟井秀种", "trp_knight_6_18": "山名熙之",
    "trp_knight_6_19": "武田高信", "trp_knight_6_20": "鹿野长吉",
}

# 贵妇名字池
LADY_NAMES_CN = [
    "阿绫夫人", "千代夫人", "千姬夫人", "淀姬夫人", "市姬夫人", "松夫人", "宁宁夫人", "驹姬夫人",
    "江姬夫人", "初姬夫人", "橘夫人", "德姬夫人", "朝日姬", "妙林尼", "甲斐姬", "訚千代夫人",
    "雪姬夫人", "恒夫人", "凛夫人", "桐夫人", "龟姬夫人", "冬姬夫人", "鹤姬夫人", "濑名夫人",
    "稻姬夫人", "茶茶夫人", "小江夫人", "志乃夫人", "妙夫人", "八重夫人", "铃夫人", "梅夫人",
    "菊夫人", "桃夫人", "藤夫人", "华夫人", "咲夫人", "琴夫人", "佳代夫人", "光夫人",
    "清夫人", "富夫人", "久夫人", "千世夫人", "定夫人", "贵夫人", "安夫人", "波夫人",
    "繁夫人", "政夫人"
]

def update_cns_csv():
    # 1. factions.csv
    factions_p = os.path.join(CNS_DIR, "factions.csv")
    with open(factions_p, "r", encoding="utf-8-sig") as f:
        f_lines = [l.rstrip("\r\n") for l in f]

    f_dict = {}
    for l in f_lines:
        if "|" in l:
            k, v = l.split("|", 1)
            f_dict[k] = v

    for k, v in FACTION_MAP.items():
        f_dict[k] = spaced(v)

    out_f = ["\ufeff"]
    for k, v in f_dict.items():
        out_f.append(f"{k}|{v}")
    with open(factions_p, "w", encoding="utf-8") as f:
        f.write("\n".join(out_f) + "\n")
    print(f"[PASS] {factions_p} updated ({len(f_dict)} entries).")

    # 2. parties.csv
    parties_p = os.path.join(CNS_DIR, "parties.csv")
    with open(parties_p, "r", encoding="utf-8-sig") as f:
        p_lines = [l.rstrip("\r\n") for l in f]

    p_dict = {}
    for l in p_lines:
        if "|" in l:
            k, v = l.split("|", 1)
            p_dict[k] = v

    for k, v in TOWN_MAP.items():
        p_dict[k] = spaced(v)
    for k, v in CASTLE_MAP.items():
        p_dict[k] = spaced(v)
    for k, v in VILLAGE_MAP.items():
        p_dict[k] = spaced(v)

    out_p = ["\ufeff"]
    for k, v in p_dict.items():
        out_p.append(f"{k}|{v}")
    with open(parties_p, "w", encoding="utf-8") as f:
        f.write("\n".join(out_p) + "\n")
    print(f"[PASS] {parties_p} updated ({len(p_dict)} entries).")

    # 3. troops.csv
    troops_p = os.path.join(CNS_DIR, "troops.csv")
    with open(troops_p, "r", encoding="utf-8-sig") as f:
        t_lines = [l.rstrip("\r\n") for l in f]

    t_dict = {}
    for l in t_lines:
        if "|" in l:
            k, v = l.split("|", 1)
            t_dict[k] = spaced(v)

    # 兵种
    for k, v in TROOP_MAP.items():
        t_dict[k] = spaced(v)
        t_dict[k + "_pl"] = spaced(f"{v}们")

    # 君主 & 觊觎者
    for k, v in RULER_MAP.items():
        t_dict[k] = spaced(v)
        t_dict[k + "_pl"] = spaced(v)

    # 领主
    for k, v in LORD_MAP.items():
        t_dict[k] = spaced(v)
        t_dict[k + "_pl"] = spaced(v)

    # 贵妇
    lady_idx = 0
    for k in list(t_dict.keys()):
        if re.match(r'^trp_(knight_\d+_\d+_wife|kingdom_\d+_lady_\d+|knight_\d+_lady_\d+)$', k):
            name = spaced(LADY_NAMES_CN[lady_idx % len(LADY_NAMES_CN)])
            lady_idx += 1
            t_dict[k] = name
            if k + "_pl" in t_dict:
                t_dict[k + "_pl"] = name

    out_t = ["\ufeff"]
    for k, v in t_dict.items():
        out_t.append(f"{k}|{v}")
    with open(troops_p, "w", encoding="utf-8") as f:
        f.write("\n".join(out_t) + "\n")
    print(f"[PASS] {troops_p} updated ({len(t_dict)} entries).")

    # 4. game_strings.csv (称号 & 阵营形容词)
    strings_p = os.path.join(CNS_DIR, "game_strings.csv")
    with open(strings_p, "r", encoding="utf-8-sig") as f:
        s_lines = [l.rstrip("\r\n") for l in f]

    s_dict = {}
    for l in s_lines:
        if "|" in l:
            k, v = l.split("|", 1)
            s_dict[k] = v

    # 称号
    s_dict["str_faction_title_male_player"] = spaced("领主 {s0}")
    s_dict["str_faction_title_female_player"] = spaced("{s0}夫人")
    for i in range(1, 8):
        s_dict[f"str_faction_title_male_{i}"] = spaced("领主 {s0}")
        s_dict[f"str_faction_title_female_{i}"] = spaced("{s0}夫人")

    out_s = ["\ufeff"]
    for k, v in s_dict.items():
        out_s.append(f"{k}|{v}")
    with open(strings_p, "w", encoding="utf-8") as f:
        f.write("\n".join(out_s) + "\n")
    print(f"[PASS] {strings_p} updated ({len(s_dict)} entries).")

    # 5. party_templates.csv (援军与强盗)
    pt_p = os.path.join(CNS_DIR, "party_templates.csv")
    with open(pt_p, "r", encoding="utf-8-sig") as f:
        pt_lines = [l.rstrip("\r\n") for l in f]

    pt_dict = {}
    for l in pt_lines:
        if "|" in l:
            k, v = l.split("|", 1)
            pt_dict[k] = v

    reinforce_names = {
        "pt_kingdom_1_reinforcements_a": "六角家备队 (初级)",
        "pt_kingdom_1_reinforcements_b": "六角家备队 (中级)",
        "pt_kingdom_1_reinforcements_c": "六角家备队 (高级)",
        "pt_kingdom_2_reinforcements_a": "越中公方备队 (初级)",
        "pt_kingdom_2_reinforcements_b": "越中公方备队 (中级)",
        "pt_kingdom_2_reinforcements_c": "越中公方备队 (高级)",
        "pt_kingdom_3_reinforcements_a": "畠山家备队 (初级)",
        "pt_kingdom_3_reinforcements_b": "畠山家备队 (中级)",
        "pt_kingdom_3_reinforcements_c": "畠山家备队 (高级)",
        "pt_kingdom_4_reinforcements_a": "朝仓家备队 (初级)",
        "pt_kingdom_4_reinforcements_b": "朝仓家备队 (中级)",
        "pt_kingdom_4_reinforcements_c": "朝仓家备队 (高级)",
        "pt_kingdom_5_reinforcements_a": "大内家备队 (初级)",
        "pt_kingdom_5_reinforcements_b": "大内家备队 (中级)",
        "pt_kingdom_5_reinforcements_c": "大内家备队 (高级)",
        "pt_kingdom_6_reinforcements_a": "山名家备队 (初级)",
        "pt_kingdom_6_reinforcements_b": "山名家备队 (中级)",
        "pt_kingdom_6_reinforcements_c": "山名家备队 (高级)",
        "pt_kingdom_7_reinforcements_a": "细川家备队 (初级)",
        "pt_kingdom_7_reinforcements_b": "细川家备队 (中级)",
        "pt_kingdom_7_reinforcements_c": "细川家备队 (高级)",
        "pt_deserters": "浪人溃卒",
        "pt_mountain_bandits": "野伏盗贼",
        "pt_forest_bandits": "山林强盗",
    }
    for k, v in reinforce_names.items():
        pt_dict[k] = spaced(v)

    out_pt = ["\ufeff"]
    for k, v in pt_dict.items():
        out_pt.append(f"{k}|{v}")
    with open(pt_p, "w", encoding="utf-8") as f:
        f.write("\n".join(out_pt) + "\n")
    print(f"[PASS] {pt_p} updated ({len(pt_dict)} entries).")

    # 同步复制到 ../languages/cns/
    if os.path.exists(PARENT_CNS_DIR):
        for fname in ["factions.csv", "parties.csv", "troops.csv", "game_strings.csv", "party_templates.csv"]:
            src = os.path.join(CNS_DIR, fname)
            dst = os.path.join(PARENT_CNS_DIR, fname)
            shutil.copy2(src, dst)
        print(f"[PASS] 同步更新到 {PARENT_CNS_DIR} 完成。")

if __name__ == "__main__":
    update_cns_csv()
