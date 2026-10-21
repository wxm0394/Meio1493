# -*- coding: utf-8 -*-
# GDE T0-1 (22 Japanese Classical Books & Food/Trade Goods + Missing Non-Firearm Meshes) & T0-3 (Arrow Tracers)
from header_items import *
speed_rating = spd_rtng


gde_t0_items = [
  ["gde_book_tactics", "Tale of Hogen (Tactics)", [('dou_book_1', 0)], 20, 0, 4000, weight(2.0), 0],
  ["gde_book_persuasion", "Composition of Tanka Poetry (Persuasion)", [('dou_book_2', 0)], 20, 0, 5000, weight(2.0), 0],
  ["gde_book_leadership", "A Biography of Shotoku Taishi (Leadership)", [('dou_book_3', 0)], 20, 0, 4200, weight(2.0), 0],
  ["gde_book_intelligence", "Nihon Shoki (Intelligence)", [('dou_book_4', 0)], 20, 0, 2900, weight(2.0), 0],
  ["gde_book_trade", "A Survey of Kinai and the Seven Roads (Trade)", [('dou_book_5', 0)], 20, 0, 3100, weight(2.0), 0],
  ["gde_book_weapon_mastery", "Kenjutsu Fundamentals (Weapon Master)", [('dou_book_6', 0)], 20, 0, 4200, weight(2.0), 0],
  ["gde_book_engineering", "Techniques of the Nanban (Engineering)", [('dou_book_7', 0)], 20, 0, 4000, weight(2.0), 0],
  ["gde_book_wound_treatment_reference", "Ishinpo (Wound Treatment)", [('dou_book_8', 0)], 20, 0, 3500, weight(2.0), 0],
  ["gde_book_training_reference", "Heiho Okigusho (Training)", [('dou_book_9', 0)], 20, 0, 3500, weight(2.0), 0],
  ["gde_book_surgery_reference", "Keiteki-Shu (Surgery)", [('dou_book_10', 0)], 20, 0, 3500, weight(2.0), 0],
  ["gde_leatherwork", "Lacquer Ware", [('dou_lacqer', 0)], 65547, 0, 220, weight(40.0)|abundance(90), 0],
  ["gde_ale", "Sake 1", [('dou_hyoutan', 0)], 33619979, 0, 120, weight(30.0)|abundance(70)|max_ammo(100), 0],
  ["gde_cheese", "Misoshiru", [('dou_misoshiru', 0)], 34144267, 0, 75, weight(12.0)|abundance(110)|head_armor(40)|max_ammo(60), 0],
  ["gde_honey", "Hoshi", [('dou_hoshiii', 0)], 34144267, 0, 220, weight(10.0)|abundance(110)|head_armor(40)|max_ammo(60), 0],
  ["gde_sausages", "Nigirimeshi ", [('dou_nigirimeshi', 0)], 34144267, 0, 85, weight(20.0)|abundance(110)|head_armor(40)|max_ammo(80), 0],
  ["gde_cabbages", "Mikan", [('dou_mikan', 0)], 34144267, 0, 30, weight(30.0)|abundance(110)|head_armor(40)|max_ammo(100), 0],
  ["gde_apples", "Umeboshi", [('dou_umeboshi', 0)], 34144267, 0, 44, weight(40.0)|abundance(110)|head_armor(40)|max_ammo(100), 0],
  ["gde_grain", "Brown Rice", [('spmibao', 0)], 33619979, 0, 30, weight(60.0)|abundance(110)|head_armor(40)|max_ammo(100), 0],
  ["gde_bread", "White Rice", [('dou_tawara1', 0)], 34144267, 0, 50, weight(60.0)|abundance(110)|head_armor(40)|max_ammo(100), 0],
  ["gde_chicken", "Wakame", [('dou_wakame', 0)], 34144267, 0, 95, weight(30.0)|abundance(110)|head_armor(40)|max_ammo(100), 0],
  ["gde_pork", "Daikon", [('dou_daikon1', 0)], 34144267, 0, 75, weight(30.0)|head_armor(70)|max_ammo(100), 0],
  ["gde_butter", "Miso", [('dou_miso', 0)], 34144267, 0, 150, weight(12.0)|abundance(110)|head_armor(40)|max_ammo(60), 0],
  ["gde_quest_ale", "Sake 2", [('dou_hyoutan', 0)], 11, 0, 31, weight(40.0)|abundance(70)|max_ammo(100), 0],
  ["gde_tidao", "Chinese Tidao", [('tidao', 0)], 140836868, 44754527496179200, 700, weight(3.25)|abundance(60)|hit_points(39936)|speed_rating(93)|weapon_length(143)|thrust_damage(39, 1)|swing_damage(39, 0), 8202],
  ["gde_heiyuankuic", "Zunari Kabuto 1", [('heiyuankuic', 0)], 65548, 0, 940, weight(4.0)|head_armor(41), 704643238],
  ["gde_heikui", "Horned Zunari Kabuto", [('heikui', 0)], 65548, 0, 990, weight(4.0)|head_armor(43), 704643238],
]
