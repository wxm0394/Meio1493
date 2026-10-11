# -*- coding: utf-8 -*-
"""
67 领主 + 3 君主 + 1 僭主 日式装备替换方案（2026-10-11）

来源：incoming/troop_review_k4k5k6k7.md（P0）、incoming/item_categories.md（288件新装备）
用法：整体粘贴到 d2026_troops.py 的 troop_equipment_overrides dict 中
     （modmerger 在编译时改写 troop index 7 装备列表，不碰红线 module_troops.py）

设计规则：
- D11 零卡拉迪亚：西洋盔/甲/武器/盾/马全部替换；盾仅1面（mudun·中式）→按D14宁缺毋滥留空
- D15 同势力同色系；头盔/甲胄不跨势力复用（靴3双4势力，K6与K4共用brown_samurai_boot，靴不在禁止之列）
- 武器映射：斧/双手剑→野太刀(nodachi)，单手剑/战镐→打刀(katana)，骑枪→十字枪/镰枪/薙刀(yari)，单刀领主配胁差
- 手甲：288件中无日式手甲，保留原手甲（D14）
- knight_4_9 的弓箭：无日式和弓素材，暂保留 itm_arrows+itm_long_bow（待用户定夺）
- P1 复制粘贴错误自动修复：knight_4_5 的 throwing_axes×2、knight_6_10/11/13/14/16/17/19 的 sarranid_boots_c×2
- 67领主=knight_4_1~20+knight_5_1~20+knight_6_1~20+knight_1_8~14；另附3君主+K6僭主
"""

lord_equipment_overrides = {
    # ---- K4 朝仓 Asakura（knight_4_1~20）：brown系 | 甲=brown_samurai 兜=brown_samuraiheikui/heiyuankuia 靴=brown_samurai_boot ----
    "trp_knight_4_1": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_mail_mittens", "itm_1no_dachi", "itm_1wakizashi"],
    "trp_knight_4_2": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_1katana", "itm_xxwakizashi"],
    "trp_knight_4_3": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_xxno_dachi", "itm_xxxwakizashi"],
    "trp_knight_4_4": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_xxkatana", "itm_1wakizashi"],
    "trp_knight_4_5": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_xxxkatana", "itm_xxwakizashi"],
    "trp_knight_4_6": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_mail_mittens", "itm_xxxlkatana", "itm_xxxwakizashi"],
    "trp_knight_4_7": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_mail_mittens", "itm_dao081401b", "itm_xxxno_dachi"],
    "trp_knight_4_8": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_wjddao", "itm_1wakizashi"],
    "trp_knight_4_9": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_wjddaoq", "itm_xxwakizashi", "itm_arrows", "itm_long_bow"],
    "trp_knight_4_10": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_xxxlno_dachi", "itm_xxxwakizashi"],
    "trp_knight_4_11": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_mail_mittens", "itm_1no_dachi", "itm_1wakizashi"],
    "trp_knight_4_12": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_mail_mittens", "itm_wushidao", "itm_xxwakizashi"],
    "trp_knight_4_13": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_wushidaoq", "itm_xxxwakizashi"],
    "trp_knight_4_14": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_1katana", "itm_1wakizashi"],
    "trp_knight_4_15": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_xxno_dachi", "itm_xxwakizashi"],
    "trp_knight_4_16": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_mail_mittens", "itm_xxkatana", "itm_xxxwakizashi"],
    "trp_knight_4_17": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_mail_mittens", "itm_xxxkatana", "itm_1wakizashi"],
    "trp_knight_4_18": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_xxxlkatana", "itm_xxxno_dachi"],
    "trp_knight_4_19": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_dao081401b", "itm_xxwakizashi"],
    "trp_knight_4_20": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_xxxlno_dachi", "itm_xxxwakizashi"],

    # ---- K5 大内 Ouchi（knight_5_1~20）：samurai_armor1c系+红兜 | 甲=samurai_armor1c/1c_2/_o 兜=samurai_helmet_red1/hongjiankui 靴=samurai_boots_o ----
    "trp_knight_5_1": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_xxxbkatana", "itm_xxxbwakizashi"],
    "trp_knight_5_2": ["itm_onr_samurai_horse", "itm_samurai_armor1c_2", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_xxxhwkatana", "itm_xxxbno_dachi"],
    "trp_knight_5_3": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_gauntlets", "itm_xxxhwno_dachi", "itm_xxxhwwakizashi"],
    "trp_knight_5_4": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_gauntlets", "itm_xxxlakatana", "itm_xxxlawakizashi"],
    "trp_knight_5_5": ["itm_onr_samurai_horse", "itm_samurai_armor1c_2", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_gauntlets", "itm_xxxbno_dachi", "itm_xxxlwakizashi"],
    "trp_knight_5_6": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_gauntlets", "itm_xxxhwno_dachi", "itm_xxxbwakizashi"],
    "trp_knight_5_7": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_gauntlets", "itm_xxxbkatana", "itm_xxxhwwakizashi"],
    "trp_knight_5_8": ["itm_onr_samurai_horse", "itm_samurai_armor1c_2", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_gauntlets", "itm_xxxhwkatana", "itm_xxxbno_dachi"],
    "trp_knight_5_9": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_gauntlets", "itm_xxxhwno_dachi", "itm_xxxlawakizashi"],
    "trp_knight_5_10": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_gauntlets", "itm_xxxlakatana", "itm_xxxlwakizashi"],
    "trp_knight_5_11": ["itm_onr_samurai_horse", "itm_samurai_armor1c_2", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_xxxbkatana", "itm_xxxbwakizashi"],
    "trp_knight_5_12": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_xxxhwkatana", "itm_xxxhwwakizashi"],
    "trp_knight_5_13": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_gauntlets", "itm_xxxbno_dachi", "itm_xxxlawakizashi"],
    "trp_knight_5_14": ["itm_onr_samurai_horse", "itm_samurai_armor1c_2", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_gauntlets", "itm_xxxlakatana", "itm_xxxlwakizashi"],
    "trp_knight_5_15": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_gauntlets", "itm_xxxhwno_dachi", "itm_xxxbwakizashi"],
    "trp_knight_5_16": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_xxxbkatana", "itm_xxxhwwakizashi"],
    "trp_knight_5_17": ["itm_onr_samurai_horse", "itm_samurai_armor1c_2", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_xxxhwkatana", "itm_xxxlawakizashi"],
    "trp_knight_5_18": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_gauntlets", "itm_xxxlakatana", "itm_xxxlwakizashi"],
    "trp_knight_5_19": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_gauntlets", "itm_xxxbkatana", "itm_xxxbno_dachi"],
    "trp_knight_5_20": ["itm_onr_samurai_horse", "itm_samurai_armor1c_2", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_gauntlets", "itm_xxxhwkatana", "itm_xxxbwakizashi"],

    # ---- K6 山名 Yamana（knight_6_1~20）：sbsamurai系 | 甲=sbsamurai_armorgg系列 兜=shanzikui/vkui 靴=brown_samurai_boot（注：3双靴4势力，K6与K4共用） 长枪→十字枪/镰枪/薙刀 ----
    "trp_knight_6_1": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_leather_gloves", "itm_jumonji_yari1", "itm_xxkatana"],
    "trp_knight_6_2": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_1", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_leather_gloves", "itm_kata_kamayari1", "itm_xxxkatana", "itm_xxno_dachi"],
    "trp_knight_6_3": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_2", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_xxxno_dachi", "itm_xxwakizashi"],
    "trp_knight_6_4": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_lamellar_gauntlets", "itm_wjddao_1", "itm_su_yari1"],
    "trp_knight_6_5": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_1", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_xxxbno_dachi", "itm_xxxwakizashi"],
    "trp_knight_6_6": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_2", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_o_naginata1", "itm_xxxbkatana"],
    "trp_knight_6_7": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_1katana", "itm_xxxbwakizashi"],
    "trp_knight_6_8": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_1", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_xxkatana", "itm_ko_naginata1", "itm_xxxkatana"],
    "trp_knight_6_9": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_2", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_sasaho_yari", "itm_wjddao_1"],
    "trp_knight_6_10": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_lamellar_gauntlets", "itm_take_yari1", "itm_xxxbkatana"],
    "trp_knight_6_11": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_1", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_leather_gloves", "itm_1katana", "itm_xxwakizashi"],
    "trp_knight_6_12": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_2", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_kagiyari1", "itm_xxkatana"],
    "trp_knight_6_13": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_xxno_dachi", "itm_xxxwakizashi"],
    "trp_knight_6_14": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_1", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_kikuchi_yari1", "itm_xxxkatana"],
    "trp_knight_6_15": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_2", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_xxxno_dachi", "itm_xxxbwakizashi"],
    "trp_knight_6_16": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_leather_gloves", "itm_omi_no_yari1", "itm_wjddao_1"],
    "trp_knight_6_17": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_1", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_leather_gloves", "itm_xxxbkatana", "itm_xxwakizashi"],
    "trp_knight_6_18": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_2", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_jumonji_yari2", "itm_1katana"],
    "trp_knight_6_19": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_xxkatana", "itm_xxxbno_dachi"],
    "trp_knight_6_20": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_1", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_kata_kamayari2", "itm_xxxkatana"],

    # ---- K7 细川 Hosokawa（knight_1_8~14）：ronin系 | 甲=ronin_armor1/1_1/ryuzsamurai_armor1 兜=brown_samuraiyuankui 靴=ronin_shoes1 ----
    "trp_knight_1_8": ["itm_onr_samurai_horse", "itm_ronin_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_gauntlets", "itm_xxkatana", "itm_1no_dachi"],
    "trp_knight_1_9": ["itm_onr_samurai_horse", "itm_ronin_armor1_1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_scale_gauntlets", "itm_xxxkatana", "itm_1wakizashi"],
    "trp_knight_1_10": ["itm_onr_samurai_horse", "itm_ryuzsamurai_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_gauntlets", "itm_xxno_dachi", "itm_xxwakizashi"],
    "trp_knight_1_11": ["itm_onr_samurai_horse", "itm_ronin_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_gauntlets", "itm_wjddao", "itm_1wakizashi"],
    "trp_knight_1_12": ["itm_onr_samurai_horse", "itm_ronin_armor1_1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_gauntlets", "itm_wushidao", "itm_xxwakizashi"],
    "trp_knight_1_13": ["itm_onr_samurai_horse", "itm_ryuzsamurai_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_gauntlets", "itm_xxkatana", "itm_1no_dachi"],
    "trp_knight_1_14": ["itm_onr_samurai_horse", "itm_ronin_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_scale_gauntlets", "itm_xxxkatana", "itm_1wakizashi"],

    # ---- 君主 Lords（P0）：手工精选 ----
    "trp_kingdom_4_lord": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_xxxlkatana", "itm_xxxwakizashi"],
    "trp_kingdom_5_lord": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_gauntlets", "itm_xxxbkatana", "itm_xxxbwakizashi"],
    "trp_kingdom_6_lord": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_jumonji_yari1", "itm_xxkatana"],

    # ---- K6僭主 Pretender（P0-3）：原5件无盔→补盔+日式化 ----
    "trp_kingdom_6_pretender": ["itm_onr_samurai_horse", "itm_sbsamurai_armorgg_1", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_leather_gloves", "itm_xxxkatana"],

}
