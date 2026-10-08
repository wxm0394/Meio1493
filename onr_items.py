# -*- coding: utf-8 -*-
from header_items import *
from ID_factions import fac_kingdom_1, fac_kingdom_2, fac_kingdom_3, fac_kingdom_4, fac_kingdom_5, fac_kingdom_6

all_kingdoms = [fac_kingdom_1, fac_kingdom_2, fac_kingdom_3, fac_kingdom_4, fac_kingdom_5, fac_kingdom_6]

imodbits_none = 0
imodbits_cloth = imodbit_tattered | imodbit_ragged | imodbit_sturdy | imodbit_thick | imodbit_hardened
imodbits_armor = imodbit_rusty | imodbit_battered | imodbit_crude | imodbit_thick | imodbit_reinforced | imodbit_lordly
imodbits_plate = imodbit_cracked | imodbit_rusty | imodbit_battered | imodbit_crude | imodbit_thick | imodbit_reinforced | imodbit_lordly
imodbits_polearm = imodbit_cracked | imodbit_bent | imodbit_balanced
imodbits_polearm_high = imodbit_cracked | imodbit_bent | imodbit_balanced | imodbit_tempered | imodbit_masterwork
imodbits_shield = imodbit_cracked | imodbit_battered | imodbit_thick | imodbit_reinforced
imodbits_sword = imodbit_rusty | imodbit_chipped | imodbit_balanced | imodbit_tempered
imodbits_sword_high = imodbit_rusty | imodbit_chipped | imodbit_balanced | imodbit_tempered | imodbit_masterwork
imodbits_sword_2h = imodbit_rusty | imodbit_chipped | imodbit_heavy | imodbit_balanced
imodbits_sword_2h_high = imodbit_rusty | imodbit_chipped | imodbit_heavy | imodbit_balanced | imodbit_tempered | imodbit_masterwork
imodbits_mace = imodbit_rusty | imodbit_chipped | imodbit_heavy
imodbits_bow = imodbit_cracked | imodbit_bent | imodbit_strong | imodbit_masterwork
imodbits_missile = imodbit_bent | imodbit_large_bag

# ==============================================================================
# S2 阶段 4 批量导入：78 款室町/战国和风核心装备
# ==============================================================================
onr_items = [

  # ----------------------------------------------------------------------------
  # 1.1 大铠 (O-Yoroi)
  # ----------------------------------------------------------------------------
  ["onr_o_yoroi_a", "O-Yoroi (Kuro-Ito Red)", [('oyoroi_neutral_a', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 12500, weight(28) | abundance(100) | head_armor(0) | body_armor(70) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_b", "O-Yoroi (Kuro-Ito White)", [('oyoroi_neutral_b', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 12500, weight(28) | abundance(100) | head_armor(0) | body_armor(70) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_c", "O-Yoroi (Hosokawa Blue)", [('oyoroi_hoso_a', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 13200, weight(28) | abundance(100) | head_armor(0) | body_armor(71) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_d", "O-Yoroi (Hosokawa Red)", [('oyoroi_hoso_b', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 13200, weight(28) | abundance(100) | head_armor(0) | body_armor(71) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_e", "O-Yoroi (Hosokawa Green)", [('oyoroi_hoso_c', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 13200, weight(28) | abundance(100) | head_armor(0) | body_armor(71) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_f", "O-Yoroi (Yamana Red)", [('oyoroi_yama_a', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 13200, weight(28) | abundance(100) | head_armor(0) | body_armor(71) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_g", "O-Yoroi (Yamana Black)", [('oyoroi_yama_b', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 13200, weight(28) | abundance(100) | head_armor(0) | body_armor(71) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_h", "O-Yoroi (Yamana White)", [('oyoroi_yama_c', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 13200, weight(28) | abundance(100) | head_armor(0) | body_armor(71) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_i", "O-Yoroi (Kin-Kozane Special)", [('oyoroi_special', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 14500, weight(29) | abundance(100) | head_armor(0) | body_armor(74) | leg_armor(62) | difficulty(13), imodbits_armor, [], all_kingdoms],
  ["onr_o_yoroi_j", "O-Yoroi (Sabitsuke Iron)", [('oyoroi_bandit', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 11800, weight(27) | abundance(100) | head_armor(0) | body_armor(68) | leg_armor(58) | difficulty(11), imodbits_armor, [], all_kingdoms],

  # ----------------------------------------------------------------------------
  # 1.2 腹卷 (Haramaki)
  # ----------------------------------------------------------------------------
  ["onr_haramaki_dou_a", "Haramaki Dou (Hosokawa)", [('haramaki_hoso', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 4800, weight(16) | abundance(100) | head_armor(0) | body_armor(44) | leg_armor(40) | difficulty(7), imodbits_armor, [], all_kingdoms],
  ["onr_haramaki_dou_b", "Haramaki Dou (Yamana)", [('haramaki_yama', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 4800, weight(16) | abundance(100) | head_armor(0) | body_armor(44) | leg_armor(40) | difficulty(7), imodbits_armor, [], all_kingdoms],
  ["onr_haramaki_dou_c", "Haramaki Dou (Bandit)", [('haramaki_bandit', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 3600, weight(15) | abundance(100) | head_armor(0) | body_armor(38) | leg_armor(36) | difficulty(6), imodbits_armor, [], all_kingdoms],
  ["onr_haramaki_dou_d", "Haramaki Dou (Neutral)", [('haramaki_neutral', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 4200, weight(15) | abundance(100) | head_armor(0) | body_armor(40) | leg_armor(38) | difficulty(6), imodbits_armor, [], all_kingdoms],
  ["onr_haramaki_douo", "Haramaki Dou-O", [('haramaki_neutral', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 5200, weight(17) | abundance(100) | head_armor(0) | body_armor(46) | leg_armor(42) | difficulty(8), imodbits_armor, [], all_kingdoms],
  ["onr_haramaki_dout_a", "Haramaki Dou-T A", [('haramaki_white', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 5400, weight(17) | abundance(100) | head_armor(0) | body_armor(46) | leg_armor(42) | difficulty(8), imodbits_armor, [], all_kingdoms],
  ["onr_haramaki_dout_b", "Haramaki Dou-T B", [('haramaki_red', 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0x0, 5400, weight(17) | abundance(100) | head_armor(0) | body_armor(46) | leg_armor(42) | difficulty(8), imodbits_armor, [], all_kingdoms],

  # ----------------------------------------------------------------------------
  # 1.3 直垂与小袖 (Hitatare & Kosode)
  # ----------------------------------------------------------------------------
  ["onr_hitatare", "Hitatare Formal Robe", [('hitatare5', 0), ('hitatare4', 0), ('hitatare3', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 380, weight(2) | abundance(100) | head_armor(0) | body_armor(12) | leg_armor(6), imodbits_cloth, [], all_kingdoms],
  ["onr_coarse_kosode_a", "Coarse Kosode A", [('cloth_tunic_a', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 55, weight(1.5) | abundance(100) | head_armor(0) | body_armor(7) | leg_armor(2), imodbits_cloth, [], all_kingdoms],
  ["onr_coarse_kosode_b", "Coarse Kosode B", [('cloth_tunic_b', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 55, weight(1.5) | abundance(100) | head_armor(0) | body_armor(7) | leg_armor(2), imodbits_cloth, [], all_kingdoms],
  ["onr_coarse_kosode_c", "Coarse Kosode C", [('cloth_tunic_c', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 55, weight(1.5) | abundance(100) | head_armor(0) | body_armor(7) | leg_armor(2), imodbits_cloth, [], all_kingdoms],
  ["onr_kosode_a", "Common Kosode A", [('simple_shirt_a', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 120, weight(1.5) | abundance(100) | head_armor(0) | body_armor(10) | leg_armor(4), imodbits_cloth, [], all_kingdoms],
  ["onr_kosode_b", "Common Kosode B", [('simple_shirt_b', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 120, weight(1.5) | abundance(100) | head_armor(0) | body_armor(10) | leg_armor(4), imodbits_cloth, [], all_kingdoms],
  ["onr_kosode_c", "Common Kosode C", [('simple_shirt_c', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 120, weight(1.5) | abundance(100) | head_armor(0) | body_armor(10) | leg_armor(4), imodbits_cloth, [], all_kingdoms],
  ["onr_kosode_d", "Common Kosode D", [('simple_shirt_d', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 120, weight(1.5) | abundance(100) | head_armor(0) | body_armor(10) | leg_armor(4), imodbits_cloth, [], all_kingdoms],
  ["onr_kosode_e", "Common Kosode E", [('simple_shirt_e', 0)], itp_type_body_armor | itp_covers_legs | itp_civilian | itp_merchandise, 0x0, 120, weight(1.5) | abundance(100) | head_armor(0) | body_armor(10) | leg_armor(4), imodbits_cloth, [], all_kingdoms],

  # ----------------------------------------------------------------------------
  # 1.4 室町乌帽子与兜 (Eboshi & Kabuto)
  # ----------------------------------------------------------------------------
  ["onr_samurai_eboshi", "Samurai Eboshi", [('samurai_eboshi', 0)], itp_type_head_armor | itp_civilian | itp_merchandise, 0x0, 180, weight(1) | abundance(100) | head_armor(15), imodbits_cloth, [], all_kingdoms],
  ["onr_ori_eboshi", "Ori-Eboshi", [('ori_eboshi', 0)], itp_type_head_armor | itp_civilian | itp_merchandise, 0x0, 160, weight(1) | abundance(100) | head_armor(14), imodbits_cloth, [], all_kingdoms],
  ["onr_tateage_eboshi", "Tateage-Eboshi", [('tateage_eboshi', 0)], itp_type_head_armor | itp_civilian | itp_merchandise, 0x0, 200, weight(1) | abundance(100) | head_armor(16), imodbits_cloth, [], all_kingdoms],
  ["onr_tachi_eboshi", "Tachi-Eboshi", [('tachi_eboshi', 0)], itp_type_head_armor | itp_civilian | itp_merchandise, 0x0, 220, weight(1) | abundance(100) | head_armor(16), imodbits_cloth, [], all_kingdoms],
  ["onr_happuri_eboshi", "Happuri Eboshi", [('happuri_eboshi', 0)], itp_type_head_armor | itp_civilian | itp_merchandise, 0x0, 320, weight(1.5) | abundance(100) | head_armor(22), imodbits_cloth, [], all_kingdoms],
  ["onr_kasa_jikoro_kabuto", "Kasa-Jikoro Kabuto", [('kasa_jikoro_kabuto_neutral', 0)], itp_type_head_armor | itp_fit_to_head | itp_merchandise, 0x0, 2800, weight(3) | abundance(100) | head_armor(44), imodbits_armor, [], all_kingdoms],
  ["onr_kasa_jikoro_kabuto_2", "Kasa-Jikoro Kabuto (Hosokawa)", [('kasa_jikoro_kabuto_hoso', 0)], itp_type_head_armor | itp_fit_to_head | itp_merchandise, 0x0, 3100, weight(3) | abundance(100) | head_armor(46), imodbits_armor, [], all_kingdoms],
  ["onr_kasa_jikoro_kabuto_3", "Kasa-Jikoro Kabuto (Yamana)", [('kasa_jikoro_kabuto_yama', 0)], itp_type_head_armor | itp_fit_to_head | itp_merchandise, 0x0, 3100, weight(3) | abundance(100) | head_armor(46), imodbits_armor, [], all_kingdoms],
  ["onr_kasa_jikoro_kabuto_4", "Kasa-Jikoro Kabuto A", [('kabuto_hoso_a', 0)], itp_type_head_armor | itp_fit_to_head | itp_merchandise, 0x0, 2900, weight(3) | abundance(100) | head_armor(45), imodbits_armor, [], all_kingdoms],
  ["onr_kasa_jikoro_kabuto_5", "Kasa-Jikoro Kabuto B", [('kabuto_hoso_b', 0)], itp_type_head_armor | itp_fit_to_head | itp_merchandise, 0x0, 2900, weight(3) | abundance(100) | head_armor(45), imodbits_armor, [], all_kingdoms],

  # ----------------------------------------------------------------------------
  # 1.5 足具/草鞋与胫当 (Footwear)
  # ----------------------------------------------------------------------------
  ["onr_waraji_a", "Waraji Straw Sandals A", [('waraji_a', 0)], itp_type_foot_armor | itp_attach_armature | itp_civilian | itp_merchandise, 0x0, 30, weight(0.5) | abundance(100) | leg_armor(4), imodbits_cloth, [], all_kingdoms],
  ["onr_waraji_b", "Waraji Straw Sandals B", [('waraji_b', 0)], itp_type_foot_armor | itp_attach_armature | itp_civilian | itp_merchandise, 0x0, 30, weight(0.5) | abundance(100) | leg_armor(4), imodbits_cloth, [], all_kingdoms],
  ["onr_kyahan", "Kyahan Leg Wraps", [('ashigaru_suneate', 0)], itp_type_foot_armor | itp_attach_armature | itp_merchandise, 0x0, 95, weight(1) | abundance(100) | leg_armor(10), imodbits_cloth, [], all_kingdoms],
  ["onr_kegutsu", "Kegutsu Fur Boots", [('boot_samurai', 0)], itp_type_foot_armor | itp_attach_armature | itp_merchandise, 0x0, 280, weight(1.5) | abundance(100) | leg_armor(16), imodbits_cloth, [], all_kingdoms],
  ["onr_shino_suneate", "Shino Suneate Greaves A", [('suneate_a', 0)], itp_type_foot_armor | itp_attach_armature | itp_merchandise, 0x0, 520, weight(2.5) | abundance(100) | leg_armor(24), imodbits_armor, [], all_kingdoms],
  ["onr_shino_suneate_b", "Shino Suneate Greaves B", [('light_suneate', 0)], itp_type_foot_armor | itp_attach_armature | itp_merchandise, 0x0, 580, weight(2.5) | abundance(100) | leg_armor(25), imodbits_armor, [], all_kingdoms],
  ["onr_shino_suneate_c", "Shino Suneate Greaves C", [('suneate_c', 0)], itp_type_foot_armor | itp_attach_armature | itp_merchandise, 0x0, 620, weight(2.5) | abundance(100) | leg_armor(26), imodbits_armor, [], all_kingdoms],
  ["onr_shino_suneate_d", "Shino Suneate Greaves D", [('suneate_b', 0)], itp_type_foot_armor | itp_attach_armature | itp_merchandise, 0x0, 680, weight(2.5) | abundance(100) | leg_armor(27), imodbits_armor, [], all_kingdoms],

  # ----------------------------------------------------------------------------
  # 1.6 和式冷兵器 (Weapons)
  # ----------------------------------------------------------------------------
  ["gk_tachi_1", "Tachi", [("gekokujo_tachi_1",0),("gekokujo_tachi_1_scabbard",ixmesh_carry)], itp_type_two_handed_wpn|itp_merchandise|itp_two_handed|itp_primary, itc_bastardsword|itcf_carry_katana|itcf_show_holster_when_drawn, 679, weight(2.0)|difficulty(9)|spd_rtng(108) | weapon_length(99)|swing_damage(32 , cut) | thrust_damage(18 ,  pierce) | abundance(100), imodbits_sword_high, [], all_kingdoms],
  ["gk_tachi_2", "Tachi", [("gekokujo_tachi_2",0),("gekokujo_tachi_2_scabbard",ixmesh_carry)], itp_type_two_handed_wpn|itp_merchandise|itp_two_handed|itp_primary, itc_bastardsword|itcf_carry_katana|itcf_show_holster_when_drawn, 679, weight(2.0)|difficulty(9)|spd_rtng(108) | weapon_length(99)|swing_damage(32 , cut) | thrust_damage(18 ,  pierce) | abundance(100), imodbits_sword_high, [], all_kingdoms],
  ["gk_tachi_3", "Tachi", [("gekokujo_tachi_3",0),("gekokujo_tachi_3_scabbard",ixmesh_carry)], itp_type_two_handed_wpn|itp_merchandise|itp_two_handed|itp_primary|itp_secondary, itc_bastardsword|itcf_carry_katana|itcf_show_holster_when_drawn, 729, abundance(90)|weight(2.0)|difficulty(9)|spd_rtng(105) | weapon_length(89)|swing_damage(30 , cut) | thrust_damage(18 ,  pierce), imodbits_sword_high, [], all_kingdoms],
  ["gk_tachi_4", "Soshu Tachi", [("gekokujo_tachi_4",0),("gekokujo_tachi_4_scabbard",ixmesh_carry)], itp_type_two_handed_wpn|itp_merchandise|itp_two_handed|itp_primary|itp_secondary, itc_bastardsword|itcf_carry_katana|itcf_show_holster_when_drawn, 1458, abundance(70)|weight(2.0)|difficulty(0)|spd_rtng(105) | weapon_length(89)|swing_damage(30 , cut) | thrust_damage(18 ,  pierce), imodbits_sword_high, [], all_kingdoms],
  ["gk_tachi_5", "Yamato Tachi", [("gekokujo_tachi_5",0),("gekokujo_tachi_5_scabbard",ixmesh_carry)], itp_type_two_handed_wpn|itp_merchandise|itp_two_handed|itp_primary|itp_secondary, itc_bastardsword|itcf_carry_katana|itcf_show_holster_when_drawn, 1458, abundance(70)|weight(2.0)|difficulty(8)|spd_rtng(113) | weapon_length(89)|swing_damage(30 , cut) | thrust_damage(18 ,  pierce), imodbits_sword_high, [], all_kingdoms],
  ["gk_nodachi_1", "Nodachi", [("gekokujo_nodachi_1",0),("gekokujo_nodachi_1_scabbard",ixmesh_carry)], itp_type_two_handed_wpn|itp_merchandise|itp_two_handed|itp_primary, itc_nodachi|itcf_carry_sword_back|itcf_show_holster_when_drawn, 920, weight(3.5)|difficulty(11)|spd_rtng(92) | weapon_length(123)|swing_damage(38 , cut) | thrust_damage(0 ,  pierce) | abundance(100), imodbits_sword_2h, [], all_kingdoms],
  ["gk_nodachi_2", "Nodachi", [("gekokujo_nodachi_2",0),("gekokujo_nodachi_2_scabbard",ixmesh_carry)], itp_type_two_handed_wpn|itp_merchandise|itp_two_handed|itp_primary, itc_nodachi|itcf_carry_sword_back|itcf_show_holster_when_drawn, 920, weight(3.5)|difficulty(11)|spd_rtng(92) | weapon_length(123)|swing_damage(38 , cut) | thrust_damage(0 ,  pierce) | abundance(100), imodbits_sword_2h, [], all_kingdoms],
  ["gk_naginata_1", "Naginata", [("gekokujo_naginata_1",0)], itp_type_polearm|itp_merchandise| itp_primary|itp_two_handed|itp_penalty_with_shield|itp_wooden_parry, itcf_carry_spear|itc_guandao, 371, weight(3.75)|difficulty(12)|spd_rtng(80) | weapon_length(200)|swing_damage(43 , cut) | thrust_damage(19 ,  pierce) | abundance(100), imodbits_polearm, [], all_kingdoms],
  ["gk_naginata_2", "Naginata", [("gekokujo_naginata_2",0)], itp_type_polearm|itp_merchandise| itp_primary|itp_two_handed|itp_penalty_with_shield|itp_wooden_parry, itcf_carry_spear|itc_guandao, 750, weight(4)|difficulty(14)|spd_rtng(75) | weapon_length(215)|swing_damage(46 , cut) | thrust_damage(19 ,  pierce) | abundance(100), imodbits_polearm, [], all_kingdoms],
  ["gk_naginata_3", "Naginata", [("gekokujo_naginata_3",0)], itp_type_polearm|itp_merchandise| itp_primary|itp_two_handed|itp_penalty_with_shield|itp_wooden_parry, itcf_carry_spear|itc_guandao, 740, abundance(80)|weight(4)|difficulty(13)|spd_rtng(80) | weapon_length(176)|swing_damage(40 , cut) | thrust_damage(19 ,  pierce), imodbits_polearm_high, [], all_kingdoms],
  ["gk_naginata_4", "Soshu Naginata", [("gekokujo_naginata_4",0)], itp_type_polearm|itp_merchandise| itp_primary|itp_two_handed|itp_penalty_with_shield|itp_wooden_parry, itcf_carry_spear|itc_guandao, 1856, abundance(60)|weight(4)|difficulty(11)|spd_rtng(70) | weapon_length(232)|swing_damage(45 , cut) | thrust_damage(19 ,  pierce), imodbits_polearm_high, [], all_kingdoms],
  ["gk_yari_bamboo_1", "Bamboo Yari", [("gf_bamboo_yari",0)], itp_type_polearm|itp_offset_lance|itp_merchandise| itp_primary|itp_penalty_with_shield|itp_wooden_parry, itc_staff|itcf_carry_spear, 80, abundance(110)|weight(2.0)|difficulty(0)|spd_rtng(88) | weapon_length(170)|swing_damage(15 , blunt) | thrust_damage(20 ,  pierce), imodbits_polearm, [], all_kingdoms],
  ["gk_fukuro_yari_1", "Fukuro Yari Pike", [("gekokujo_fukuro_yari_1",0)], itp_cant_use_on_horseback|itp_type_polearm|itp_offset_lance|itp_merchandise|itp_primary|itp_penalty_with_shield|itp_wooden_parry, itc_staff|itcf_carry_spear, 275, weight(3.0)|difficulty(8)|spd_rtng(75)|weapon_length(275)|swing_damage(17,blunt)|thrust_damage(24, pierce) | abundance(100), imodbits_polearm, [], all_kingdoms],
  ["gk_fukuro_yari_2", "Fukuro Yari Pike", [("gekokujo_fukuro_yari_2",0)], itp_cant_use_on_horseback|itp_type_polearm|itp_offset_lance|itp_merchandise|itp_primary|itp_penalty_with_shield|itp_wooden_parry, itc_staff|itcf_carry_spear, 275, weight(3.0)|difficulty(8)|spd_rtng(75)|weapon_length(275)|swing_damage(17,blunt)|thrust_damage(24, pierce) | abundance(100), imodbits_polearm, [], all_kingdoms],
  ["gk_yumi_1", "Yumi", [("gekokujo_yumi_1",0),("gekokujo_yumi_1_carry",ixmesh_carry)], itp_type_bow |itp_merchandise|itp_primary|itp_two_handed, itcf_shoot_bow|itcf_carry_bow_back, 58, weight(1)|difficulty(0)|spd_rtng(97) | shoot_speed(55) | thrust_damage(16 ,  pierce  ) | abundance(100), imodbits_bow, [], all_kingdoms],
  ["gk_yumi_2", "War Yumi", [("gekokujo_yumi_2",0),("gekokujo_yumi_2_carry",ixmesh_carry)], itp_type_bow|itp_merchandise|itp_primary|itp_two_handed, itcf_shoot_bow|itcf_carry_bow_back, 728, weight(1.5)|difficulty(3)|spd_rtng(84) | shoot_speed(59) | thrust_damage(23 ,pierce) | abundance(100), imodbits_bow, [], all_kingdoms],
  ["gk_yumi_3", "Simple Yumi", [("gekokujo_yumi_3",0),("gekokujo_yumi_3_carry",ixmesh_carry)], itp_type_bow|itp_merchandise|itp_primary|itp_two_handed, itcf_shoot_bow|itcf_carry_bow_back, 326, weight(1)|difficulty(1)|spd_rtng(94) | shoot_speed(55) | thrust_damage(19 ,pierce) | abundance(100), imodbits_bow, [], all_kingdoms],
  ["gk_yumi_4", "Short Yumi", [("gekokujo_yumi_4",0),("gekokujo_yumi_4_carry",ixmesh_carry)], itp_type_bow|itp_merchandise|itp_primary|itp_two_handed, itcf_shoot_bow|itcf_carry_bow_back, 460, weight(1.25)|difficulty(2)|spd_rtng(90) | shoot_speed(56) | thrust_damage(21 ,pierce) | abundance(100), imodbits_bow, [], all_kingdoms],
  ["gk_arrows_1", "Target Arrows", [("gf_arrow_1",0),("gf_arrow_1_flying",ixmesh_flying_ammo),("gf_quiver_1", ixmesh_carry)], itp_type_arrows|itp_merchandise|itp_default_ammo, itcf_carry_quiver_back_right, 72, weight(3)|abundance(160)|weapon_length(95)|thrust_damage(1,pierce)|max_ammo(30), imodbits_missile, [], all_kingdoms],
  ["gk_arrows_2", "Arrows", [("gf_arrow_2",0),("gf_arrow_2_flying",ixmesh_flying_ammo),("gf_quiver_2", ixmesh_carry)], itp_type_arrows|itp_merchandise, itcf_carry_quiver_back_right, 124, weight(3)|abundance(70)|weapon_length(95)|thrust_damage(2,pierce)|max_ammo(30), imodbits_missile, [], all_kingdoms],

  # ----------------------------------------------------------------------------
  # 1.7 下克上阵笠与町人和服 (Hats & Clothes)
  # ----------------------------------------------------------------------------
  ["gk_jingasa_1", "Jingasa", [("gekokujo_jingasa_1",0)], itp_merchandise|itp_type_head_armor, 0, 176, weight(1.75)|abundance(100)|head_armor(21)|body_armor(0)|leg_armor(0)|difficulty(0), imodbits_armor, [], all_kingdoms],
  ["gk_jingasa_2", "Jingasa", [("gekokujo_jingasa_2",0)], itp_merchandise|itp_type_head_armor, 0, 176, weight(1.75)|abundance(100)|head_armor(21)|body_armor(0)|leg_armor(0)|difficulty(0), imodbits_armor, [], all_kingdoms],
  ["gk_jingasa_3", "Jingasa", [("gekokujo_jingasa_3",0)], itp_merchandise|itp_type_head_armor, 0, 176, weight(1.75)|abundance(100)|head_armor(21)|body_armor(0)|leg_armor(0)|difficulty(0), imodbits_armor, [], all_kingdoms],
  ["gk_sugegasa_1", "Sugegasa", [("gekokujo_sugegasa",0)], itp_merchandise|itp_type_head_armor, 0, 9, weight(1)|abundance(100)|head_armor(3)|body_armor(0)|leg_armor(0)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_1_1", "Men's Clothes", [("gekokujo_kimono_1_1",0)], itp_merchandise| itp_type_body_armor |itp_civilian |itp_covers_legs, 0, 6, weight(1)|abundance(100)|head_armor(0)|body_armor(6)|leg_armor(1)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_1_2", "Men's Clothes", [("gekokujo_kimono_1_2",0)], itp_merchandise| itp_type_body_armor |itp_civilian |itp_covers_legs, 0, 6, weight(1)|abundance(100)|head_armor(0)|body_armor(6)|leg_armor(1)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_1_3", "Men's Clothes", [("gekokujo_kimono_1_3",0)], itp_merchandise| itp_type_body_armor |itp_civilian |itp_covers_legs, 0, 6, weight(1)|abundance(100)|head_armor(0)|body_armor(6)|leg_armor(1)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_2_1", "Field Clothes", [("gekokujo_kimono_2_1",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs |itp_civilian, 0, 20, weight(1)|abundance(100)|head_armor(0)|body_armor(10)|leg_armor(2)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_2_2", "Field Clothes", [("gekokujo_kimono_2_2",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs |itp_civilian, 0, 20, weight(1)|abundance(100)|head_armor(0)|body_armor(10)|leg_armor(2)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_2_3", "Field Clothes", [("gekokujo_kimono_2_3",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs |itp_civilian, 0, 20, weight(1)|abundance(100)|head_armor(0)|body_armor(10)|leg_armor(2)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_2_monk", "Monk's Clothes", [("gekokujo_kimono_2_monk",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs |itp_civilian, 0, 20, weight(1)|abundance(100)|head_armor(0)|body_armor(10)|leg_armor(2)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_3_1", "Women's Clothes", [("gekokujo_kimono_3_1",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs |itp_civilian, 0, 49, weight(1)|abundance(100)|head_armor(0)|body_armor(8)|leg_armor(4)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_3_2", "Women's Clothes", [("gekokujo_kimono_3_2",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs |itp_civilian, 0, 49, weight(1)|abundance(100)|head_armor(0)|body_armor(8)|leg_armor(4)|difficulty(0), imodbits_cloth, [], all_kingdoms],
  ["gk_kimono_3_3", "Women's Clothes", [("gekokujo_kimono_3_3",0)], itp_merchandise| itp_type_body_armor  |itp_covers_legs |itp_civilian, 0, 49, weight(1)|abundance(100)|head_armor(0)|body_armor(8)|leg_armor(4)|difficulty(0), imodbits_cloth, [], all_kingdoms],
]
