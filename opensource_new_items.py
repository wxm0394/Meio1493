# -*- coding: utf-8 -*-
# ==============================================================================
# Meio1493: 开源素材精选补充装备库 (去重后独占新装备，共 52 项)
# 来源：
# 1. 皇帝冕服+日本服 (`17HDmf.brf`): 日本公家和服束带、皇族冕服与平天冠 (10项)
# 2. 修改足轻斗笠 (`zuqingmao.brf`): 织田/家纹/多色足轻阵笠 (10项)
# 3. 农民 (`nongmin.brf`): 日式町人/农夫便服、结发老者与斗笠 (8项)
# 4. 马 (`ma.brf`): 和种名马【松风/黑云/大鹿毛/栗毛】与大名战马 (10项)
# 5. 背旗（17个旗指物） (`beiqi.brf`): 各大大名家纹背旗背盾 (14项)
# ==============================================================================
from header_items import *
from header_common import *

imodbits_none = 0
imodbits_cloth = imodbit_tattered | imodbit_ragged | imodbit_sturdy | imodbit_thick | imodbit_hardened
imodbits_armor = imodbit_rusty | imodbit_battered | imodbit_crude | imodbit_thick | imodbit_reinforced | imodbit_lordly
imodbits_shield = imodbit_cracked | imodbit_battered | imodbit_thick | imodbit_reinforced
imodbits_horse_basic = imodbit_swaybacked | imodbit_lame | imodbit_spirited | imodbit_heavy | imodbit_stubborn

opensource_new_items = [
  # ----------------------------------------------------------------------------
  # 1. 日本公家和服束带、皇族冕服与冠帽 (`17HDmf.brf`)
  # ----------------------------------------------------------------------------
  ["onr_court_robe_dark", "公家束带装束 (黑玄)", [("yf_yrb", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 2400, weight(3.5)|body_armor(28)|leg_armor(12), imodbits_cloth],
  ["onr_court_robe_red",  "公家束带装束 (绯红)", [("yf_yrbb", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 2600, weight(3.5)|body_armor(28)|leg_armor(12), imodbits_cloth],
  ["onr_court_robe_purple", "公家束带装束 (紫宸)", [("yf_yrbc", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 2800, weight(3.5)|body_armor(30)|leg_armor(12), imodbits_cloth],
  ["onr_imperial_robe_1", "皇族玄衣纁裳冕服", [("yf_y", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 4800, weight(5)|body_armor(38)|leg_armor(16), imodbits_cloth],
  ["onr_imperial_robe_2", "皇族衮龙大袍", [("yf_ya", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 5200, weight(5)|body_armor(40)|leg_armor(18), imodbits_cloth],
  ["onr_imperial_robe_3", "公卿礼乐袍服", [("yf_yab", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 3600, weight(4)|body_armor(32)|leg_armor(14), imodbits_cloth],
  ["onr_imperial_robe_4", "公卿便殿常服", [("yf_yabb", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 3200, weight(4)|body_armor(30)|leg_armor(14), imodbits_cloth],
  ["onr_imperial_robe_5", "古风羽衣华服", [("yf_yac", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 3500, weight(4)|body_armor(30)|leg_armor(14), imodbits_cloth],
  ["onr_imperial_robe_6", "汉风锦绣大袍", [("yf_yacc", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 3800, weight(4.5)|body_armor(34)|leg_armor(15), imodbits_cloth],
  ["onr_court_eboshi",    "公家正装立乌帽子", [("tachi_eboshi", 0)], itp_type_head_armor|itp_merchandise, 0, 850, weight(0.5)|head_armor(16), imodbits_none],

  # ----------------------------------------------------------------------------
  # 2. 多彩足轻阵笠 (`zuqingmao.brf`)
  # ----------------------------------------------------------------------------
  ["onr_jingasa_black_plain", "足轻黑漆平阵笠", [("heili", 0)], itp_type_head_armor|itp_merchandise, 0, 110, weight(1.5)|head_armor(24), imodbits_armor],
  ["onr_jingasa_black_oda",   "织田黑漆家纹阵笠", [("heiliw", 0)], itp_type_head_armor|itp_merchandise, 0, 160, weight(1.5)|head_armor(26), imodbits_armor],
  ["onr_jingasa_black_crest", "黑漆三阶菱阵笠", [("heiliw3", 0)], itp_type_head_armor|itp_merchandise, 0, 150, weight(1.5)|head_armor(25), imodbits_armor],
  ["onr_jingasa_lightblue",   "浅蓝漆足轻阵笠", [("blanli", 0)], itp_type_head_armor|itp_merchandise, 0, 120, weight(1.5)|head_armor(24), imodbits_armor],
  ["onr_jingasa_blue_plain",  "靛蓝足轻阵笠", [("lanli", 0)], itp_type_head_armor|itp_merchandise, 0, 120, weight(1.5)|head_armor(24), imodbits_armor],
  ["onr_jingasa_blue_gold",   "蓝漆金纹阵笠", [("lanlig", 0)], itp_type_head_armor|itp_merchandise, 0, 180, weight(1.5)|head_armor(26), imodbits_armor],
  ["onr_jingasa_red_plain",   "朱漆赤备阵笠", [("hongli", 0)], itp_type_head_armor|itp_merchandise, 0, 130, weight(1.5)|head_armor(25), imodbits_armor],
  ["onr_jingasa_red_crest",   "朱漆金印备前阵笠", [("hongliw", 0)], itp_type_head_armor|itp_merchandise, 0, 170, weight(1.5)|head_armor(26), imodbits_armor],
  ["onr_jingasa_green_plain", "常磐绿足轻阵笠", [("lvli", 0)], itp_type_head_armor|itp_merchandise, 0, 120, weight(1.5)|head_armor(24), imodbits_armor],
  ["onr_jingasa_green_crest", "绿漆家纹阵笠", [("lvliw", 0)], itp_type_head_armor|itp_merchandise, 0, 160, weight(1.5)|head_armor(25), imodbits_armor],

  # ----------------------------------------------------------------------------
  # 3. 日式町人/农夫便服 (`nongmin.brf`)
  # ----------------------------------------------------------------------------
  ["onr_peasant_cloth_1", "町民浅褐粗布短衣", [("nongfug1", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 45, weight(2)|body_armor(12)|leg_armor(6), imodbits_cloth],
  ["onr_peasant_cloth_2", "町民青灰染布短衣", [("nongfug2", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 50, weight(2)|body_armor(12)|leg_armor(6), imodbits_cloth],
  ["onr_peasant_cloth_3", "浪人补丁窄袖和服", [("nongfug3", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 60, weight(2.2)|body_armor(14)|leg_armor(8), imodbits_cloth],
  ["onr_peasant_cloth_4", "酒肆跑堂对襟布衣", [("nongfug4", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 55, weight(2)|body_armor(12)|leg_armor(6), imodbits_cloth],
  ["onr_peasant_cloth_5", "商町伙计扎口长衣", [("nongfug5", 0)], itp_type_body_armor|itp_covers_legs|itp_merchandise, 0, 65, weight(2.5)|body_armor(15)|leg_armor(8), imodbits_cloth],
  ["onr_peasant_hat_dayan", "编织大檐草笠", [("dayan", 0)], itp_type_head_armor|itp_merchandise, 0, 25, weight(0.5)|head_armor(8), imodbits_none],
  ["onr_peasant_head_laotou", "町翁束发巾", [("laotou", 0)], itp_type_head_armor|itp_merchandise, 0, 20, weight(0.3)|head_armor(5), imodbits_none],
  ["onr_peasant_shoes_butao", "行脚布套草鞋", [("gekokujo_sandal_1", 0)], itp_type_foot_armor|itp_merchandise|itp_civilian|itp_attach_armature, 0, 15, weight(0.8)|leg_armor(8), imodbits_cloth],

  # ----------------------------------------------------------------------------
  # 4. 和种名马与大名战马 (`ma.brf`)
  # ----------------------------------------------------------------------------
  ["onr_horse_songfeng", "天下名马【松风】", [("songfeng", 0)], itp_type_horse|itp_merchandise, 0, 8500, body_armor(38)|difficulty(3)|horse_speed(45)|horse_maneuver(42)|horse_charge(34)|horse_scale(104)|hit_points(180), imodbits_horse_basic],
  ["onr_horse_heiyun",   "大名坐骑【黑云】", [("heiyun", 0)], itp_type_horse|itp_merchandise, 0, 7200, body_armor(35)|difficulty(2)|horse_speed(43)|horse_maneuver(40)|horse_charge(30)|horse_scale(102)|hit_points(165), imodbits_horse_basic],
  ["onr_horse_dalumao",  "名种良驹【大鹿毛】", [("dalumao", 0)], itp_type_horse|itp_merchandise, 0, 6000, body_armor(30)|difficulty(2)|horse_speed(44)|horse_maneuver(41)|horse_charge(28)|horse_scale(100)|hit_points(150), imodbits_horse_basic],
  ["onr_horse_limaoma",  "和种战马【栗毛】", [("limaoma", 0)], itp_type_horse|itp_merchandise, 0, 4800, body_armor(26)|difficulty(1)|horse_speed(42)|horse_maneuver(39)|horse_charge(25)|horse_scale(100)|hit_points(140), imodbits_horse_basic],
  ["onr_horse_zhanguoma", "战国南蛮甲胄战马", [("zhanguoma", 0)], itp_type_horse|itp_merchandise, 0, 5600, body_armor(42)|difficulty(2)|horse_speed(38)|horse_maneuver(36)|horse_charge(36)|horse_scale(102)|hit_points(175), imodbits_horse_basic],
  ["onr_horse_hujiama",  "当世具足铁甲战马", [("hujiama", 0)], itp_type_horse|itp_merchandise, 0, 5200, body_armor(40)|difficulty(2)|horse_speed(39)|horse_maneuver(37)|horse_charge(33)|horse_scale(101)|hit_points(170), imodbits_horse_basic],
  ["onr_horse_baima",    "和种御料白马", [("baima", 0)], itp_type_horse|itp_merchandise, 0, 3200, body_armor(22)|difficulty(1)|horse_speed(43)|horse_maneuver(40)|horse_charge(22)|horse_scale(99)|hit_points(130), imodbits_horse_basic],
  ["onr_horse_heima",    "和种漆黑骏马", [("heima", 0)], itp_type_horse|itp_merchandise, 0, 3400, body_armor(24)|difficulty(1)|horse_speed(43)|horse_maneuver(40)|horse_charge(24)|horse_scale(100)|hit_points(135), imodbits_horse_basic],
  ["onr_horse_hongma",   "赤备武者栗毛马", [("hongma", 0)], itp_type_horse|itp_merchandise, 0, 3000, body_armor(22)|difficulty(1)|horse_speed(42)|horse_maneuver(39)|horse_charge(23)|horse_scale(99)|hit_points(125), imodbits_horse_basic],
  ["onr_horse_huangma",  "黄骠行军马", [("huangma", 0)], itp_type_horse|itp_merchandise, 0, 1800, body_armor(18)|difficulty(1)|horse_speed(41)|horse_maneuver(38)|horse_charge(20)|horse_scale(98)|hit_points(115), imodbits_horse_basic],

  # ----------------------------------------------------------------------------
  # 5. 各大大名家纹背旗 / 背盾 (`beiqi.brf`)
  # ----------------------------------------------------------------------------
  ["onr_sashimono_oda",     "织田氏【木瓜纹】大名背旗", [("zhitianbeiqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 280, weight(1.5)|hit_points(220)|body_armor(8)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_tokugawa","德川氏【三叶葵】大名背旗", [("dechuanbeiqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 280, weight(1.5)|hit_points(220)|body_armor(8)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_takeda",  "武田氏【武田菱】大名背旗", [("wutianbeiqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 280, weight(1.5)|hit_points(220)|body_armor(8)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_mori",    "毛利氏【一文字三星】背旗", [("maolibeiqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 280, weight(1.5)|hit_points(220)|body_armor(8)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_shimazu", "岛津氏【丸十字】萨摩背旗", [("daojinbeiqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 280, weight(1.5)|hit_points(220)|body_armor(8)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_date",    "伊达氏【竹雀纹】仙台背旗", [("yidaqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 280, weight(1.5)|hit_points(220)|body_armor(8)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_otomo",   "大友氏【杏叶纹】丰后背旗", [("dayoubeiqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 280, weight(1.5)|hit_points(220)|body_armor(8)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_ashikaga","足利幕府【二引两】宗家背旗", [("zulibeiqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 350, weight(1.5)|hit_points(240)|body_armor(9)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_satake",  "佐竹氏【扇之月中】常陆背旗", [("zuozhuqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 260, weight(1.5)|hit_points(210)|body_armor(7)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_nanbu",   "南部氏【向鹤之丸】奥州背旗", [("nanbuqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 260, weight(1.5)|hit_points(210)|body_armor(7)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_white",   "上杉军【悬之乱龙】白背旗", [("ssbeiqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 180, weight(1.5)|hit_points(190)|body_armor(6)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_red",     "武田军【风林火山】军阵背旗", [("flhsqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 190, weight(1.5)|hit_points(190)|body_armor(6)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_blue",    "宇喜多氏【儿文字】备前背旗", [("yuduoqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 190, weight(1.5)|hit_points(190)|body_armor(6)|spd_rtng(90)|weapon_length(55), imodbits_shield],
  ["onr_sashimono_yellow",  "最上氏【二引两】山形背旗", [("yltbqi", 0)], itp_type_shield|itp_wooden_parry|itp_merchandise, itcf_carry_kite_shield, 190, weight(1.5)|hit_points(190)|body_armor(6)|spd_rtng(90)|weapon_length(55), imodbits_shield],
]
