# -*- coding: utf-8 -*-
# MEIO1493 salvage batch1: 49 item definitions referenced by Yamana/Hosokawa
# troop equipment overrides, extracted verbatim from s5 catalog files.
# Batch3 (full catalog import) removes this file to avoid duplicate definitions.
from header_common import *
from header_items import *
from header_operations import *
from header_triggers import *
from module_constants import *
from ID_factions import *

speed_rating = spd_rtng
imodbit_timid = 0
imodbits_none = 0
imodbits_horse_basic = imodbit_swaybacked|imodbit_lame|imodbit_spirited|imodbit_heavy|imodbit_stubborn|imodbit_timid
imodbits_cloth  = imodbit_tattered | imodbit_ragged | imodbit_sturdy | imodbit_thick | imodbit_hardened
imodbits_armor  = imodbit_rusty | imodbit_battered | imodbit_crude | imodbit_thick | imodbit_reinforced |imodbit_lordly
imodbits_plate  = imodbit_cracked | imodbit_rusty | imodbit_battered | imodbit_crude | imodbit_thick | imodbit_reinforced |imodbit_lordly
imodbits_polearm = imodbit_cracked | imodbit_bent | imodbit_balanced
imodbits_polearm_high = imodbit_cracked | imodbit_bent | imodbit_balanced | imodbit_tempered | imodbit_masterwork
imodbits_shield = imodbit_cracked | imodbit_battered | imodbit_thick | imodbit_reinforced
imodbits_sword   = imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered
imodbits_sword_high = imodbit_rusty | imodbit_chipped | imodbit_balanced | imodbit_tempered | imodbit_masterwork
all_kingdoms = [fac_kingdom_1, fac_kingdom_2, fac_kingdom_3, fac_kingdom_4, fac_kingdom_5, fac_kingdom_6]

salvage_s5_items = [
  # itm_ashi_kozane from module_items_gde_650_catalog.py
  ["ashi_kozane", "Retainer Armor 1", [('ashi_kozane', 0)], 16842765, 0, 1050, weight(15.0)|body_armor(33)|leg_armor(12)|difficulty(7), 704643236],
  # itm_cruise_yoroi from module_items_gde_650_catalog.py
  ["cruise_yoroi", "Mogami Armor 8", [('cruise_yoroi', 0)], 16842765, 0, 1400, weight(19.0)|body_armor(49)|leg_armor(13)|difficulty(10), 704643236],
  # itm_cruise_yoroi2 from module_items_gde_650_catalog.py
  ["cruise_yoroi2", "Mogami Armor 9", [('cruise_yoroi2', 0)], 16842765, 0, 1400, weight(19.0)|body_armor(49)|leg_armor(13)|difficulty(10), 704643236],
  # itm_dou_hatuburi from douran_items.py
  [
 "dou_hatuburi", "Dou_Hatuburi", [("Hantuburi1",0)], 
 itp_merchandise| itp_type_head_armor| itp_doesnt_cover_hair, 0, 260 , weight(0.35)
 | abundance(34)| head_armor(12)| body_armor(0)| leg_armor(0)| difficulty(5), imodbits_plate 
],
  # itm_dou_hatuburi2 from douran_items.py
  [
 "dou_hatuburi2", "Dou_Hatuburi2", [("Hantuburi2",0)], 
 itp_merchandise| itp_type_head_armor, 0, 460, weight(0.65)
 | abundance(32)| head_armor(15)| body_armor(0)| leg_armor(0)| difficulty(5), imodbits_plate 
],
  # itm_dou_nagamaki from douran_items.py
  [
 "dou_nagamaki", "Dou_Nagamaki", [("Nagamaki1",0)], 
 itp_type_polearm| itp_merchandise| itp_primary| itp_penalty_with_shield| itp_wooden_parry| itp_two_handed,
 itc_nodachi| itcf_carry_sword_back, 4000 , weight(6.2)
 |abundance(24)| difficulty(14)| spd_rtng(74)| weapon_length(200)| swing_damage(53, cut)| thrust_damage(0,  pierce), 
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
 , [], [fac_kingdom_3,fac_kingdom_6 ] #sell only uesugi, satake, utsunomiya
],
  # itm_dou_tekkou4 from douran_items.py
  [
 "dou_tekkou4","dou_tekkou4", [("dou_tekkou4L",0)],
 itp_merchandise| itp_type_hand_armor, 0, 750, weight(0.35)
 |abundance(4)| body_armor(5)| difficulty(12), imodbits_armor
],
  # itm_dou_waraji1 from douran_items.py
  [
 "dou_waraji1", "dou_waraji1", [("dou_waraji1",0)],
 itp_merchandise| itp_type_foot_armor| itp_civilian| itp_attach_armature, 0, 10, weight(0.1)
 |abundance(92)| head_armor(0)| body_armor(0)| leg_armor(1)| difficulty(5) ,imodbits_cloth 
],
  # itm_eboshi_helm1_red from module_items_gde_650_catalog.py
  ["eboshi_helm1_red", "Happuri Eboshi  1", [('Eboshi_helm1_red', 0)], 65548, 0, 576, weight(1.75)|head_armor(25), 123731968],
  # itm_eboshi_helm2_red from module_items_gde_650_catalog.py
  ["eboshi_helm2_red", "Happuri Eboshi  3", [('Eboshi_helm2_red', 0)], 65548, 0, 576, weight(1.75)|head_armor(28), 123731968],
  # itm_gekokujo_haratearuda_5 from module_items_gde_650_catalog.py
  ["gekokujo_haratearuda_5", "Tatami Hara-Ate Armor 1", [('gekokujo_haratearuda_5', 0)], 16842765, 0, 200, weight(6.0)|abundance(200)|body_armor(17)|leg_armor(6), 704643236],
  # itm_gekokujo_kabuto_nanban_h_6 from module_items_bushi.py
  ["gekokujo_kabuto_nanban_h_6", "Momonari Kabuto 6", [("gekokujo_kabuto_nanban_h_6",0)], itp_merchandise|itp_type_head_armor   ,0, 2142 , weight(4)|abundance(100)|head_armor(48)|body_armor(0)|leg_armor(0)|difficulty(0) ,imodbits_plate ],
  # itm_gekokujo_mogami_long_13 from module_items_gde_650_catalog.py
  ["gekokujo_mogami_long_13", "Mogami Armor 13", [('gekokujo_mogami_long_13', 0)], 16842765, 0, 1400, weight(19.0)|body_armor(47)|leg_armor(13)|difficulty(9), 704643236],
  # itm_gekokujo_mogami_long_3 from module_items_gde_650_catalog.py
  ["gekokujo_mogami_long_3", "Mogami Armor 15", [('gekokujo_mogami_long_3', 0)], 16842765, 0, 1400, weight(19.0)|body_armor(47)|leg_armor(13)|difficulty(9), 704643236],
  # itm_gekokujo_okegawa_half_3 from module_items_bushi.py
  ["gekokujo_okegawa_half_3", "Okegawa Hara-Ate Armor 3", [("gekokujo_okegawa_half_3",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs ,0, 260 , weight(8)|abundance(150)|head_armor(0)|body_armor(21)|leg_armor(7)|difficulty(0) ,imodbits_armor ],
  # itm_gekokujo_okegawa_half_6 from module_items_bushi.py
  ["gekokujo_okegawa_half_6", "Okegawa Hara-Ate Armor 6", [("gekokujo_okegawa_half_6",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs ,0, 260 , weight(8)|abundance(150)|head_armor(0)|body_armor(21)|leg_armor(7)|difficulty(0) ,imodbits_armor ],
  # itm_gekokujo_okegawa_short_12 from module_items_bushi.py
  ["gekokujo_okegawa_short_12", "Okegawa Retainer Armor 8", [("gekokujo_okegawa_short_12",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs ,0, 1050 , weight(15)|abundance(100)|head_armor(0)|body_armor(35)|leg_armor(10)|difficulty(7) ,imodbits_armor ],
  # itm_gekokujo_okegawa_short_3 from module_items_bushi.py
  ["gekokujo_okegawa_short_3", "Okegawa Retainer Armor 10", [("gekokujo_okegawa_short_3",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs ,0, 1050 , weight(15)|abundance(100)|head_armor(0)|body_armor(35)|leg_armor(10)|difficulty(7) ,imodbits_armor ],
  # itm_gekokujo_retainer_takeda2 from module_items_gde_650_catalog.py
  ["gekokujo_retainer_takeda2", "Retainer Armor 19", [('gekokujo_retainer_takeda2', 0)], 16842765, 0, 1050, weight(15.0)|body_armor(35)|leg_armor(10)|difficulty(7), 704643236],
  # itm_gekokujo_tatami_half_3 from module_items_bushi.py
  ["gekokujo_tatami_half_3", "Tatami Hara-Ate Armor 5", [("gekokujo_tatami_half_3",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs ,0, 200 , weight(6)|abundance(200)|head_armor(0)|body_armor(16)|leg_armor(6)|difficulty(0) ,imodbits_armor ],
  # itm_gekokujo_tekko_3_3 from module_items_bushi.py
  ["gekokujo_tekko_3_3", "Tekko 3", [("gf_tekko_2_3_L",0)], itp_merchandise|itp_type_hand_armor,0, 564, weight(0.5)|abundance(100)|body_armor(5)|difficulty(0),imodbits_cloth],
  # itm_hachimaki1 from module_items_gde_650_catalog.py
  ["hachimaki1", "Hachimaki", [('Hachimaki1', 0)], 65548, 0, 576, weight(1.75)|head_armor(14), 123731968],
  # itm_hachimaki_helm_red from module_items_gde_650_catalog.py
  ["hachimaki_helm_red", "Hanpo Hachimaki 2", [('Hachimaki_helm_red', 0)], 65548, 0, 176, weight(1.75)|head_armor(26), 123731968],
  # itm_hachimaki_sam from module_items_gde_650_catalog.py
  ["hachimaki_sam", "Samurai Hachimaki", [('Hachimaki_sam', 0)], 65548, 0, 576, weight(1.75)|head_armor(14), 123731968],
  # itm_onr_bamboo_spear from onr_items.py
  ["onr_bamboo_spear", "Bamboo Spear 2", [('bamboo_spear', 0)], 0x419004, 0xf000000100100, 40, weight(2.5) | abundance(100) | difficulty(6) | spd_rtng(110) | weapon_length(200) | thrust_damage(17, pierce), 0xa, [], all_kingdoms],
  # itm_onr_billhook_yari from onr_items.py
  ["onr_billhook_yari", "Hozu Hi Yari", [('billhook_yari', 0)], 0x419004, 0xf000001f00f00, 1414, weight(3.0) | abundance(100) | difficulty(10) | hit_points(38912) | spd_rtng(88) | weapon_length(148) | thrust_damage(30, cut) | swing_damage(38, cut), 0xa, [], all_kingdoms],
  # itm_onr_jingasa_lightblue from opensource_new_items.py
  ["onr_jingasa_lightblue",   "浅蓝漆足轻阵笠", [("blanli", 0)], itp_type_head_armor|itp_merchandise, 0, 120, weight(1.5)|head_armor(24), imodbits_armor],
  # itm_onr_jingasa_red_crest from opensource_new_items.py
  ["onr_jingasa_red_crest",   "朱漆金印备前阵笠", [("hongliw", 0)], itp_type_head_armor|itp_merchandise, 0, 170, weight(1.5)|head_armor(26), imodbits_armor],
  # itm_onr_jingasa_red_plain from opensource_new_items.py
  ["onr_jingasa_red_plain",   "朱漆赤备阵笠", [("hongli", 0)], itp_type_head_armor|itp_merchandise, 0, 130, weight(1.5)|head_armor(25), imodbits_armor],
  # itm_onr_kataginu_h from onr_items.py
  ["onr_kataginu_h", "Kataginu 8", [('samurai_civil_h', 0)], 0x2101100d, 0x0, 180, weight(1.0) | abundance(75) | body_armor(3), 0x7600000, [], all_kingdoms],
  # itm_onr_kataginu_k from onr_items.py
  ["onr_kataginu_k", "Kataginu 11", [('samurai_civil_k', 0)], 0x2101100d, 0x0, 180, weight(1.0) | abundance(75) | body_armor(3), 0x7600000, [], all_kingdoms],
  # itm_onr_kiyomasa_kamayari from onr_items.py
  ["onr_kiyomasa_kamayari", "Kamayari 2", [('kiyomasa_kamayari', 0)], 0x419004, 0xf000001f00f00, 5468, weight(3.0) | abundance(100) | difficulty(10) | hit_points(35840) | spd_rtng(87) | weapon_length(172) | thrust_damage(42, cut) | swing_damage(35, cut), 0xa, [], all_kingdoms],
  # itm_onr_ko_naginata from onr_items.py
  ["onr_ko_naginata", "Ko Naginata 1", [('ko_naginata', 0), ('ko_naginataB', 0)], 0x619004, 0xf000001e00f00, 768, weight(5.0) | abundance(100) | hit_points(33792) | spd_rtng(100) | weapon_length(118) | max_ammo(100) | thrust_damage(18, cut) | swing_damage(33, cut), 0xa, [], all_kingdoms],
  # itm_onr_ko_naginatab from onr_items.py
  ["onr_ko_naginatab", "Ko Naginata 2", [('ko_naginataB', 0)], 0x619004, 0xf000001e00f00, 768, weight(5.0) | abundance(100) | hit_points(33792) | spd_rtng(100) | weapon_length(118) | thrust_damage(18, cut) | swing_damage(33, cut), 0xa, [], all_kingdoms],
  # itm_onr_kosode_h from onr_items.py
  ["onr_kosode_h", "Kosode 3", [('silk_tunic_c', 0)], 0x2101100d, 0x0, 45, weight(5.0) | abundance(75) | body_armor(2), 0x7600000, [], all_kingdoms],
  # itm_onr_nageyari from onr_items.py
  ["onr_nageyari", "Nage-Yari", [('nage-yari', 0)], 0x41100a, 0x40000, 240, weight(5.0) | abundance(100) | spd_rtng(91) | shoot_speed(20) | weapon_length(33) | max_ammo(3) | thrust_damage(65, cut), 0x40000000008, [], all_kingdoms],
  # itm_onr_nagimaki from onr_items.py
  ["onr_nagimaki", "Nagimaki", [('nagimaki', 0)], 0x619004, 0xf000001e00f00, 1132, weight(5.25) | abundance(100) | difficulty(11) | hit_points(43008) | spd_rtng(75) | weapon_length(136) | thrust_damage(24, cut) | swing_damage(42, cut), 0xa, [], all_kingdoms],
  # itm_onr_peasant_shoes_butao from opensource_new_items.py
  ["onr_peasant_shoes_butao", "行脚布套草鞋", [("gekokujo_sandal_1", 0)], itp_type_foot_armor|itp_merchandise|itp_civilian|itp_attach_armature, 0, 15, weight(0.8)|leg_armor(8), imodbits_cloth],
  # itm_onr_short_su_yari from onr_items.py
  ["onr_short_su_yari", "Short Su Yari", [('suyari_short', 0)], 0x419004, 0xf000001900f00, 768, weight(3.0) | abundance(100) | difficulty(7) | hit_points(21504) | spd_rtng(109) | weapon_length(150) | thrust_damage(41, cut) | swing_damage(21, cut), 0xa, [], all_kingdoms],
  # itm_onr_suge_gasa from onr_items.py
  ["onr_suge_gasa", "Suge Gasa", [('kasa', 0)], 0x2101100c, 0x0, 15, weight(0.5) | abundance(100) | head_armor(1), 0x7600000, [], all_kingdoms],
  # itm_onr_togakure_bisento from onr_items.py
  ["onr_togakure_bisento", "Togakure Bisento", [('togakure_bisento', 0)], 0x611004, 0xf000001e00f00, 4518, weight(6.5) | abundance(100) | difficulty(12) | hit_points(53248) | spd_rtng(55) | weapon_length(196) | thrust_damage(26, cut) | swing_damage(52, cut), 0xa, [], all_kingdoms],
  # itm_onr_tokko from onr_items.py
  ["onr_tokko", "Tokko", [('tokko', 0)], 0x41100a, 0x20000, 15, weight(4.0) | abundance(100) | difficulty(1) | spd_rtng(97) | shoot_speed(12) | weapon_length(8) | max_ammo(8) | thrust_damage(20, blunt), 0x40000000000, [], all_kingdoms],
  # itm_red_samurai_oke4 from module_items_gde_650_catalog.py
  ["red_samurai_oke4", "Gunshi Gusoku 10", [('red_samurai_oke4', 0)], 16842765, 0, 1400, weight(19.0)|body_armor(48)|leg_armor(15)|difficulty(9), 704643236],
  # itm_scale_gusoku2 from module_items_gde_650_catalog.py
  ["scale_gusoku2", "Scale Gunshi Gusoku", [('scale_gusoku2', 0)], 16842765, 0, 1400, weight(19.0)|body_armor(49)|leg_armor(16)|difficulty(9), 704643236],
  # itm_spk3 from module_items_gde_650_catalog.py
  ["spk3", "Zunari Kabuto 4", [('spk3', 0)], 65548, 0, 940, weight(4.0)|head_armor(41), 704643238],
  # itm_sugo_gen_clothes from module_items_gde_650_catalog.py
  ["sugo_gen_clothes", "Koromo 1", [('Sugo_gen_clothes', 0)], 16846606, 0, 925, weight(4.0)|abundance(50)|body_armor(3)|leg_armor(20), 704643236],
  # itm_sune_ate_aka from module_items_kengeki.py
  ["sune_ate_aka", "Sune Ate Aka", [("suneate2", 0)], 0x20010F0E, 0, 280, weight(2.75) | leg_armor(20), 0x000007600000],
  # itm_takeyari from module_items_kengeki.py
  ["takeyari", "Takeyari", [("bamboo_spear", 0)], 0x88650004, 0x001F00017C000F00, 75, weight(2.00) | spd_rtng(97) | weapon_length(160) | thrust_damage(21, pierce) | swing_damage(19, blunt), 0x00000000200A],
  # itm_waraji from module_items_kengeki.py
  ["waraji", "Waraji", [("waraji", 0)], 0x20010F0E, 0, 54, weight(0.50) | leg_armor(10), 0x000007600000],
]
