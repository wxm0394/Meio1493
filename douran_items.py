# -*- coding: utf-8 -*-
# Kantou Douran 1.0 Items Import (215 items)
from header_common import *
from header_items import *
from header_operations import *
from header_triggers import *
from ID_factions import *

imodbit_timid = 0
imodbits_none = 0
imodbits_horse_basic = imodbit_swaybacked|imodbit_lame|imodbit_spirited|imodbit_heavy|imodbit_stubborn|imodbit_timid
imodbits_cloth  = imodbit_tattered | imodbit_ragged | imodbit_sturdy | imodbit_thick | imodbit_hardened
imodbits_armor  = imodbit_rusty | imodbit_battered | imodbit_crude | imodbit_thick | imodbit_reinforced |imodbit_lordly
imodbits_plate  = imodbit_cracked | imodbit_rusty | imodbit_battered | imodbit_crude | imodbit_thick | imodbit_reinforced |imodbit_lordly
imodbits_polearm = imodbit_cracked | imodbit_bent | imodbit_balanced
imodbits_shield  = imodbit_cracked | imodbit_battered |imodbit_thick | imodbit_reinforced
imodbits_sword   = imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered
imodbits_sword_high   = imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered|imodbit_masterwork
imodbits_axe   = imodbit_rusty | imodbit_chipped | imodbit_heavy
imodbits_mace   = imodbit_rusty | imodbit_chipped | imodbit_heavy
imodbits_pick   = imodbit_rusty | imodbit_chipped | imodbit_balanced | imodbit_heavy
imodbits_bow = imodbit_cracked | imodbit_bent | imodbit_strong |imodbit_masterwork
imodbits_crossbow = imodbit_cracked | imodbit_bent | imodbit_masterwork
imodbits_missile   = imodbit_bent | imodbit_large_bag
imodbits_thrown   = imodbit_bent | imodbit_heavy| imodbit_balanced| imodbit_large_bag
imodbits_thrown_minus_heavy = imodbit_bent | imodbit_balanced| imodbit_large_bag
imodbits_horse_good = imodbit_spirited|imodbit_heavy
imodbits_good   = imodbit_sturdy | imodbit_thick | imodbit_hardened | imodbit_reinforced
imodbits_bad    = imodbit_rusty | imodbit_chipped | imodbit_tattered | imodbit_ragged | imodbit_cracked | imodbit_bent

missile_distance_trigger = []

douran_items = [
[
 "dou_tawara1", "dou_tawara1", [("dou_tawara1", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 1600, weight(56)
  |abundance(260)| food_quality(50)| max_ammo(54), imodbits_none #
],
[
 "dou_daikon1", "dou_daikon1", [("dou_daikon1", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 400, weight(28.0)
  |abundance(360)| food_quality(10)| max_ammo(51), imodbits_none #
],
[
 "dou_sake", "dou_sake", [("dou_hyoutan", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 10500, weight(56)
  |abundance(120)| food_quality(60)| max_ammo(59), imodbits_none #
],
[
 "dou_misoshiru", "dou_misoshiru", [("dou_misoshiru", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 880, weight(56.0)
  |abundance(140)| food_quality(30)| max_ammo(56), imodbits_none #
],
[
 "dou_nigirimeshi", "dou_nigirimeshi", [("dou_nigirimeshi", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 1440, weight(56.0)
  |abundance(160)| food_quality(30)| max_ammo(57), imodbits_none #
],
[
 "dou_umeboshi", "dou_umeboshi", [("dou_umeboshi", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 800, weight(15.0)
  |abundance(120)| food_quality(30)| max_ammo(52), imodbits_none #
],
[
 "dou_miso", "dou_miso", [("dou_miso", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 3200, weight(56.0)
  |abundance(120)| food_quality(40)| max_ammo(60), imodbits_none #
],
[
 "dou_wakame", "dou_wakame", [("dou_wakame", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 240, weight(12)
  |abundance(210)| food_quality(10)| max_ammo(53), imodbits_none #
],
[
 "dou_hoshiii", "dou_hoshiii", [("dou_hoshiii", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 800, weight(56.0)
  |abundance(160)| food_quality(15)| max_ammo(58), imodbits_none #
],
[
 "dou_mikan", "dou_mikan", [("dou_mikan", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 8000, weight(56.0)
  |abundance(70)| food_quality(50)| max_ammo(58), imodbits_none #
],
[
 "dou_satou", "dou_satou", [("dou_satou", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 60000, weight(56.0)
  |abundance(60)| food_quality(60)| max_ammo(59), imodbits_none #
],
[
 "dou_take_gohan", "dou_take_gohan", [("dou_take_gohan", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 880, weight(56.0)
  |abundance(80)| food_quality(30)| max_ammo(51), imodbits_none #
],
[
 "dou_takenoko", "dou_takenoko", [("dou_takenoko", 0)], 
  itp_merchandise| itp_type_goods| itp_consumable| itp_food, 0, 320, weight(30.0)
  |abundance(60)| food_quality(30)| max_ammo(47), imodbits_none #
],
[
 "dou_zaimoku1", "dou_zaimoku1", [("dou_zaimoku1", 0)], itp_merchandise| itp_type_goods, 0, 600, weight(56)
 | abundance(70), imodbits_none
],
[
 "dou_zaimoku2", "dou_zaimoku2", [("dou_kashi", 0)], itp_merchandise| itp_type_goods, 0, 960, weight(56)
 | abundance(90), imodbits_none
],
[
 "dou_takezai1", "dou_takezai1", [("dou_takezai1", 0)], itp_merchandise|itp_type_goods, 0, 380, weight(56.0)
 | abundance(90), imodbits_none
],
[
 "dou_takezaiku1", "dou_takezaiku1", [("dou_takezaiku1", 0)], itp_merchandise|itp_type_goods, 0, 7900, weight(53.0)
 | abundance(90), imodbits_none
],
[
 "dou_kyara", "dou_kyara", [("dou_kyara", 0)],  itp_type_goods, 0, 13000, weight(0.6)
 | abundance(100), imodbits_none
],
[
 "dou_kinu", "dou_kinu", [("dou_kinu", 0)],  itp_merchandise|itp_type_goods, 0, 11000, weight(10.0)
 | abundance(60), imodbits_none
],
[
 "dou_bagu", "dou_bagu", [("dou_bagu", 0)],  itp_merchandise|itp_type_goods, 0, 1500, weight(12.0)
 | abundance(30), imodbits_none
],
[
 "dou_mimizu1", "dou_mimizu1", [("dou_mimizu1", 0)], itp_type_goods, 0, 1, weight(0.01)
 | abundance(1), imodbits_none
],
[
 "dou_sansuiga", "dou_sansuiga", [("dou_sansuiga", 0)],  itp_merchandise|itp_type_book, 0, 10000, weight(1.0)
 | abundance(100), imodbits_none
],
[
 "dou_busu", "dou_busu", [("dou_busu", 0)],  itp_type_goods, 0, 800, weight(0.5)
 | abundance(1), imodbits_none
],
[
 "dou_uma_practice","dou_uma_practice", [("saddle_horse",0)], 
  itp_type_horse, 0, 500, abundance(29)
  | hit_points(71)| body_armor(20)| horse_speed(25)| horse_maneuver(49)| horse_charge(18)| horse_scale(80), 
  imodbits_horse_basic
],
[
 "dou_uma100","dou_uma100", [("sumpter_horse",0)], 
  itp_merchandise| itp_type_horse, 0, 500, abundance(29)
  | hit_points(62)| body_armor(19)| difficulty(1)| horse_speed(24)| horse_maneuver(51)| horse_charge(15)| horse_scale(76), 
  imodbits_horse_basic
],
[
 "dou_uma100_bagu","dou_uma100_bagu", [("sumpter_horse",0)], 
  itp_type_horse, 0, 2000, abundance(6)
  | hit_points(62)| body_armor(23)| difficulty(1)| horse_speed(23)| horse_maneuver(51)| horse_charge(17)| horse_scale(76), 
  imodbits_horse_basic
],
[
 "dou_uma105","dou_uma105", [("steppe_horse",0)], 
  itp_merchandise| itp_type_horse, 0, 650, abundance(27)
  | hit_points(67)| body_armor(19)| difficulty(1)| horse_speed(24)| horse_maneuver(50)| horse_charge(16)| horse_scale(78), 
  imodbits_horse_basic,[], [fac_kingdom_2, fac_kingdom_3]
],
[
 "dou_uma105_bagu","dou_uma105_bagu", [("steppe_horse",0)], 
  itp_type_horse, 0, 2150, abundance(6)
  | hit_points(67)| body_armor(23)| difficulty(1)| horse_speed(23)| horse_maneuver(50)| horse_charge(18)| horse_scale(78), 
  imodbits_horse_basic
],
[
 "dou_uma110","dou_uma110", [("saddle_horse",0),("horse_c",imodbits_horse_good)], 
 itp_merchandise| itp_type_horse, 0, 845, abundance(25)
  | hit_points(71)| body_armor(20)| difficulty(2)| horse_speed(25)| horse_maneuver(49)| horse_charge(18)| horse_scale(80), 
 imodbits_horse_basic
],
[
 "dou_uma110_bagu","dou_uma110_bagu", [("saddle_horse",0),("horse_c",imodbits_horse_good)],
  itp_type_horse, 0, 2345, abundance(5)
  | hit_points(71)| body_armor(24)| difficulty(2)| horse_speed(24)| horse_maneuver(49)| horse_charge(20)| horse_scale(80), 
  imodbits_horse_basic
],
[
 "dou_uma115","dou_uma115", [("arabian_horse_a",0)], 
  itp_merchandise| itp_type_horse, 0, 1100, abundance(23)
  | hit_points(76)| body_armor(20)| difficulty(2)| horse_speed(26)| horse_maneuver(48)| horse_charge(20)| horse_scale(82), 
  imodbits_horse_basic|imodbit_champion, [], [fac_kingdom_3, fac_kingdom_6]
],
[
 "dou_uma115_bagu","dou_uma115_bagu", [("charger_new",0)], 
  itp_merchandise| itp_type_horse, 0, 2600, abundance(5)
  | hit_points(76)| body_armor(24)| difficulty(2)| horse_speed(25)| horse_maneuver(48)| horse_charge(22)| horse_scale(82), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_3, fac_kingdom_6]
],
[
 "dou_uma120","dou_uma120", [("hunting_horse",0)], 
  itp_merchandise| itp_type_horse, 0, 1430,abundance(21)
   | hit_points(80)| body_armor(21)| difficulty(3)| horse_speed(26)| horse_maneuver(47)| horse_charge(21)| horse_scale(84), 
  imodbits_horse_basic| imodbit_champion
],
[
 "dou_uma120_bagu","dou_uma120_bagu", [("charger_new",0)], 
  itp_merchandise| itp_type_horse, 0, 2930, abundance(4)
  | hit_points(80)| body_armor(25)| difficulty(3)| horse_speed(25)| horse_maneuver(47)| horse_charge(23)| horse_scale(84), 
  imodbits_horse_basic| imodbit_champion
],
[
 "dou_uma125","dou_uma125", [("dou_uma_tsukige",0)], 
  itp_merchandise| itp_type_horse, 0, 1860, abundance(27)
  | hit_points(85)| body_armor(21)| difficulty(3)| horse_speed(27)| horse_maneuver(46)| horse_charge(23)| horse_scale(86), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_6]
],
[
 "dou_uma125_bagu","dou_uma125_bagu", [("charger_new",0)], 
  itp_merchandise| itp_type_horse, 0, 3360, abundance(5)
  | hit_points(85)| body_armor(25)| difficulty(3)| horse_speed(26)| horse_maneuver(46)| horse_charge(25)| horse_scale(86), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_6]
],
[
 "dou_uma130","dou_uma130", [("courser",0),("courser",imodbits_horse_good)], 
  itp_merchandise| itp_type_horse, 0, 2400, abundance(23)
  | hit_points(89)| body_armor(22)| difficulty(4)| horse_speed(28)| horse_maneuver(45)| horse_charge(25)| horse_scale(88), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_1,fac_kingdom_3] #sell only uesugi, takeda
],
[
 "dou_uma130_bagu","dou_uma130_bagu", [("charger_new",0)], 
  itp_merchandise| itp_type_horse, 0, 3900, abundance(5)
  | hit_points(89)| body_armor(26)| difficulty(4)| horse_speed(27)| horse_maneuver(45)| horse_charge(27)| horse_scale(88), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_1,fac_kingdom_3] #sell only uesugi, takeda
],
[
 "dou_uma135","dou_uma135", [("arabian_horse_b",0)], 
  itp_merchandise| itp_type_horse, 0, 3140, abundance(24)
  | hit_points(94)| body_armor(22)| difficulty(4)| horse_speed(28)| horse_maneuver(44)| horse_charge(26)| horse_scale(90), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_2] #sell only houjou
],
[
 "dou_uma135_bagu","dou_uma135_bagu", [("charger_new",0)], 
  itp_merchandise|itp_type_horse, 0, 4640, abundance(5)
  | hit_points(94)| body_armor(26)| difficulty(4)| horse_speed(27)| horse_maneuver(44)| horse_charge(28)| horse_scale(90), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_2] #sell only houjou
],
[
 "dou_uma140","dou_uma140", [("saddle_horse",0)], 
  itp_merchandise| itp_type_horse, 0, 4080, abundance(22)
  | hit_points(98)| body_armor(23)| difficulty(5)| horse_speed(29)| horse_maneuver(43)| horse_charge(28)| horse_scale(92), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_1] #sell only takeda
],
[
 "dou_uma140_bagu","dou_uma140_bagu", [("charger_new",0)], 
  itp_merchandise|itp_type_horse, 0, 5580, abundance(4)
  | hit_points(98)| body_armor(27)| difficulty(5)| horse_speed(28)| horse_maneuver(43)| horse_charge(30)| horse_scale(92), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_1] #sell only takeda
],
[
 "dou_uma145","dou_uma145", [("dou_uma1",0)], 
  itp_merchandise| itp_type_horse, 0, 5300, abundance(20)
  | hit_points(103)| body_armor(23)| difficulty(5)| horse_speed(30)| horse_maneuver(42)| horse_charge(30)| horse_scale(94), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_6] #sell only satake
],
[
 "dou_uma145_bagu","dou_uma145_bagu", [("charger_new",0)], 
  itp_merchandise| itp_type_horse, 0, 6890, abundance(4)
  | hit_points(103)| body_armor(27)| difficulty(5)| horse_speed(29)| horse_maneuver(42)| horse_charge(32)| horse_scale(94), 
  imodbits_horse_basic| imodbit_champion, [], [fac_kingdom_6] #sell only satake
],
[
 "dou_dangan","dou_dangan", [("dou_dangan",0),("dou_dangan",ixmesh_flying_ammo),("dou_douran", ixmesh_carry)], 
 itp_type_bullets|itp_merchandise|itp_can_penetrate_shield|itp_default_ammo,
 itcf_carry_quiver_back_right, 10000, weight(0.7)
 |abundance(21)|weapon_length(3)|thrust_damage(1,pierce)|max_ammo(6),imodbits_missile,missile_distance_trigger
],
[
 "dou_dokuya", "dou_dokuya", [("arrow", 0), ("flying_arrow", ixmesh_flying_ammo), ("quiver", ixmesh_carry)],
 itp_type_arrows| itp_default_ammo, 
 itcf_carry_quiver_back, 6000, weight(0.65)
 | abundance(13)| weapon_length(95)| thrust_damage(20, blunt)| max_ammo(5), imodbits_missile, missile_distance_trigger
],
[
 "dou_fire_arrows","dou_fire_arrows", [("dou_arrow_karimata",0),("dou_arrow_karimata_fly",ixmesh_flying_ammo),("dou_utsubo", ixmesh_carry)], 
 itp_type_arrows|itp_merchandise|itp_default_ammo, 
 itcf_carry_quiver_back, 1200, weight(1.40) #50g * 20 + 400g
 |abundance(12)|weapon_length(95)|thrust_damage(3,cut)|max_ammo(20), imodbits_missile,
 [
  #(ti_on_init_item, 
  # [
  #  (get_global_cloud_amount, ":cloud"),
  #  (try_begin),
  #   (le, ":cloud", 50),
  #   (set_position_delta,0,0,0),
  #   (particle_system_add_new, "psys_torch_fire"),
  #   (set_current_color,150, 130, 70),
   #  (add_point_light, 10, 30),
  # ]),
   (ti_on_missile_hit,
   [
    (store_trigger_param_1, ":agent"),
    (call_script,"script_cf_fire_script", ":agent", 1),
   ])
 ], [ fac_kingdom_5, fac_kingdom_6, fac_kingdom_8 ] #sell only yuuki, satake, utsunomiya, chiba
],
[
 "dou_tekkou1","dou_tekkou1", [("dou_tekkou1L",0)], 
  itp_merchandise| itp_type_hand_armor, 0, 300, weight(0.25)
  |abundance(22)| body_armor(2) |difficulty(5), imodbits_armor
],
[
 "dou_tekkou2","dou_tekkou2", [("dou_tekkou2L",0)], 
  itp_merchandise| itp_type_hand_armor, 0, 450, weight(0.3)
  |abundance(12)| body_armor(3) |difficulty(5), imodbits_armor
],
[
 "dou_tekkou3","dou_tekkou3", [("dou_tekkou3L",0)],
 itp_merchandise| itp_type_hand_armor, 0, 600, weight(0.35)
 |abundance(5)| body_armor(4)| difficulty(9), imodbits_armor
],
[
 "dou_tekkou4","dou_tekkou4", [("dou_tekkou4L",0)],
 itp_merchandise| itp_type_hand_armor, 0, 750, weight(0.35)
 |abundance(4)| body_armor(5)| difficulty(12), imodbits_armor
],
[
 "dou_waraji1", "dou_waraji1", [("dou_waraji1",0)],
 itp_merchandise| itp_type_foot_armor| itp_civilian| itp_attach_armature, 0, 10, weight(0.1)
 |abundance(92)| head_armor(0)| body_armor(0)| leg_armor(1)| difficulty(5) ,imodbits_cloth 
],
[
 "dou_haori1", "dou_haori1", [("dou_haori1",0)],
 itp_merchandise| itp_type_foot_armor| itp_civilian| itp_attach_armature, 0, 400, weight(0.5)
 |abundance(49)| head_armor(0)| body_armor(2)| leg_armor(4)| difficulty(5) ,imodbits_cloth 
],
[
 "dou_haori2", "dou_haori2", [("dou_haori2",0)],
 itp_merchandise| itp_type_foot_armor| itp_civilian| itp_attach_armature, 0, 300, weight(0.45)
 |abundance(64)| head_armor(0)| body_armor(2)| leg_armor(1)| difficulty(5) ,imodbits_cloth 
],
[
 "dou_huku4", "dou_huku4", [("dou_huku4",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 1500, weight(1)
 |abundance(62)| head_armor(0)| body_armor(5)| leg_armor(2)| difficulty(5), imodbits_cloth
],
[
 "dou_kinagashi1", "dou_kinagashi1", [("Kinagashi1",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 4000, weight(1)
 |abundance(52)| head_armor(0)| body_armor(5)| leg_armor(3)| difficulty(5), imodbits_cloth
],
[
 "dou_huku1", "dou_huku1", [("Huku1",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 1500, weight(1)
 |abundance(62)| head_armor(0)| body_armor(5)| leg_armor(2)| difficulty(5), imodbits_cloth
],
[
 "dou_ikki_huku1", "dou_ikki_huku1", [("dou_ikki_huku1",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 1800, weight(20)
 |abundance(35)| head_armor(0)| body_armor(6)| leg_armor(2)| difficulty(11), imodbits_cloth
],
[
 "dou_huku2", "dou_huku2", [("Huku2",0)], 
 itp_type_body_armor| itp_merchandise| itp_covers_legs| itp_civilian, 0, 1500, weight(1)
 |abundance(62)| head_armor(0)| body_armor(5)| leg_armor(3)| difficulty(5), imodbits_cloth
],
[
 "dou_huku1_plate", "dou_huku1_plate", [("Huku1",0)], 
 itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 1900, weight(3.3)
 |abundance(35)| head_armor(0)| body_armor(20)| leg_armor(5)| difficulty(6), imodbits_armor
],
[
 "dou_sarashi", "dou_sarashi", [("Douran_Sarashi1",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 2300, weight(2.5)
 |abundance(38)| head_armor(0)| body_armor(8)| leg_armor(13)| difficulty(5), imodbits_armor 
],
[
 "dou_kote", "dou_kote", [("dou_kote",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 1900, weight(2.75)
 |abundance(38)| head_armor(0)| body_armor(14)| leg_armor(4)| difficulty(5), imodbits_armor 
],
[
 "dou_gusoku1", "dou_gusoku1", [("dou_gusoku1",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 2500, weight(3.5)
 |abundance(38)| head_armor(0)| body_armor(23)| leg_armor(1)| difficulty(6), imodbits_armor 
],
[
 "dou_yabako1", "dou_yabako1", [("dou_yabako1",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 4400, weight(9.5)
 | abundance(29)|head_armor(0)|body_armor(21)|leg_armor(5)|difficulty(6) ,imodbits_armor
],
[
 "dou_yabako2", "dou_yabako2", [("dou_yabako2",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 4400, weight(9.5)
 | abundance(29)| head_armor(0)| body_armor(21)| leg_armor(5)|difficulty(6), imodbits_armor
],
[
 "dou_haramaki1", "dou_haramaki1", [("dou_haramaki1",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 5200, weight(4.5)
 | abundance(36)| head_armor(0)| body_armor(26)| leg_armor(5)| difficulty(6), imodbits_armor 
],
[
 "tableau_haramaki_ashi", "tableau_haramaki_ashi", [("tableau_haramaki_ashi",0)], 
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 5200, weight(4.5)
 | abundance(36)| head_armor(0)| body_armor(26)| leg_armor(5)| difficulty(6), imodbits_armor, 
 [
  (ti_on_init_item, 
   [
    (store_trigger_param_1, ":agent_no"),
    (store_trigger_param_2, ":troop_no"),
    (call_script, "script_shield_item_set_banner", "tableau_haramaki_ashi", ":agent_no", ":troop_no")
   ]
  )
 ]
],
[
 "tableau_doumaru_ashi", "tableau_doumaru_ashi", [("tableau_doumaru_ashi",0)],  
 itp_merchandise| itp_civilian| itp_type_body_armor| itp_covers_legs, 0, 6300, weight(5.5)
 | abundance(33)| head_armor(0)| body_armor(28)| leg_armor(7)| difficulty(7), imodbits_armor, 
 [
  (ti_on_init_item, 
   [
    (store_trigger_param_1, ":agent_no"),
    (store_trigger_param_2, ":troop_no"),
    (call_script, "script_shield_item_set_banner", "tableau_doumaru_ashi", ":agent_no", ":troop_no")
   ]
  )
 ]
],
[
 "dou_doumaru_sdn1", "dou_doumaru_sdn1", [("dou_doumaru_sdn1",0)],
 itp_merchandise| itp_type_body_armor| itp_covers_legs, 0, 27000, weight(14.7)
 | abundance(14)| head_armor(0)| body_armor(45)| leg_armor(13)| difficulty(10), imodbits_armor
],
[
 "dou_doumaru_horo_shiro", "dou_doumaru_horo_shiro", [("dou_doumaru_horo_shiro",0)], 
 itp_merchandise| itp_type_body_armor| itp_covers_legs, 0, 30000, weight(15.3)
 | abundance(9)| head_armor(0)| body_armor(46)| leg_armor(13)| difficulty(12), imodbits_armor
],
[
 "dou_doumaru_horo_ao", "dou_doumaru_horo_ao", [("dou_doumaru_horo_ao",0)], 
 itp_merchandise| itp_type_body_armor| itp_covers_legs, 0, 30000, weight(15.3)
 | abundance(9)| head_armor(0)| body_armor(46)| leg_armor(13)| difficulty(12), imodbits_armor
],
[
 "dou_doumaru_horo_aka", "dou_doumaru_horo_aka", [("dou_doumaru_horo_aka",0)], 
 itp_merchandise| itp_type_body_armor| itp_covers_legs, 0, 30000, weight(15.3)
 | abundance(9)| head_armor(0)| body_armor(46)| leg_armor(13)| difficulty(12), imodbits_armor
],
[
 "dou_doumaru_horo_kuro", "dou_doumaru_horo_kuro", [("dou_doumaru_horo_kuro",0)], 
 itp_merchandise| itp_type_body_armor| itp_covers_legs, 0, 30000, weight(15.3)
 | abundance(9)| head_armor(0)| body_armor(46)| leg_armor(13)| difficulty(12), imodbits_armor
],
[
 "dou_doumaru1", "dou_doumaru1", [("dou_doumaru1",0)],
 itp_merchandise| itp_type_body_armor| itp_covers_legs, 0, 29500, weight(15.0)
 | abundance(11)| head_armor(0)| body_armor(46)| leg_armor(13)| difficulty(12), imodbits_armor
],
[
 "dou_doumaru2", "dou_doumaru2", [("dou_doumaru2",0)],
 itp_merchandise| itp_type_body_armor| itp_covers_legs, 0, 29500, weight(15.0)
 | abundance(11)| head_armor(0)| body_armor(46)| leg_armor(13)| difficulty(12), imodbits_armor
],
[
 "dou_doumaru3", "dou_doumaru3", [("dou_doumaru3",0)],
 itp_merchandise| itp_type_body_armor| itp_covers_legs, 0, 29500, weight(15.0)
 | abundance(11)| head_armor(0)| body_armor(46)| leg_armor(13)| difficulty(12), imodbits_armor
],
[
 "dou_hachimaki", "Dou_Hachimaki", [("Hachimaki1",0)], 
  itp_merchandise| itp_type_head_armor| itp_doesnt_cover_hair ,0, 40, weight(0.2)
  |abundance(52)| head_armor(1)| body_armor(0)| leg_armor(0)| difficulty(5) ,imodbits_cloth 
],
[
 "dou_hanakanzashi", "dou_hanakanzashi", [("dou_hanakanzashi",0)], 
 itp_merchandise| itp_type_head_armor|itp_doesnt_cover_hair| itp_civilian, 0, 30, weight(0.2)
 |abundance(41)| head_armor(1)| body_armor(0)| leg_armor(0)| difficulty(5), imodbits_cloth 
],
[
 "dou_kasa1", "dou_kasa1", [("dou_kasa1",0)], 
 itp_merchandise| itp_type_head_armor|itp_doesnt_cover_hair| itp_civilian, 0, 10, weight(0.4)
 |abundance(72)| head_armor(4)| body_armor(0)| leg_armor(0)| difficulty(5), imodbits_cloth 
],
[
 "dou_warazukin1", "dou_warazukin1", [("dou_warazukin1",0)], 
 itp_merchandise| itp_type_head_armor| itp_civilian, 0, 15, weight(0.2)
 |abundance(72)| head_armor(2)| body_armor(0)| leg_armor(0)| difficulty(5) ,imodbits_cloth 
],
[
 "dou_tenugui1", "dou_tenugui1", [("dou_tenugui1",0)], 
 itp_merchandise| itp_type_head_armor| itp_civilian, 0, 80 , weight(0.2)
 |abundance(80)| head_armor(2)| body_armor(0)| leg_armor(0)| difficulty(5) ,imodbits_cloth 
],
[
 "dou_tenugui2", "dou_tenugui2", [("dou_tenugui2",0)], 
 itp_merchandise| itp_type_head_armor| itp_doesnt_cover_hair| itp_covers_beard| itp_civilian, 0, 40 , weight(0.1)
 |abundance(52)| head_armor(1)| body_armor(0)| leg_armor(0)| difficulty(5) ,imodbits_cloth
],
[
 "dou_zoumen", "dou_zoumen", [("dou_zoumen",0)], 
 itp_type_head_armor| itp_civilian| itp_covers_beard , 0, 500, weight(0.35)
 | abundance(31)| head_armor(4)| body_armor(0)| leg_armor(0)| difficulty(5), imodbits_cloth
],
[
 "dou_dozokumen1", "dou_dozokumen1", [("dou_dozokumen1",0)], 
 itp_type_head_armor| itp_merchandise| itp_doesnt_cover_hair| itp_covers_beard, 0, 100, weight(0.4)
 | abundance(37)| head_armor(8)| body_armor(0)| leg_armor(0)| difficulty(5), imodbits_plate 
],
[
 "dou_hatuburi", "Dou_Hatuburi", [("Hantuburi1",0)], 
 itp_merchandise| itp_type_head_armor| itp_doesnt_cover_hair, 0, 260 , weight(0.35)
 | abundance(34)| head_armor(12)| body_armor(0)| leg_armor(0)| difficulty(5), imodbits_plate 
],
[
 "dou_hatuburi2", "Dou_Hatuburi2", [("Hantuburi2",0)], 
 itp_merchandise| itp_type_head_armor, 0, 460, weight(0.65)
 | abundance(32)| head_armor(15)| body_armor(0)| leg_armor(0)| difficulty(5), imodbits_plate 
],
[
 "dou_kabuto_ranmaru", "dou_kabuto_ranmaru", [("dou_kabuto_ranmaru",0)],
 itp_type_head_armor| itp_merchandise| itp_fit_to_head, 0, 4342, weight(3.13)
 |abundance(7)| head_armor(35)| body_armor(0)| leg_armor(0)| difficulty(11), imodbits_plate
],
[
 "dou_kabuto_tentsuki1", "dou_kabuto_tentsuki1", [("dou_kabuto_tentsuki1",0)], 
 itp_type_head_armor| itp_merchandise| itp_fit_to_head, 0, 4342, weight(3.13)
 | abundance(7)| head_armor(35)| body_armor(0)| leg_armor(0)| difficulty(11), imodbits_plate
],
[
 "dou_kabuto_shida", "dou_kabuto_shida", [("dou_kabuto_shida",0)], 
 itp_type_head_armor| itp_merchandise| itp_fit_to_head, 0, 4342, weight(3.13)
 | abundance(7)| head_armor(35)| body_armor(0)| leg_armor(0)| difficulty(11), imodbits_plate
],
[
 "dou_nata1", "dou_nata1", [("dou_nata1",0), ("dou_nata1_saya", ixmesh_carry)], 
 itp_type_one_handed_wpn| itp_merchandise| itp_primary| itp_secondary| itp_bonus_against_shield| itp_wooden_parry, 
 itc_scimitar| itcf_carry_sword_left_hip| itcf_show_holster_when_drawn, 8, weight(0.7)
 |abundance(92)| difficulty(3)| spd_rtng(102)| weapon_length(61)| swing_damage(23 , cut)| thrust_damage(0 ,  pierce), 
 imodbits_sword_high
],
[
 "dou_nata1_throw", "dou_nata1_throw", [("dou_nata1",0), ("dou_nata1_saya", ixmesh_carry)],
  itp_type_thrown| itp_primary| itp_next_item_as_melee| itp_merchandise, 
  itcf_throw_knife, 8, weight(0.7)
  | abundance(9)| difficulty(0)| spd_rtng(102)| weapon_length(11)| thrust_damage(11, cut)| max_ammo(1)| accuracy(99)
  | shoot_speed(19),
  imodbits_sword_high, missile_distance_trigger
],
[
 "dou_nata1_melee", "dou_nata1_melee", [("dou_nata1",0), ("dou_nata1_saya", ixmesh_carry)], 
 itp_type_one_handed_wpn| itp_primary| itp_secondary| itp_bonus_against_shield| itp_wooden_parry, 
 itc_scimitar| itcf_carry_sword_left_hip| itcf_show_holster_when_drawn, 8, weight(0.7)
 |abundance(92)| difficulty(3)| spd_rtng(102)| weapon_length(61)| swing_damage(23 , cut)| thrust_damage(0 ,  pierce), 
 imodbits_sword_high
],
[
 "dou_kama1", "dou_kama1", [("dou_kama1",0)], 
 itp_type_one_handed_wpn| itp_merchandise| itp_primary| itp_secondary| itp_no_parry, 
 itc_longsword| itcf_carry_sword_left_hip, 10, weight(0.3)
 |abundance(92)| difficulty(3)| spd_rtng(107) | weapon_length(31)| swing_damage(22 , cut)| thrust_damage(0 ,  pierce), 
 imodbits_sword_high
],
[
 "dou_kama1_throw", "dou_kama1_throw", [("dou_kama1",0)], 
  itp_type_thrown| itp_primary| itp_next_item_as_melee| itp_merchandise, 
  itcf_throw_knife, 10, weight(0.3)
  | abundance(9)| difficulty(0)| spd_rtng(107)| weapon_length(5)| thrust_damage(11, cut)| max_ammo(1)| accuracy(99)
  | shoot_speed(21),
  imodbits_sword_high, missile_distance_trigger
],
[
 "dou_kama1_melee", "dou_kama1_melee", [("dou_kama1",0)], 
 itp_type_one_handed_wpn| itp_primary| itp_secondary| itp_no_parry, 
 itc_longsword| itcf_carry_sword_left_hip, 10, weight(0.3)
 |abundance(92)| difficulty(3)| spd_rtng(107) | weapon_length(31)| swing_damage(22 , cut)| thrust_damage(0 ,  pierce), 
 imodbits_sword_high
],
[
 "dou_kuwa1", "dou_kuwa1", [("dou_kuwa1",0)], 
 itp_type_two_handed_wpn| itp_merchandise| itp_two_handed| itp_primary| itp_wooden_parry| itp_cant_use_on_horseback,
 itc_nodachi| itcf_carry_axe_back, 30, weight(1.5)
 |abundance(92)| difficulty(5)| spd_rtng(85)| weapon_length(130)| swing_damage(26, blunt)| thrust_damage(0 ,  blunt), 
 imodbit_rusty| imodbit_chipped| imodbit_balanced|imodbit_tempered| imodbit_masterwork
],
[
 "dou_turizao1", "dou_turizao1", [("dou_turizao1",0)], 
 itp_type_two_handed_wpn| itp_merchandise| itp_two_handed| itp_primary| itp_wooden_parry| itp_cant_use_on_horseback,
 itc_nodachi| itcf_carry_axe_back, 15, weight(1.5)
 |abundance(53)| difficulty(5)| spd_rtng(86)| weapon_length(300)| swing_damage(7, blunt)| thrust_damage(0 ,  blunt), 
 imodbit_rusty| imodbit_chipped| imodbit_balanced|imodbit_tempered| imodbit_masterwork
],
[
 "dou_tekkoukagi","dou_tekkoukagi", [("dou_tekkoukagi",0)], 
 itp_type_one_handed_wpn| itp_primary| itp_secondary, itc_longsword, 140, weight(0.3)
 | abundance(42)| difficulty(3)| spd_rtng(115)| weapon_length(10)| swing_damage(28,cut)| thrust_damage(18, pierce), 
 imodbits_sword_high 
],
[
 "dou_tekkoukagi_throw", "dou_tekkoukagi_throw", [("dou_tekkoukagi",0)], 
  itp_type_thrown| itp_primary| itp_next_item_as_melee,  
  itcf_throw_knife, 140, weight(0.3)
  | abundance(3)| difficulty(0)| spd_rtng(115)| weapon_length(2)| thrust_damage(23, cut)| max_ammo(1)| accuracy(99)
  | shoot_speed(21),
  imodbits_sword_high, missile_distance_trigger
],
[
 "dou_tekkoukagi_melee","dou_tekkoukagi_melee", [("dou_tekkoukagi",0)], 
 itp_type_one_handed_wpn| itp_primary| itp_secondary, itc_longsword, 140, weight(0.3)
 | abundance(42)| difficulty(3)| spd_rtng(115)| weapon_length(10)| swing_damage(28,cut)| thrust_damage(18, pierce), 
 imodbits_sword_high 
],
[
 "dou_gennou","dou_gennou", [("dou_gennou",0)], 
 itp_merchandise| itp_type_one_handed_wpn| itp_primary| itp_secondary|itp_wooden_parry|itp_wooden_attack
 |itp_no_parry| itp_bonus_against_shield, itc_cleaver, 70, weight(0.3)
 | abundance(48)| difficulty(3)| spd_rtng(108)| weapon_length(24)| swing_damage(25,blunt)| thrust_damage(0, pierce), 
 imodbits_sword_high, [], [fac_kingdom_4,fac_kingdom_5] #sell only ashikaga, yuuki
],
[
 "dou_gennou_throw", "dou_gennou_throw", [("dou_gennou",0)], 
  itp_type_thrown| itp_primary| itp_next_item_as_melee| itp_merchandise,   
  itcf_throw_knife, 70, weight(0.3)
  | abundance(4)| difficulty(0)| spd_rtng(108)| weapon_length(4)| thrust_damage(13, blunt)| max_ammo(1)| accuracy(99)
  | shoot_speed(21),
  imodbits_sword_high, missile_distance_trigger
],
[
 "dou_gennou_melee","dou_gennou_melee", [("dou_gennou",0)], 
 itp_type_one_handed_wpn| itp_primary| itp_secondary|itp_wooden_parry|itp_wooden_attack
 |itp_no_parry| itp_bonus_against_shield, itc_cleaver, 70, weight(0.3)
 | abundance(48)| difficulty(3)| spd_rtng(108)| weapon_length(24)| swing_damage(25,blunt)| thrust_damage(0, pierce), 
 imodbits_sword_high, [], [fac_kingdom_4,fac_kingdom_5] #sell only ashikaga, yuuki
],
[
 "dou_bokutou3","dou_bokutou3", [("dou_bokutou3",0)], 
 itp_type_one_handed_wpn|itp_primary|itp_secondary |itp_no_parry|itp_wooden_parry|itp_wooden_attack, 
 itc_longsword, 3, weight(0.2)
 | spd_rtng(107)| weapon_length(27)| swing_damage(21,blunt)| thrust_damage(16,blunt), imodbits_none
],
[
 "dou_masamune", "dou_masamune", [("dou_masamune",0), ("dou_masamune_saya",ixmesh_carry)], 
 itp_type_one_handed_wpn| itp_merchandise| itp_primary| itp_secondary| itp_no_parry, 
 itc_dagger| itcf_carry_dagger_front_right| itcf_show_holster_when_drawn, 4500, weight(0.44)
 | abundance(1)| difficulty(3)| spd_rtng(113)| weapon_length(30)| swing_damage(42, cut)| thrust_damage(29, pierce),
 imodbits_sword_high, [], [fac_kingdom_2] #sell only houjou
],
[
 "dou_masamune_throw", "dou_masamune_throw", [("dou_masamune",0), ("dou_masamune_saya",ixmesh_carry)], 
  itp_type_thrown| itp_primary| itp_next_item_as_melee,  
  itcf_throw_knife, 4500, weight(0.44)
  | abundance(1)| difficulty(0)| spd_rtng(113)| weapon_length(5)| thrust_damage(35, pierce)| max_ammo(1)| accuracy(99)
  | shoot_speed(1),
  imodbits_sword_high, missile_distance_trigger
],
[
 "dou_masamune_melee", "dou_masamune_melee", [("dou_masamune",0), ("dou_masamune_saya",ixmesh_carry)], 
 itp_type_one_handed_wpn| itp_primary| itp_secondary| itp_no_parry, 
 itc_dagger| itcf_carry_dagger_front_right| itcf_show_holster_when_drawn, 4500, weight(0.44)
 | abundance(1)| difficulty(3)| spd_rtng(113)| weapon_length(30)| swing_damage(42, cut)| thrust_damage(29, pierce),
 imodbits_sword_high
],
[
 "dou_bokutou2","dou_bokutou2", [("dou_bokutou2",0)], 
 itp_type_one_handed_wpn|itp_primary|itp_secondary|itp_wooden_parry|itp_wooden_attack, 
 itc_longsword, 3, weight(1.3)
 | spd_rtng(102)| weapon_length(70)| swing_damage(28,blunt)| thrust_damage(20,blunt), imodbits_none
],
[
 "dou_bokutou1","dou_bokutou1", [("dou_bokutou1",0)], 
 itp_merchandise| itp_type_two_handed_wpn| itp_two_handed| itp_primary| itp_wooden_parry| itp_wooden_attack, 
 itc_greatsword, 80, weight(3)
 | abundance(42)| spd_rtng(86)| weapon_length(112)| swing_damage(33,blunt)| thrust_damage(22,blunt), imodbits_sword_high
],
[
 "dou_ono1", "dou_ono1", [("dou_ono1",0)], 
 itp_type_two_handed_wpn| itp_merchandise| itp_two_handed| itp_primary| itp_bonus_against_shield| itp_wooden_parry,
 itc_nodachi| itcf_carry_axe_back, 150 , weight(1.7)
 |abundance(92) |difficulty(5)|spd_rtng(94) | weapon_length(72)| swing_damage(37, cut)| thrust_damage(0, pierce),
 imodbit_rusty| imodbit_chipped| imodbit_balanced| imodbit_tempered| imodbit_masterwork
],
[
 "dou_masakari1", "dou_masakari1", [("dou_masakari1",0)], 
 itp_type_two_handed_wpn| itp_merchandise| itp_two_handed| itp_primary| itp_bonus_against_shield| itp_wooden_parry, 
 itc_nodachi| itcf_carry_axe_back, 1230, weight(2.3)
 |abundance(32)| difficulty(6)| spd_rtng(88)| weapon_length(92)| swing_damage(43, cut)| thrust_damage(0, pierce),
 imodbit_rusty| imodbit_chipped| imodbit_balanced| imodbit_tempered| imodbit_masterwork
],
[
 "dou_masakari2", "dou_masakari2", [("dou_masakari2",0)], 
 itp_type_two_handed_wpn| itp_merchandise| itp_two_handed| itp_primary| itp_bonus_against_shield| itp_wooden_parry, 
 itc_nodachi| itcf_carry_axe_back, 2080, weight(2.8)
 |abundance(30)| difficulty(7)| spd_rtng(85)| weapon_length(119)| swing_damage(46, cut)| thrust_damage(0, pierce),
 imodbit_rusty| imodbit_chipped| imodbit_balanced| imodbit_tempered| imodbit_masterwork
 , [], [fac_kingdom_9] #sell only satomi
],
[
 "dou_juumonjiyari", "Dou_JuumonjiYari", [("Douran_Yari2",0)], 
 itp_type_polearm| itp_merchandise| itp_primary| itp_wooden_parry| itp_penalty_with_shield| itp_two_handed,
 itc_staff| itcf_carry_spear, 8500 , weight(1.7)
 |abundance(16)| difficulty(5)| spd_rtng(92) | weapon_length(135) |swing_damage(35, cut)| thrust_damage(39, pierce),
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork 
],
[
 "dou_kikuchiyari2", "dou_kikuchiyari2", [("dou_kikuchiyari2",0)], 
 itp_type_polearm| itp_merchandise| itp_primary| itp_wooden_parry| itp_penalty_with_shield| itp_two_handed,
 itc_staff| itcf_carry_spear, 330 , weight(1.75)
 |abundance(50)| difficulty(5)| spd_rtng(87) | weapon_length(165) |swing_damage(21, cut)| thrust_damage(33, pierce),
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork 
],
[
 "dou_kudayari", "dou_kudayari", [("sasaho_yari",0)],
  itp_type_polearm| itp_primary| itp_wooden_parry| itp_penalty_with_shield| itp_two_handed| itp_cant_use_on_horseback,  
  itc_spear| itcf_carry_spear, 10000 , weight(3.3)
  |abundance(18)| difficulty(8)| spd_rtng(96)| weapon_length(175)| swing_damage(23, cut)| thrust_damage(39,  pierce), 
  imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork 
],
[
 "dou_kikuchiyari", "Dou_KikuchiYari", [("KikuchiYari1",0)],
  itp_couchable| itp_type_polearm| itp_offset_lance| itp_merchandise| itp_primary| itp_wooden_parry| itp_penalty_with_shield| itp_two_handed, 
  itc_staff| itcf_carry_spear, 7500 , weight(3.3)
  |abundance(18)| difficulty(8)| spd_rtng(80)| weapon_length(180)| swing_damage(34, cut)| thrust_damage(40,  pierce), 
  imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork 
],
[
 "dou_practice_staff1","dou_practice_staff1", [("dou_practice_staff1",0)],
 itp_couchable| itp_type_polearm| itp_offset_lance| itp_primary| itp_penalty_with_shield| itp_wooden_parry| itp_wooden_attack| itp_two_handed,
 itc_staff|itcf_carry_sword_back,9, weight(1.7)
 |spd_rtng(80) | weapon_length(190)|swing_damage(20,blunt) | thrust_damage(27,blunt),
 imodbits_none
],
[
 "dou_kumade1", "dou_kumade1", [("dou_kumade",0)], 
 itp_crush_through| itp_type_polearm| itp_merchandise| itp_two_handed| itp_can_knock_down| itp_primary| itp_wooden_parry| itp_penalty_with_shield| itp_cant_use_on_horseback,
 itc_cutting_spear| itcf_carry_spear, 500, weight(3.7)
 | abundance(32)| difficulty(9)| spd_rtng(80)| weapon_length(210)| swing_damage(23, blunt)| thrust_damage(15, blunt), 
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
],
[
 "dou_nagamaki", "Dou_Nagamaki", [("Nagamaki1",0)], 
 itp_type_polearm| itp_merchandise| itp_primary| itp_penalty_with_shield| itp_wooden_parry| itp_two_handed,
 itc_nodachi| itcf_carry_sword_back, 4000 , weight(6.2)
 |abundance(24)| difficulty(14)| spd_rtng(74)| weapon_length(200)| swing_damage(53, cut)| thrust_damage(0,  pierce), 
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
 , [], [fac_kingdom_3,fac_kingdom_6 ] #sell only uesugi, satake, utsunomiya
],
[
 "dou_nagigama", "dou_nagigama", [("dou_nagigama",0)], 
 itp_crush_through| itp_type_polearm| itp_merchandise| itp_two_handed| itp_can_knock_down| itp_primary| itp_wooden_parry| itp_penalty_with_shield| itp_cant_use_on_horseback,
 itc_nodachi| itcf_carry_spear, 2400, weight(3.9)
 | abundance(28)| difficulty(10)| spd_rtng(77)| weapon_length(240)| swing_damage(33, cut)| thrust_damage(0, blunt), 
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
 , [], [fac_kingdom_9 ] #sell only satomi
],
[
 "dou_takeyari_long2", "dou_takeyari_long2", [("dou_takeyari_long2",0)], 
 itp_couchable| itp_type_polearm| itp_offset_lance| itp_merchandise| itp_primary| itp_penalty_with_shield| itp_wooden_parry| itp_two_handed, 
 itc_cutting_spear| itcf_carry_spear, 60 , weight(2.2)
 | abundance(78)| difficulty(6)| spd_rtng(73)| weapon_length(250)| swing_damage(20, blunt)| thrust_damage(26, pierce),
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
],
[
 "dou_otegine1", "dou_otegine1", [("dou_otegine1",0)], 
  itp_couchable| itp_type_polearm| itp_offset_lance| itp_primary| itp_penalty_with_shield| itp_wooden_parry| itp_two_handed, 
  itc_cutting_spear| itcf_carry_spear, 80000, weight(5.7)
  | abundance(36)| difficulty(13)| spd_rtng(66) |weapon_length(320)| swing_damage(44, blunt)| thrust_damage(38, pierce),
  imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
],
[
 "dou_takeyari_long1", "dou_takeyari_long1", [("dou_takeyari_long1",0)], 
  itp_type_polearm|itp_merchandise| itp_primary| itp_penalty_with_shield| itp_wooden_parry| itp_two_handed| itp_cant_use_on_horseback,  
  itc_cutting_spear| itcf_carry_spear, 90, weight(3.0)
  |abundance(73)| difficulty(8)| spd_rtng(69)| weapon_length(420)| swing_damage(23, blunt)| thrust_damage(20, pierce), 
  imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
],
["dou_houjou_nagae", "dou_houjou_nagae", [("dou_houjou_nagae",0)], 
 itp_merchandise| itp_type_polearm| itp_wooden_parry| itp_two_handed| itp_primary| itp_penalty_with_shield| itp_cant_use_on_horseback, 
 itc_cutting_spear| itcf_carry_spear, 4100, weight(4.4)
 | abundance(23)| difficulty(11)| spd_rtng(68)| weapon_length(450)| swing_damage(41, blunt)| thrust_damage(25, pierce), 
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
 , [], [fac_kingdom_2 ] #sell only houjou
],
["dou_takeda_nagae", "dou_takeda_nagae", [("dou_takeda_nagae",0)], 
 itp_merchandise| itp_type_polearm| itp_wooden_parry| itp_two_handed| itp_primary| itp_penalty_with_shield| itp_cant_use_on_horseback, 
 itc_cutting_spear| itcf_carry_spear, 5000, weight(4.9)
 | abundance(23)| difficulty(11)| spd_rtng(67)| weapon_length(500)| swing_damage(44, blunt)| thrust_damage(23, pierce), 
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
 , [], [fac_kingdom_1 ] #sell only takeda
],
["dou_oda_nagaeyari", "Dou_Oda_NagaeYari", [("Douran_Yari1",0)], 
 itp_type_polearm| itp_wooden_parry| itp_two_handed| itp_primary| itp_penalty_with_shield| itp_cant_use_on_horseback, 
 itc_cutting_spear| itcf_carry_spear, 5300, weight(5.2)
 | abundance(23)| difficulty(12)| spd_rtng(65)| weapon_length(590)| swing_damage(46, blunt)| thrust_damage(21, pierce), 
 imodbit_bent |imodbit_rusty | imodbit_chipped | imodbit_balanced |imodbit_tempered| imodbit_masterwork
],
[
 "dou_marukiyumi", "dou_marukiyumi 1", [("Douran_Yumi5",0),("Douran_Yumi5_carry",ixmesh_carry)],
 itp_type_bow| itp_merchandise| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 30, weight(1)
 | abundance(92)| difficulty(0)| spd_rtng(75)| shoot_speed(31)| accuracy(90)| thrust_damage(21, pierce),
 imodbits_bow
],
[
 "dou_marukiyumi_week", "dou_marukiyumi 2", [("Douran_Yumi5",0),("Douran_Yumi5_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 30, weight(1)
 | abundance(0)| difficulty(0)| spd_rtng(75)| shoot_speed(31)| accuracy(81)| thrust_damage(21, pierce),
 imodbits_bow
],
[
 "dou_marukiyumi_y", "dou_marukiyumi_y 1", [("Douran_Yumi5",0),("Douran_Yumi5_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 30, weight(1)
 | abundance(92)| difficulty(0)| spd_rtng(76)| shoot_speed(30)| accuracy(90)| thrust_damage(20, pierce),
 imodbits_bow
],
[
 "dou_marukiyumi_y_week", "dou_marukiyumi_y 2", [("Douran_Yumi5",0),("Douran_Yumi5_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 30, weight(1)
 | abundance(0)| difficulty(0)| spd_rtng(76)| shoot_speed(30)| accuracy(81)| thrust_damage(20, pierce),
 imodbits_bow
],
[
 "dou_marukiyumi_t", "dou_marukiyumi_t 1", [("Douran_Yumi5",0),("Douran_Yumi5_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 30, weight(1)
 | abundance(92)| difficulty(0)| spd_rtng(74)| shoot_speed(32)| accuracy(90)| thrust_damage(22, pierce),
 imodbits_bow
],
[
 "dou_marukiyumi_t_week", "dou_marukiyumi_t 2", [("Douran_Yumi5",0),("Douran_Yumi5_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 30, weight(1)
 | abundance(0)| difficulty(0)| spd_rtng(74)| shoot_speed(32)| accuracy(81)| thrust_damage(22, pierce),
 imodbits_bow
],
[
 "dou_hankyuu", "dou_hankyuu 1", [("Douran_Yumi4",0),("Douran_Yumi4_carry",ixmesh_carry)], 
 itp_type_bow| itp_merchandise| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 370, weight(1.1)
 | abundance(42)| difficulty(1)| spd_rtng(73)| shoot_speed(35)| accuracy(90)| thrust_damage(24, pierce),
 imodbits_bow
],
[
 "dou_hankyuu_week", "dou_hankyuu 4", [("Douran_Yumi4",0),("Douran_Yumi4_carry",ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 370, weight(1.1)
 | abundance(0)| difficulty(1)| spd_rtng(73)| shoot_speed(35)| accuracy(81)| thrust_damage(24, pierce),
 imodbits_bow
],
[
 "dou_hankyuu_y", "dou_hankyuu 5", [("Douran_Yumi4",0),("Douran_Yumi4_carry",ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 370, weight(1.1)
 | abundance(42)| difficulty(1)| spd_rtng(74)| shoot_speed(34)| accuracy(90)| thrust_damage(23, pierce),
 imodbits_bow
],
[
 "dou_hankyuu_y_week", "dou_hankyuu 6", [("Douran_Yumi4",0),("Douran_Yumi4_carry",ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 370, weight(1.1)
 | abundance(0)| difficulty(1)| spd_rtng(74)| shoot_speed(34)| accuracy(81)| thrust_damage(23, pierce),
 imodbits_bow
],
[
 "dou_hankyuu_t", "dou_hankyuu 2", [("Douran_Yumi4",0),("Douran_Yumi4_carry",ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 370, weight(1.1)
 | abundance(42)| difficulty(1)| spd_rtng(72)| shoot_speed(36)| accuracy(90)| thrust_damage(25, pierce),
 imodbits_bow
],
[
 "dou_hankyuu_t_week", "dou_hankyuu 3", [("Douran_Yumi4",0),("Douran_Yumi4_carry",ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 370, weight(1.1)
 | abundance(0)| difficulty(1)| spd_rtng(72)| shoot_speed(36)| accuracy(81)| thrust_damage(25, pierce),
 imodbits_bow
],
[
 "dou_kurourushinuriyumi", "Dou_KurourushinuriYumi 1", [("Douran_Yumi2",0),("Douran_Yumi2_carry",ixmesh_carry)],
 itp_type_bow| itp_merchandise| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 670, weight(1.45)
 | abundance(32)| difficulty(2)| spd_rtng(71)| shoot_speed(39)| accuracy(90)| thrust_damage(28, pierce),
 imodbits_bow
],
[
 "dou_kurourushinuriyumi_week", "Dou_KurourushinuriYumi_week 2", [("Douran_Yumi2",0),("Douran_Yumi2_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 670, weight(1.45)
 | abundance(0)| difficulty(2)| spd_rtng(71)| shoot_speed(39)| accuracy(81)| thrust_damage(28, pierce),
 imodbits_bow
],
[
 "dou_kurourushinuriyumi_y", "Dou_KurourushinuriYumi 3", [("Douran_Yumi2",0),("Douran_Yumi2_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 670, weight(1.45)
 | abundance(32)| difficulty(2)| spd_rtng(72)| shoot_speed(38)| accuracy(90)| thrust_damage(27, pierce),
 imodbits_bow
],
[
 "dou_kurourushinuriyumi_y_week", "Dou_KurourushinuriYumi_week 3", [("Douran_Yumi2",0),("Douran_Yumi2_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 670, weight(1.45)
 | abundance(0)| difficulty(2)| spd_rtng(72)| shoot_speed(38)| accuracy(81)| thrust_damage(27, pierce),
 imodbits_bow
],
[
 "dou_kurourushinuriyumi_t", "Dou_KurourushinuriYumi 2", [("Douran_Yumi2",0),("Douran_Yumi2_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 670, weight(1.45)
 | abundance(32)| difficulty(2)| spd_rtng(70)| shoot_speed(40)| accuracy(90)| thrust_damage(29, pierce),
 imodbits_bow
],
[
 "dou_kurourushinuriyumi_t_week", "Dou_KurourushinuriYumi_week 1", [("Douran_Yumi2",0),("Douran_Yumi2_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 670, weight(1.45)
 | abundance(0)| difficulty(2)| spd_rtng(70)| shoot_speed(40)| accuracy(81)| thrust_damage(29, pierce),
 imodbits_bow
],
[
 "dou_sanmaiuchiyumi", "Dou_SanmaiuchiYumi 1", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_merchandise| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 1210, weight(1.75)
 | abundance(23)| difficulty(3)| spd_rtng(69)| shoot_speed(43)| accuracy(90)| thrust_damage(31, pierce), 
 imodbits_bow
],
[
 "dou_sanmaiuchiyumi_week", "Dou_SanmaiuchiYumi_week 2", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 1210, weight(1.75)
 | abundance(0)| difficulty(3)| spd_rtng(69)| shoot_speed(43)| accuracy(81)| thrust_damage(31, pierce), 
 imodbits_bow
],
[
 "dou_sanmaiuchiyumi_y", "Dou_SanmaiuchiYumi 3", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 1210, weight(1.75)
 | abundance(23)| difficulty(3)| spd_rtng(70)| shoot_speed(42)| accuracy(90)| thrust_damage(30, pierce), 
 imodbits_bow
],
[
 "dou_sanmaiuchiyumi_y_week", "Dou_SanmaiuchiYumi_week 3", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 1210, weight(1.75)
 | abundance(0)| difficulty(3)| spd_rtng(70)| shoot_speed(42)| accuracy(81)| thrust_damage(30, pierce), 
 imodbits_bow
],
[
 "dou_sanmaiuchiyumi_t", "Dou_SanmaiuchiYumi 2", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 1210, weight(1.75)
 | abundance(23)| difficulty(3)| spd_rtng(68)| shoot_speed(44)| accuracy(90)| thrust_damage(32, pierce), 
 imodbits_bow
],
[
 "dou_sanmaiuchiyumi_t_week", "Dou_SanmaiuchiYumi_week 1", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed,
 itcf_shoot_bow| itcf_carry_bow_back, 1210, weight(1.75)
 | abundance(0)| difficulty(3)| spd_rtng(68)| shoot_speed(44)| accuracy(81)| thrust_damage(32, pierce), 
 imodbits_bow
],
[
 "dou_hazuyari", "Dou_Hazuyari 1", [("Douran_Yumi3",0),("Douran_Yumi3", ixmesh_carry)], 
 itp_type_bow| itp_merchandise| itp_primary| itp_two_handed| itp_next_item_as_melee| itp_bonus_against_shield,
 itcf_shoot_bow, 2500, weight(1.75)
 | abundance(26)| difficulty(4)| spd_rtng(67)| shoot_speed(47)| accuracy(90)| thrust_damage(33, pierce),
 imodbits_bow, [], [fac_kingdom_7] #sell only oda
],
[
 "dou_hazuyari_melee", "Dou_Hazuyari 2", [("Douran_Yumi3",0)], 
 itp_type_polearm| itp_primary| itp_wooden_parry,
 itc_staff, 2500, weight(1.75)
 | difficulty(0)| spd_rtng(87)| swing_damage(25, cut)| thrust_damage(21, pierce)| weapon_length(165),
 imodbits_polearm 
],
[
 "dou_hazuyari_week", "Dou_Hazuyari 6", [("Douran_Yumi3",0),("Douran_Yumi3", ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed| itp_next_item_as_melee| itp_bonus_against_shield,
 itcf_shoot_bow, 2500, weight(1.75)
 | abundance(0)| difficulty(4)| spd_rtng(67)| shoot_speed(47)| accuracy(81)| thrust_damage(33, pierce),
 imodbits_bow
],
[
 "dou_hazuyari_melee_week", "Dou_Hazuyari 3", [("Douran_Yumi3",0)], 
 itp_type_polearm| itp_primary| itp_wooden_parry,
 itc_staff, 2500, weight(1.75)
 | difficulty(0)| spd_rtng(87)| swing_damage(25, cut)| thrust_damage(21, pierce)| weapon_length(165),
 imodbits_polearm 
],
[
 "dou_hazuyari_y", "Dou_Hazuyari 7", [("Douran_Yumi3",0),("Douran_Yumi3", ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed| itp_next_item_as_melee| itp_bonus_against_shield,
 itcf_shoot_bow, 2500, weight(1.75)
 | abundance(26)| difficulty(4)| spd_rtng(68)| shoot_speed(46)| accuracy(90)| thrust_damage(32, pierce),
 imodbits_bow
],
[
 "dou_hazuyari_y_melee", "Dou_Hazuyari 8", [("Douran_Yumi3",0)], 
 itp_type_polearm| itp_primary| itp_wooden_parry,
 itc_staff, 2500, weight(1.75)
 | difficulty(0)| spd_rtng(87)| swing_damage(25, cut)| thrust_damage(21, pierce)| weapon_length(165),
 imodbits_polearm 
],
[
 "dou_hazuyari_y_week", "Dou_Hazuyari 10", [("Douran_Yumi3",0),("Douran_Yumi3", ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed| itp_next_item_as_melee| itp_bonus_against_shield,
 itcf_shoot_bow, 2500, weight(1.75)
 | abundance(0)| difficulty(4)| spd_rtng(68)| shoot_speed(46)| accuracy(81)| thrust_damage(32, pierce),
 imodbits_bow
],
[
 "dou_hazuyari_y_melee_week", "Dou_Hazuyari 9", [("Douran_Yumi3",0)], 
 itp_type_polearm| itp_primary| itp_wooden_parry,
 itc_staff, 2500, weight(1.75)
 | difficulty(0)| spd_rtng(87)| swing_damage(25, cut)| thrust_damage(21, pierce)| weapon_length(165),
 imodbits_polearm 
],
[
 "dou_hazuyari_t", "Dou_Hazuyari 4", [("Douran_Yumi3",0),("Douran_Yumi3", ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed| itp_next_item_as_melee| itp_bonus_against_shield,
 itcf_shoot_bow, 2500, weight(1.75)
 | abundance(26)| difficulty(4)| spd_rtng(66)| shoot_speed(48)| accuracy(90)| thrust_damage(34, pierce),
 imodbits_bow
],
[
 "dou_hazuyari_t_melee", "Dou_Hazuyari 5", [("Douran_Yumi3",0)], 
 itp_type_polearm| itp_primary| itp_wooden_parry,
 itc_staff, 2500, weight(1.75)
 | difficulty(0)| spd_rtng(87)| swing_damage(25, cut)| thrust_damage(21, pierce)| weapon_length(165),
 imodbits_polearm 
],
[
 "dou_hazuyari_t_week", "Dou_Hazuyari_week 2", [("Douran_Yumi3",0),("Douran_Yumi3", ixmesh_carry)], 
 itp_type_bow| itp_primary| itp_two_handed| itp_next_item_as_melee| itp_bonus_against_shield,
 itcf_shoot_bow, 2500, weight(1.75)
 | abundance(0)| difficulty(4)| spd_rtng(66)| shoot_speed(48)| accuracy(81)| thrust_damage(34, pierce),
 imodbits_bow
],
[
 "dou_hazuyari_t_melee_week", "Dou_Hazuyari_week 1", [("Douran_Yumi3",0)], 
 itp_type_polearm| itp_primary| itp_wooden_parry,
 itc_staff, 2500, weight(1.75)
 | difficulty(0)| spd_rtng(87)| swing_damage(25, cut)| thrust_damage(21, pierce)| weapon_length(165),
 imodbits_polearm 
],
[
 "dou_sanninbari", "dou_sanninbari 1", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed| itp_bonus_against_shield,
 itcf_shoot_bow| itcf_carry_bow_back, 2800, weight(1.8)
 | abundance(20)| difficulty(5)| spd_rtng(65)| shoot_speed(51)| accuracy(90)| thrust_damage(37, pierce),
 imodbits_bow
],
[
 "dou_sanninbari_week", "dou_sanninbari_week 2", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed| itp_bonus_against_shield,
 itcf_shoot_bow| itcf_carry_bow_back, 2800, weight(1.8)
 | abundance(20)| difficulty(5)| spd_rtng(65)| shoot_speed(51)| accuracy(81)| thrust_damage(37, pierce),
 imodbits_bow
],
[
 "dou_sanninbari_y", "dou_sanninbari 3", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed| itp_bonus_against_shield,
 itcf_shoot_bow| itcf_carry_bow_back, 2800, weight(1.8)
 | abundance(20)| difficulty(5)| spd_rtng(66)| shoot_speed(50)| accuracy(90)| thrust_damage(36, pierce),
 imodbits_bow
],
[
 "dou_sanninbari_y_week", "dou_sanninbari_week 3", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed| itp_bonus_against_shield,
 itcf_shoot_bow| itcf_carry_bow_back, 2800, weight(1.8)
 | abundance(20)| difficulty(5)| spd_rtng(66)| shoot_speed(50)| accuracy(81)| thrust_damage(36, pierce),
 imodbits_bow
],
[
 "dou_sanninbari_t", "dou_sanninbari 2", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed| itp_bonus_against_shield,
 itcf_shoot_bow| itcf_carry_bow_back, 2800, weight(1.8)
 | abundance(20)| difficulty(5)| spd_rtng(64)| shoot_speed(52)| accuracy(90)| thrust_damage(38, pierce),
 imodbits_bow
],
[
 "dou_sanninbari_t_week", "dou_sanninbari_week 1", [("Douran_Yumi1",0),("Douran_Yumi1_carry",ixmesh_carry)],
 itp_type_bow| itp_primary| itp_two_handed| itp_bonus_against_shield,
 itcf_shoot_bow| itcf_carry_bow_back, 2800, weight(1.8)
 | abundance(20)| difficulty(5)| spd_rtng(64)| shoot_speed(52)| accuracy(81)| thrust_damage(38, pierce),
 imodbits_bow
 ],
[
 "dou_ishimokko","dou_ishimokko", [("dou_stone_mokko",0),("dou_stone_fly",ixmesh_flying_ammo)], 
 itp_type_thrown| itp_merchandise| itp_primary,
 itcf_throw_stone, 50, weight(6)
 | abundance(99) |difficulty(2)| spd_rtng(67)| shoot_speed(32)| thrust_damage(35, blunt)| max_ammo(16)
 | weapon_length(6)| accuracy(98),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag,missile_distance_trigger
],
[
 "dou_ishimokko_week","dou_ishimokko_week", [("dou_stone_mokko",0),("dou_stone_fly",ixmesh_flying_ammo)], 
 itp_type_thrown| itp_primary,itcf_throw_stone, 50, weight(6)
 | abundance(0) |difficulty(2)| spd_rtng(67)| shoot_speed(32)| thrust_damage(35, blunt)| max_ammo(16)
 | weapon_length(6)| accuracy(89),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag,missile_distance_trigger
],
[
 "dou_bigstone","dou_bigstone", [("dou_stone_big",0)], 
 itp_type_thrown| itp_merchandise| itp_primary,itcf_throw_stone, 5, weight(8)
 | abundance(94)| difficulty(3)| spd_rtng(76)| shoot_speed(10)| thrust_damage(40, blunt)| max_ammo(7)
 | weapon_length(10)| accuracy(99),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag,missile_distance_trigger
],
[
 "dou_bigstone_week","dou_bigstone_week", [("dou_stone_big",0)], 
 itp_type_thrown| itp_primary,itcf_throw_stone, 5, weight(8)
 | abundance(0)| difficulty(3)| spd_rtng(76)| shoot_speed(10)| thrust_damage(40, blunt)| max_ammo(7)
 | weapon_length(10)| accuracy(90),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag,missile_distance_trigger
],
[
 "dou_zunbai","dou_zunbai", [("dou_stone_zunbai",0),("dou_stone_fly",ixmesh_flying_ammo)], 
 itp_type_thrown| itp_merchandise| itp_primary,itcf_throw_stone, 100, weight(7)
 | abundance(95) |difficulty(3)| spd_rtng(59)| shoot_speed(39)| thrust_damage(33, blunt)| max_ammo(13)
 | weapon_length(6)| accuracy(97),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag, missile_distance_trigger, 
 [fac_kingdom_1, fac_kingdom_7] #sell only takeda, oda
],
[
 "dou_zunbai_week","dou_zunbai_week", [("dou_stone_zunbai",0),("dou_stone_fly",ixmesh_flying_ammo)], 
 itp_type_thrown| itp_primary,itcf_throw_stone, 100, weight(7)
 | abundance(0) |difficulty(3)| spd_rtng(59)| shoot_speed(39)| thrust_damage(33, blunt)| max_ammo(13)
 | weapon_length(6)| accuracy(88),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag, missile_distance_trigger
],
[
 "dou_bigishimokko","dou_bigishimokko", [("dou_stone_mokko_big",0),("dou_stone_big_fly",ixmesh_flying_ammo)], 
 itp_can_knock_down| itp_type_thrown| itp_merchandise| itp_primary, itcf_throw_stone, 350, weight(8)
 | abundance(85)| difficulty(4)| spd_rtng(62)| shoot_speed(15)| thrust_damage(55, blunt)| max_ammo(7)
 | weapon_length(10)| accuracy(98),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag, missile_distance_trigger, 
 [fac_kingdom_1, fac_kingdom_7] #sell only takeda, oda
],
[
 "dou_bigishimokko_week","dou_bigishimokko_week", [("dou_stone_mokko_big",0),("dou_stone_big_fly",ixmesh_flying_ammo)], 
 itp_can_knock_down| itp_type_thrown| itp_primary, itcf_throw_stone, 350, weight(8)
 | abundance(0)| difficulty(4)| spd_rtng(62)| shoot_speed(15)| thrust_damage(55, blunt)| max_ammo(7)
 | weapon_length(10)| accuracy(89),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag, missile_distance_trigger
],
[
 "dou_houroku","dou_houroku", [("dou_houroku",0),("dou_houroku_fly",ixmesh_flying_ammo)], 
 itp_type_thrown| itp_merchandise| itp_primary,itcf_throw_stone, 5000, weight(2)
 | abundance(16) |difficulty(4)| spd_rtng(72)| shoot_speed(12)| thrust_damage(30, blunt)| max_ammo(3)
 | weapon_length(8)| accuracy(99),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag,
 [(ti_on_missile_hit,
   [
    (store_trigger_param_1, ":agent"),
    (call_script,"script_cf_fire_script",":agent", 2),
   ])
 ], [ fac_kingdom_9 ] #sell only satomi
],
[
 "dou_houroku_week","dou_houroku_week", [("dou_houroku",0),("dou_houroku_fly",ixmesh_flying_ammo)], 
 itp_type_thrown| itp_primary,itcf_throw_stone, 5000, weight(2)
 | abundance(0) |difficulty(4)| spd_rtng(72)| shoot_speed(12)| thrust_damage(30, blunt)| max_ammo(3)
 | weapon_length(8)| accuracy(90),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag,
 [(ti_on_missile_hit,
   [
    (store_trigger_param_1, ":agent"),
    (call_script,"script_cf_fire_script",":agent", 2),
   ])
 ],
],
[
 "dou_hishi","dou_hishi", [("dou_hishi",0),("dou_hishi_fly",ixmesh_flying_ammo)], 
 itp_type_thrown |itp_primary,itcf_throw_stone, 80 , weight(0.5)
 |abundance(58)| difficulty(1)| spd_rtng(94)| shoot_speed(13)| thrust_damage(3, pierce)| max_ammo(8)
 | weapon_length(4)| accuracy(99),
 imodbit_cracked| imodbit_bent| imodbit_heavy| imodbit_large_bag, 
  [(ti_on_missile_hit,
   [
    (store_trigger_param_1, ":agent"),
    (call_script, "script_cf_fire_script", ":agent", 4),
   ])
  ],
],
[
 "dou_hishi_week","dou_hishi_week", [("dou_hishi",0),("dou_hishi_fly",ixmesh_flying_ammo)], 
 itp_type_thrown |itp_primary,itcf_throw_stone, 80 , weight(0.5)
 |abundance(0)| difficulty(1)| spd_rtng(94)| shoot_speed(13)| thrust_damage(3, pierce)| max_ammo(8)
 | weapon_length(4)| accuracy(90),
 imodbit_cracked| imodbit_bent| imodbit_heavy| imodbit_large_bag, 
  [(ti_on_missile_hit,
   [
    (store_trigger_param_1, ":agent"),
    (call_script, "script_cf_fire_script", ":agent", 4),
   ])
 ],
],
[
 "dou_yamiyo_no_uchi","dou_yamiyo_no_uchi", [("dou_yamiyo_no_uchi",0),("dou_yamiyo_no_uchi_fly",ixmesh_flying_ammo)], 
 itp_type_thrown |itp_primary,itcf_throw_stone, 3200 , weight(1.5)
 |abundance(34)| difficulty(3)| spd_rtng(88)| shoot_speed(13)| thrust_damage(31, pierce)| max_ammo(5)
 | weapon_length(4)| accuracy(99),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag, 
  [(ti_on_missile_hit,
   [
    (store_trigger_param_1, ":agent"),
    (call_script, "script_cf_fire_script", ":agent", 3),
   ])
 ],
],
[
 "dou_yamiyo_no_uchi_week","dou_yamiyo_no_uchi_week", [("dou_yamiyo_no_uchi",0),("dou_yamiyo_no_uchi_fly",ixmesh_flying_ammo)], 
 itp_type_thrown |itp_primary,itcf_throw_stone, 3200 , weight(1.5)
 |abundance(0)| difficulty(3)| spd_rtng(88)| shoot_speed(13)| thrust_damage(31, pierce)| max_ammo(5)
 | weapon_length(4)| accuracy(90),
 imodbit_cracked| imodbit_strong| imodbit_bent| imodbit_heavy| imodbit_large_bag, 
  [(ti_on_missile_hit,
   [
    (store_trigger_param_1, ":agent"),
    (call_script, "script_cf_fire_script", ":agent", 3),
   ])
 ],
],
[
 "dou_tanegashima", "dou_tanegashima", [("dou_tanegashima",0)], 
 itp_type_musket|  itp_primary| itp_two_handed| itp_bonus_against_shield,
 itcf_shoot_musket| itcf_reload_musket| itcf_carry_sword_back, 150000, weight(1.8)
 |abundance(24)|difficulty(0)|spd_rtng(15) | shoot_speed(200) | thrust_damage(115, pierce)
 |max_ammo(1)|accuracy(90),imodbits_crossbow,
 [(ti_on_weapon_attack, 
   [
    (play_sound,126),(position_move_x, pos1,27),(position_move_y, pos1,130),
    (particle_system_burst, "psys_pistol_smoke", pos1, 20),
   ]
  )]],
[
 "dou_tanegashima_week", "dou_tanegashima_week", [("dou_tanegashima",0)], 
 itp_type_musket| itp_primary| itp_two_handed| itp_bonus_against_shield,
 itcf_shoot_musket| itcf_reload_musket| itcf_carry_sword_back, 150000, weight(1.8)
 |abundance(0)|difficulty(0)|spd_rtng(15) | shoot_speed(200) | thrust_damage(115, pierce)
 |max_ammo(1)|accuracy(81),imodbits_crossbow,
 [(ti_on_weapon_attack, 
   [
    (play_sound,126),(position_move_x, pos1,27),(position_move_y, pos1,130),
    (particle_system_burst, "psys_pistol_smoke", pos1, 20),
   ]
  )]],
[
 "dou_taketaba", "dou_taketaba",   [("dou_taketaba1m_soubi" ,0)], 
 itp_merchandise| itp_type_shield| itp_cant_use_on_horseback| itp_wooden_parry, 
 itcf_carry_board_shield, 200, weight(14.2)
 | abundance(22)| difficulty(4)| hit_points(320)| body_armor(19)| spd_rtng(36)| shield_width(70)| shield_height(100), 
 imodbits_shield, [], [fac_kingdom_1, fac_kingdom_2] #sell only takeda, houjou
],
[
 "dou_kidatel1", "dou_KidateL1", [("kidatel1_soubi" ,0)], 
 itp_merchandise| itp_type_shield| itp_cant_use_on_horseback| itp_wooden_parry,
 itcf_carry_board_shield, 250, weight(8.0)
 | abundance(47)| difficulty(3)| hit_points(130)| body_armor(13)| spd_rtng(46)| shield_width(76)| shield_height(101),
 imodbits_shield
],
[
 "dou_kidates1", "dou_kidateS1", [("KidateS1",0)], 
 itp_type_shield| itp_merchandise| itp_wooden_parry,
 itcf_carry_round_shield, 100, weight(3.0)
 | abundance(57) |difficulty(2)| hit_points(130)| body_armor(10)| spd_rtng(96)| shield_width(40),
 imodbits_shield
],
[
 "dou_kidate_practice", "dou_kidate_practice", [("KidateS1",0)], 
 itp_type_shield| itp_wooden_parry,
 itcf_carry_round_shield, 100, weight(3.0)
 | abundance(54) | hit_points(130)| body_armor(10)| spd_rtng(96)| shield_width(40),
 imodbits_shield
],
[
 "tableau_kidatel_1", "tableau_kidatel_1",   [("tableau_kidatel_1" ,0)], 
 itp_merchandise| itp_type_shield| itp_cant_use_on_horseback| itp_wooden_parry, 
 itcf_carry_board_shield, 250, weight(8.0)
 | abundance(47)| difficulty(3)| hit_points(130)| body_armor(13)| spd_rtng(46)| shield_width(76)| shield_height(101),imodbits_shield ,
 [
  (ti_on_init_item, 
   [
    (store_trigger_param_1, ":agent_no"),
    (store_trigger_param_2, ":troop_no"),
    (call_script, "script_shield_item_set_banner", "tableau_kidatel_1", ":agent_no", ":troop_no")
   ]
  )
 ]
],
[
 "tableau_kidates_1", "tableau_kidates_1", [("tableau_kidates_1",0)],
 itp_type_shield| itp_merchandise| itp_wooden_parry, 
 itcf_carry_round_shield, 100, weight(3.0)
 | abundance(57)| difficulty(2)| hit_points(130)| body_armor(10)| spd_rtng(96)| shield_width(40), imodbits_shield,
 [
  (ti_on_init_item, 
   [
    (store_trigger_param_1, ":agent_no"),
    (store_trigger_param_2, ":troop_no"),
    (call_script, "script_shield_item_set_banner", "tableau_kidates_1", ":agent_no", ":troop_no")
   ]
  )
 ]
],
[
 "dou_nitou_wooden_stick", "dou_nitou_wooden_stick", [("dou_nitou_wooden_stick",0)],
 itp_type_shield| itp_wooden_parry| itp_merchandise, 
 itcf_carry_pistol_front_left, 4, weight(1.0)
 | abundance(16) |difficulty(1)| hit_points(65)| body_armor(6)| spd_rtng(120)| shield_width(2)| shield_height(63),
 imodbits_shield
],
[
 "dou_nitou_nata1", "dou_nitou_nata1", [("dou_nitou_nata1",0)],
 itp_type_shield| itp_merchandise,
 itcf_carry_pistol_front_left, 8, weight(0.7)
 | abundance(19) |difficulty(1)| hit_points(62)| body_armor(6)| spd_rtng(124)| shield_width(2)| shield_height(61),
 imodbits_shield
],
[
 "dou_nitou_kama1", "dou_nitou_kama1", [("dou_nitou_kama1",0)],
 itp_type_shield| itp_merchandise,
 itcf_carry_pistol_front_left, 10, weight(0.3)
 | abundance(19) |difficulty(1)| hit_points(54)| body_armor(6)| spd_rtng(135)| shield_width(2)| shield_height(31),
 imodbits_shield
],
[
 "dou_nitou_torch", "dou_nitou_torch", [("dou_nitou_torch",0)],
 itp_type_shield| itp_wooden_parry| itp_merchandise, 
 itcf_throw_stone, 3, weight(0.7)
 | abundance(21) |difficulty(1)| hit_points(63)| body_armor(6)| spd_rtng(123)| shield_width(2)| shield_height(70),
 imodbits_none,
 [(ti_on_init_item, 
  [
   (get_global_cloud_amount, ":cloud"),
   (try_begin),
    (le, ":cloud", 50),
    (set_position_delta,60,40,0),
    (particle_system_add_new, "psys_torch_fire"),
    #(particle_system_add_new, "psys_torch_smoke"),
    (set_current_color,150, 130, 70),
    (add_point_light, 10, 30),
   (try_end),
  ])]
],
[
 "dou_nitou_tekkoukagi", "dou_nitou_tekkoukagi", [("dou_nitou_tekkoukagi",0)],
 itp_type_shield, 
 itcf_throw_stone, 140, weight(0.3)
 | abundance(6) |difficulty(1)| hit_points(67)| body_armor(7)| spd_rtng(139)| shield_width(2)| shield_height(10),
 imodbits_shield
],
[
 "dou_nitou_gennou", "dou_nitou_gennou", [("dou_nitou_gennou",0)],
 itp_type_shield| itp_wooden_parry| itp_merchandise, 
 itcf_carry_pistol_front_left, 70, weight(0.3)
 | abundance(8) |difficulty(1)| hit_points(62)| body_armor(7)| spd_rtng(137)| shield_width(2)| shield_height(24),
 imodbits_shield
],
[
 "dou_nitou_aikuchi", "dou_nitou_aikuchi", [("dou_nitou_aikuchi",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 20, weight(0.2)
 | abundance(6) |difficulty(1)| hit_points(53)| body_armor(6)| spd_rtng(137)| shield_width(2)| shield_height(26),
 imodbits_shield
],
[
 "dou_nitou_wazamono_aikuchi", "dou_nitou_wazamono_aikuchi", [("dou_nitou_aikuchi",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 100, weight(0.23)
 | abundance(3) |difficulty(1)| hit_points(61)| body_armor(7)| spd_rtng(137)| shield_width(2)| shield_height(26),
 imodbits_shield
],
[
 "dou_nitou_namakura_kodachi", "dou_nitou_namakura_kodachi", [("dou_nitou_namakura_kodachi",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 10, weight(0.33)
 | abundance(9) |difficulty(1)| hit_points(54)| body_armor(6)| spd_rtng(136)| shield_width(2)| shield_height(25),
 imodbits_shield
],
[
 "dou_nitou_kodachi", "dou_nitou_kodachi", [("dou_nitou_kodachi",0)], 
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 35, weight(0.38)
 | abundance(6) |difficulty(1)| hit_points(55)| body_armor(6)| spd_rtng(135)| shield_width(2)| shield_height(26),
 imodbits_shield
],
[
 "dou_nitou_wazamono_kodachi", "dou_nitou_wazamono_kodachi", [("dou_nitou_wazamono_kodachi",0)], 
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 130, weight(0.41)
 | abundance(4) |difficulty(1)| hit_points(70)| body_armor(7)| spd_rtng(135)| shield_width(2)| shield_height(27),
 imodbits_shield
],
[
 "dou_nitou_benisigure", "dou_nitou_benisigure", [("dou_nitou_benisigure",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 430, weight(0.43)
 | abundance(2) |difficulty(2)| hit_points(85)| body_armor(9)| spd_rtng(135)| shield_width(2)| shield_height(26),
 imodbits_shield
],
[
 "dou_nitou_zangetsu", "dou_nitou_zangetsu", [("dou_nitou_zangetsu",0)], 
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 1500, weight(0.43)
 | abundance(1) |difficulty(2)| hit_points(115)| body_armor(12)| spd_rtng(134)| shield_width(2)| shield_height(28),
 imodbits_shield
],
[
 "dou_nitou_masamune", "dou_nitou_masamune", [("dou_nitou_masamune",0)],
 itp_type_shield, 
 itcf_carry_pistol_front_left, 4500, weight(0.44)
 | abundance(1) |difficulty(3)| hit_points(154)| body_armor(16)| spd_rtng(134)| shield_width(2)| shield_height(30),
 imodbits_shield
],
[
 "dou_nitou_namakura_wakizashi", "dou_nitou_namakura_wakizashi", [("dou_nitou_namakura_wakizashi",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 50, weight(0.53)
 | abundance(9) |difficulty(1)| hit_points(59)| body_armor(6)| spd_rtng(128)| shield_width(2)| shield_height(52),
 imodbits_shield
],
[
 "dou_nitou_cn_wakizashi_1", "dou_nitou_cn_wakizashi_1", [("dou_nitou_cn_wakizashi_1",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 175, weight(0.64)
 | abundance(6) |difficulty(1)| hit_points(75)| body_armor(7)| spd_rtng(127)| shield_width(2)| shield_height(53),
 imodbits_shield
],
[
 "dou_nitou_wakizashi", "dou_nitou_wakizashi", [("dou_nitou_wakizashi",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 215, weight(0.6)
 | abundance(6) |difficulty(1)| hit_points(83)| body_armor(8)| spd_rtng(128)| shield_width(2)| shield_height(51),
 imodbits_shield
],
[
 "dou_nitou_wazamono_wakizashi", "dou_nitou_wazamono_wakizashi", [("dou_nitou_wazamono_wakizashi",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 750, weight(0.6)
 | abundance(4) |difficulty(2)| hit_points(98)| body_armor(10)| spd_rtng(128)| shield_width(2)| shield_height(51),
 imodbits_shield
],
[
 "dou_nitou_cn_wakizashi_2", "dou_nitou_cn_wakizashi_2", [("dou_nitou_wazamono_wakizashi",0)],
 itp_type_shield| itp_merchandise, 
 itcf_carry_pistol_front_left, 2630, weight(0.68)
 | abundance(4) |difficulty(3)| hit_points(135)| body_armor(13)| spd_rtng(127)| shield_width(2)| shield_height(51),
 imodbits_shield
],
[
 "dou_nitou_mumei_katate_uchigatana", "dou_nitou_mumei_katate_uchigatana", [("dou_nitou_mumei_katate_uchigatana",0)],
 itp_type_shield| itp_merchandise,
 itcf_carry_pistol_front_left, 300, weight(0.88)
 | abundance(8) |difficulty(1)| hit_points(87)| body_armor(8)| spd_rtng(122)| shield_width(2)| shield_height(62),
 imodbits_shield
],
[
 "dou_nitou_ninjato", "dou_nitou_ninjato", [("dou_nitou_ninjato",0)],
 itp_type_shield,
 itcf_carry_pistol_front_left, 330, weight(1.0)
 | abundance(8) |difficulty(1)| hit_points(88)| body_armor(8)| spd_rtng(120)| shield_width(2)| shield_height(67),
 imodbits_shield
],
[
 "dou_nitou_izayoi", "dou_nitou_izayoi", [("dou_nitou_izayoi",0)],
 itp_type_shield,
 itcf_carry_pistol_front_left, 3500, weight(1.2)
 | abundance(2) |difficulty(3)| hit_points(158)| body_armor(15)| spd_rtng(116)| shield_width(2)| shield_height(72),
 imodbits_shield
],
[
 "dou_nitou_mumei_uchigatana", "dou_nitou_mumei_uchigatana", [("dou_nitou_mumei_uchigatana",0)],
 itp_type_shield| itp_merchandise,
 itcf_carry_pistol_front_left, 370, weight(1.4)
 | abundance(7) |difficulty(2)| hit_points(100)| body_armor(9)| spd_rtng(113)| shield_width(2)| shield_height(75),
 imodbits_shield
],
[
 "dou_nitou_oborotsukiyo", "dou_nitou_oborotsukiyo", [("dou_nitou_oborotsukiyo",0)],
 itp_type_shield| itp_merchandise,
 itcf_carry_pistol_front_left, 1230, weight(1.4)
 | abundance(6) |difficulty(2)| hit_points(122)| body_armor(11)| spd_rtng(115)| shield_width(2)| shield_height(66),
 imodbits_shield
],
[
 "dou_nitou_ginroga", "dou_nitou_ginroga", [("dou_nitou_ginroga",0)], 
 itp_type_shield| itp_merchandise,
 itcf_carry_pistol_front_left, 3500, weight(2.2)
 | abundance(1) |difficulty(3)| hit_points(165)| body_armor(15)| spd_rtng(108)| shield_width(2)| shield_height(65),
 imodbits_shield
]
]
