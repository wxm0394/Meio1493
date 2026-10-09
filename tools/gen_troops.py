#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/gen_troops.py
S4 Alpha Troop Tree Generator
Generates T1~T4 balanced Sengoku troop trees for 6 kingdoms + micro-tunes Hosokawa.
Follows D1~D10:
- Keeps troop IDs unchanged (D3).
- Display names, items, stats, and upgrade chains are Japanese Sengoku 1493.
- Asian face keys and black hair constraints on all troops.
- Low cavalry ratio (only Ashikaga, Asakura, Ouchi have a single T4 cavalry; Rokkaku, Hatakeyama, Yamana have 0).
- Hands: nodachi limited to elite only.
- Unique non-blade non-spear weapon per faction.
"""

import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TROOPS_FILE = os.path.join(BASE_DIR, "module_troops.py")

TROOP_BLOCK = '''  # ============================================================================
  # S4: Kingdom 1 - Rokkaku Clan (南近江六角氏)
  # Tactics: Pure Infantry (Zero Cavalry), Spear Phalanx, Koga Ninja Infiltrators
  # Unique: Koga Shinobi with Throwing Daggers / Shuriken & Yari Phalanx
  # ============================================================================
  ["swadian_recruit","Rokkaku Ashigaru Recruit","Rokkaku Ashigaru Recruits",tf_guarantee_armor,0,0,fac_kingdom_1,
   [itm_gk_yari_bamboo_1,itm_stones,itm_onr_coarse_kosode_a,itm_onr_coarse_kosode_b,itm_gk_sugegasa_1,itm_onr_waraji_a,itm_onr_waraji_b],
   def_attrib|level(4),wp(40),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["swadian_militia","Rokkaku Yari Ashigaru","Rokkaku Yari Ashigaru",tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_1,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_kosode_a,itm_onr_kosode_b,itm_gk_jingasa_1,itm_gk_jingasa_2,itm_onr_kyahan,itm_onr_waraji_b],
   str_9|agi_7|int_4|cha_4|level(9),wp(65),knows_common|knows_ironflesh_1|knows_power_strike_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["swadian_skirmisher","Rokkaku Yumi Ashigaru","Rokkaku Yumi Ashigaru",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_1,
   [itm_gk_yumi_1,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_kosode_c,itm_onr_kosode_d,itm_gk_jingasa_1,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_9|int_4|cha_4|level(9),wp(60)|wp_archery(75),knows_common|knows_power_draw_1|knows_athletics_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["swadian_footman","Rokkaku Nobushi Jizamurai","Rokkaku Nobushi Jizamurais",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_1,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_onr_haramaki_dou_d,itm_onr_samurai_eboshi,itm_onr_happuri_eboshi,itm_onr_shino_suneate],
   str_11|agi_10|int_4|cha_4|level(14),wp(85),knows_common|knows_ironflesh_2|knows_power_strike_2|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["swadian_crossbowman","Rokkaku Koga Shinobi","Rokkaku Koga Shinobi",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_1,
   [itm_throwing_daggers,itm_throwing_daggers,itm_gk_tachi_1,itm_dagger,itm_onr_kosode_e,itm_onr_ori_eboshi,itm_onr_waraji_b,itm_onr_kyahan],
   str_11|agi_14|int_5|cha_5|level(15),wp(95)|wp_throwing(120),knows_common|knows_power_throw_3|knows_athletics_4|knows_ironflesh_2|knows_power_strike_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["swadian_infantry","Rokkaku Kannonji Spearman","Rokkaku Kannonji Spearmen",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_1,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_a,itm_onr_haramaki_dou_b,itm_gk_jingasa_3,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   str_12|agi_10|int_4|cha_4|level(15),wp_melee(95),knows_common|knows_ironflesh_3|knows_power_strike_2|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["swadian_sergeant","Rokkaku Yari Phalanx Master","Rokkaku Yari Phalanx Masters",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_1,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_3,itm_onr_haramaki_dout_a,itm_onr_haramaki_dout_b,itm_onr_kasa_jikoro_kabuto_2,itm_onr_shino_suneate_c],
   str_15|agi_12|int_5|cha_5|level(21),wp_melee(120),knows_common|knows_ironflesh_4|knows_power_strike_4|knows_athletics_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["swadian_sharpshooter","Rokkaku Koga Jonin","Rokkaku Koga Jonin",tf_guarantee_ranged|tf_guarantee_boots|tf_guarantee_armor,0,0,fac_kingdom_1,
   [itm_throwing_daggers,itm_throwing_daggers,itm_gk_tachi_3,itm_gk_tachi_4,itm_onr_hitatare,itm_onr_tateage_eboshi,itm_onr_kyahan,itm_onr_shino_suneate],
   str_14|agi_16|int_6|cha_6|level(22),wp(110)|wp_throwing(145),knows_common|knows_power_throw_4|knows_athletics_5|knows_ironflesh_3|knows_power_strike_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["swadian_man_at_arms","Rokkaku Veteran Samurai","Rokkaku Veteran Samurai",tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_1,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_3,itm_onr_haramaki_douo,itm_onr_kasa_jikoro_kabuto_3,itm_onr_shino_suneate_b],
   str_14|agi_12|int_5|cha_5|level(20),wp_melee(115),knows_common|knows_ironflesh_4|knows_power_strike_3|knows_athletics_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["swadian_knight","Rokkaku Hatamoto Master","Rokkaku Hatamoto Masters",tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_1,
   [itm_gk_tachi_4,itm_gk_fukuro_yari_2,itm_onr_o_yoroi_a,itm_onr_kasa_jikoro_kabuto_4,itm_onr_shino_suneate_d,itm_onr_kegutsu],
   str_17|agi_14|int_6|cha_6|level(25),wp_melee(135),knows_common|knows_ironflesh_5|knows_power_strike_5|knows_athletics_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["swadian_messenger","Rokkaku Messenger","Rokkaku Messengers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_kingdom_1,
   [itm_gk_tachi_1,itm_onr_kosode_a,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_15|int_4|cha_4|level(15),wp(80),knows_common|knows_athletics_5,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["swadian_deserter","Rokkaku Deserter","Rokkaku Deserters",tf_guarantee_armor,0,0,fac_deserters,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_coarse_kosode_a,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(9),wp(65),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["swadian_prison_guard","Rokkaku Prison Guard","Rokkaku Prison Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_1,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_gk_jingasa_3,itm_onr_shino_suneate],
   def_attrib|level(19),wp(105),knows_common|knows_shield_3|knows_ironflesh_3|knows_power_strike_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],
  ["swadian_castle_guard","Rokkaku Castle Guard","Rokkaku Castle Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_1,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_a,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   def_attrib|level(21),wp(115),knows_common|knows_shield_3|knows_ironflesh_4|knows_power_strike_4,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  # ============================================================================
  # S4: Kingdom 2 - Ashikaga Shogunate Exile (越中公方·正统幕府派)
  # Tactics: Cold region armor, Naginata Sohei, Jinbo retainers, 1 Elite Cav
  # Unique: Etchu Naginata Sohei (Great Naginata polearm)
  # ============================================================================
  ["vaegir_recruit","Ashikaga Ashigaru Recruit","Ashikaga Ashigaru Recruits",tf_guarantee_armor,0,0,fac_kingdom_2,
   [itm_gk_yari_bamboo_1,itm_hatchet,itm_onr_coarse_kosode_b,itm_onr_coarse_kosode_c,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(4),wp(40),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["vaegir_footman","Ashikaga Yari Ashigaru","Ashikaga Yari Ashigaru",tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_2,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_kosode_a,itm_gk_jingasa_1,itm_onr_kyahan,itm_onr_waraji_b],
   str_9|agi_7|int_4|cha_4|level(9),wp(65),knows_common|knows_ironflesh_1|knows_power_strike_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["vaegir_skirmisher","Ashikaga Yumi Ashigaru","Ashikaga Yumi Ashigaru",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_2,
   [itm_gk_yumi_1,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_kosode_b,itm_gk_jingasa_2,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_9|int_4|cha_4|level(9),wp(60)|wp_archery(75),knows_common|knows_power_draw_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["vaegir_veteran","Jinbo Kokujin Samurai","Jinbo Kokujin Samurai",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_2,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate],
   str_12|agi_10|int_4|cha_4|level(15),wp(95),knows_common|knows_ironflesh_3|knows_power_strike_3|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["vaegir_archer","Ashikaga Huntsman Bowman","Ashikaga Huntsman Bowmen",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_2,
   [itm_gk_yumi_3,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_kosode_e,itm_gk_jingasa_3,itm_onr_shino_suneate],
   str_10|agi_11|int_4|cha_4|level(14),wp(80)|wp_archery(95),knows_common|knows_power_draw_2|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["vaegir_infantry","Etchu Naginata Sohei","Etchu Naginata Sohei",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_2,
   [itm_gk_naginata_1,itm_gk_naginata_2,itm_gk_tachi_1,itm_gk_kimono_2_monk,itm_onr_haramaki_dou_d,itm_onr_happuri_eboshi,itm_onr_shino_suneate_b],
   str_13|agi_10|int_4|cha_4|level(16),wp_polearm(105)|wp_melee(95),knows_common|knows_ironflesh_3|knows_power_strike_3|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["vaegir_guard","Etchu Master Naginata Sohei","Etchu Master Naginata Sohei",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_2,
   [itm_gk_naginata_3,itm_gk_naginata_4,itm_gk_tachi_2,itm_onr_haramaki_dout_a,itm_onr_kasa_jikoro_kabuto_2,itm_onr_shino_suneate_c],
   str_16|agi_12|int_5|cha_5|level(22),wp_polearm(130)|wp_melee(115),knows_common|knows_ironflesh_5|knows_power_strike_4|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["vaegir_marksman","Hojozu Master Archer","Hojozu Master Archers",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_2,
   [itm_gk_yumi_2,itm_gk_arrows_2,itm_gk_tachi_2,itm_onr_haramaki_dou_b,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   str_13|agi_14|int_5|cha_5|level(21),wp(100)|wp_archery(130),knows_common|knows_power_draw_3|knows_ironflesh_3|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["vaegir_horseman","Hojozu Retainer","Hojozu Retainers",tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_2,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_douo,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   str_13|agi_12|int_5|cha_5|level(19),wp(105),knows_common|knows_ironflesh_3|knows_power_strike_3|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["vaegir_knight","Hojozu Gokoshu Cavalry","Hojozu Gokoshu Cavalry",tf_mounted|tf_guarantee_horse|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_2,
   [itm_gk_tachi_4,itm_gk_fukuro_yari_2,itm_onr_o_yoroi_c,itm_onr_kasa_jikoro_kabuto_3,itm_onr_shino_suneate_c,itm_onr_kegutsu,itm_onr_samurai_horse],
   str_17|agi_15|int_6|cha_6|level(25),wp(135),knows_common|knows_riding_4|knows_ironflesh_4|knows_power_strike_4|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["vaegir_messenger","Ashikaga Messenger","Ashikaga Messengers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_kingdom_2,
   [itm_gk_tachi_1,itm_onr_kosode_b,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_15|int_4|cha_4|level(15),wp(80),knows_common|knows_athletics_5,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["vaegir_deserter","Ashikaga Deserter","Ashikaga Deserters",tf_guarantee_armor,0,0,fac_deserters,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_coarse_kosode_b,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(9),wp(65),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["vaegir_prison_guard","Ashikaga Prison Guard","Ashikaga Prison Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_2,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_gk_jingasa_3,itm_onr_shino_suneate],
   def_attrib|level(19),wp(105),knows_common|knows_shield_3|knows_ironflesh_3|knows_power_strike_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],
  ["vaegir_castle_guard","Ashikaga Castle Guard","Ashikaga Castle Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_2,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_b,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   def_attrib|level(21),wp(115),knows_common|knows_shield_3|knows_ironflesh_4|knows_power_strike_4,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  # ============================================================================
  # S4: Kingdom 3 - Hatakeyama Clan (河内纪伊畠山氏)
  # Tactics: High Morale, Zealous Sohei, Saika Hunters, Pure Infantry (Zero Cav)
  # Unique: Negoroji Tetsubo Sohei (Iron mace / Spiked club blunt weapons)
  # ============================================================================
  ["khergit_tribesman","Hatakeyama Ashigaru Recruit","Hatakeyama Ashigaru Recruits",tf_guarantee_armor,0,0,fac_kingdom_3,
   [itm_gk_yari_bamboo_1,itm_club,itm_onr_coarse_kosode_a,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(4),wp(40),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["khergit_skirmisher","Hatakeyama Yumi Ashigaru","Hatakeyama Yumi Ashigaru",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_3,
   [itm_gk_yumi_1,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_kosode_d,itm_gk_jingasa_1,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_9|int_4|cha_4|level(9),wp(60)|wp_archery(75),knows_common|knows_power_draw_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["khergit_horseman","Yusa Assault Samurai","Yusa Assault Samurai",tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_3,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_a,itm_onr_happuri_eboshi,itm_onr_shino_suneate],
   str_13|agi_11|int_4|cha_4|level(15),wp(100),knows_common|knows_ironflesh_3|knows_power_strike_3|knows_athletics_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["khergit_horse_archer","Negoroji Tetsubo Sohei","Negoroji Tetsubo Sohei",tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_3,
   [itm_spiked_club,itm_mace_3,itm_gk_tachi_1,itm_gk_kimono_2_monk,itm_onr_haramaki_dou_d,itm_onr_samurai_eboshi,itm_onr_shino_suneate_b],
   str_15|agi_9|int_4|cha_4|level(16),wp_melee(105),knows_common|knows_ironflesh_4|knows_power_strike_4|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["khergit_veteran_horse_archer","Saika Elite Bowman","Saika Elite Bowmen",tf_guarantee_ranged|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_3,
   [itm_gk_yumi_2,itm_gk_arrows_2,itm_gk_tachi_2,itm_onr_haramaki_dout_b,itm_gk_jingasa_3,itm_onr_shino_suneate_c],
   str_14|agi_15|int_5|cha_5|level(22),wp(100)|wp_archery(135),knows_common|knows_power_draw_4|knows_ironflesh_3|knows_athletics_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["khergit_lancer","Hatakeyama Vanguard Master","Hatakeyama Vanguard Masters",tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_3,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_3,itm_onr_o_yoroi_b,itm_onr_kasa_jikoro_kabuto_2,itm_onr_shino_suneate_c],
   str_16|agi_13|int_5|cha_5|level(22),wp_melee(125),knows_common|knows_ironflesh_4|knows_power_strike_4|knows_athletics_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["khergit_messenger","Hatakeyama Messenger","Hatakeyama Messengers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_kingdom_3,
   [itm_gk_tachi_1,itm_onr_kosode_d,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_15|int_4|cha_4|level(15),wp(80),knows_common|knows_athletics_5,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["khergit_deserter","Hatakeyama Deserter","Hatakeyama Deserters",tf_guarantee_armor,0,0,fac_deserters,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_coarse_kosode_a,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(9),wp(65),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["khergit_prison_guard","Hatakeyama Prison Guard","Hatakeyama Prison Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_3,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_gk_jingasa_3,itm_onr_shino_suneate],
   def_attrib|level(19),wp(105),knows_common|knows_shield_3|knows_ironflesh_3|knows_power_strike_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],
  ["khergit_castle_guard","Hatakeyama Castle Guard","Hatakeyama Castle Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_3,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_a,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   def_attrib|level(21),wp(115),knows_common|knows_shield_3|knows_ironflesh_4|knows_power_strike_4,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  # ============================================================================
  # S4: Kingdom 4 - Asakura Clan (越前朝仓氏)
  # Tactics: Heavy slow infantry, Tachi units, Piercing Bowmen, 1 Vanguard Cav
  # Unique: Nodachi elite swordsman & Ichijodani Master Bowman (Heavy Yumi)
  # ============================================================================
  ["nord_recruit","Asakura Ashigaru Recruit","Asakura Ashigaru Recruits",tf_guarantee_armor,0,0,fac_kingdom_4,
   [itm_gk_yari_bamboo_1,itm_club,itm_onr_coarse_kosode_b,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(4),wp(40),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["nord_footman","Asakura Yari Ashigaru","Asakura Yari Ashigaru",tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_4,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_kosode_a,itm_gk_jingasa_1,itm_onr_kyahan,itm_onr_waraji_b],
   str_10|agi_7|int_4|cha_4|level(9),wp(65),knows_common|knows_ironflesh_2|knows_power_strike_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["nord_trained_footman","Asakura Jizamurai","Asakura Jizamurais",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_4,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_onr_samurai_eboshi,itm_onr_shino_suneate],
   str_12|agi_9|int_4|cha_4|level(14),wp(85),knows_common|knows_ironflesh_3|knows_power_strike_2|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["nord_warrior","Asakura Tachi Group","Asakura Tachi Groups",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_4,
   [itm_gk_tachi_2,itm_gk_tachi_3,itm_onr_haramaki_dou_b,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   str_14|agi_10|int_4|cha_4|level(16),wp_melee(105),knows_common|knows_ironflesh_3|knows_power_strike_3|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["nord_veteran","Ichijodani Hoko-shu","Ichijodani Hoko-shu",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_4,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_3,itm_gk_nodachi_1,itm_onr_o_yoroi_d,itm_onr_kasa_jikoro_kabuto_2,itm_onr_shino_suneate_c],
   str_16|agi_10|int_5|cha_5|level(21),wp_melee(125),knows_common|knows_ironflesh_5|knows_power_strike_4|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["nord_champion","Asakura Soteki Vanguard","Asakura Soteki Vanguard",tf_mounted|tf_guarantee_horse|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_4,
   [itm_gk_tachi_4,itm_gk_fukuro_yari_2,itm_onr_o_yoroi_f,itm_onr_kasa_jikoro_kabuto_5,itm_onr_shino_suneate_d,itm_onr_kegutsu,itm_onr_samurai_horse],
   str_18|agi_14|int_6|cha_6|level(25),wp(140),knows_common|knows_riding_4|knows_ironflesh_5|knows_power_strike_5|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["nord_huntsman","Asakura Yumi Ashigaru","Asakura Yumi Ashigaru",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_4,
   [itm_gk_yumi_1,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_kosode_c,itm_gk_jingasa_2,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_9|int_4|cha_4|level(9),wp(60)|wp_archery(75),knows_common|knows_power_draw_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["nord_archer","Asakura Yumi Samurai","Asakura Yumi Samurai",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_4,
   [itm_gk_yumi_3,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_haramaki_dou_d,itm_onr_samurai_eboshi,itm_onr_shino_suneate],
   str_11|agi_11|int_4|cha_4|level(15),wp(85)|wp_archery(95),knows_common|knows_power_draw_2|knows_ironflesh_2|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["nord_veteran_archer","Ichijodani Master Bowman","Ichijodani Master Bowmen",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_4,
   [itm_gk_yumi_2,itm_gk_arrows_2,itm_gk_tachi_3,itm_onr_haramaki_dout_a,itm_onr_kasa_jikoro_kabuto_4,itm_onr_shino_suneate_c],
   str_15|agi_13|int_5|cha_5|level(22),wp(105)|wp_archery(135),knows_common|knows_power_draw_4|knows_ironflesh_3|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["nord_messenger","Asakura Messenger","Asakura Messengers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_kingdom_4,
   [itm_gk_tachi_1,itm_onr_kosode_a,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_15|int_4|cha_4|level(15),wp(80),knows_common|knows_athletics_5,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["nord_deserter","Asakura Deserter","Asakura Deserters",tf_guarantee_armor,0,0,fac_deserters,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_coarse_kosode_b,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(9),wp(65),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["nord_prison_guard","Asakura Prison Guard","Asakura Prison Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_4,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_gk_jingasa_3,itm_onr_shino_suneate],
   def_attrib|level(19),wp(105),knows_common|knows_shield_3|knows_ironflesh_3|knows_power_strike_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],
  ["nord_castle_guard","Asakura Castle Guard","Asakura Castle Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_4,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_b,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   def_attrib|level(21),wp(115),knows_common|knows_shield_3|knows_ironflesh_4|knows_power_strike_4,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  # ============================================================================
  # S4: Kingdom 5 - Ouchi Clan (周防大内氏)
  # Tactics: Strong archery, Pirate marines, Sue vanguard cavalry on Deer horse
  # Unique: Ouchi Keigo-shu Marine (Axe + Javelin + Round Shield)
  # ============================================================================
  ["rhodok_tribesman","Ouchi Ashigaru Recruit","Ouchi Ashigaru Recruits",tf_guarantee_armor,0,0,fac_kingdom_5,
   [itm_gk_yari_bamboo_1,itm_hatchet,itm_onr_coarse_kosode_c,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(4),wp(40),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["rhodok_spearman","Ouchi Yari Ashigaru","Ouchi Yari Ashigaru",tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_5,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_kosode_b,itm_gk_jingasa_1,itm_onr_kyahan,itm_onr_waraji_b],
   str_9|agi_7|int_4|cha_4|level(9),wp(65),knows_common|knows_ironflesh_1|knows_power_strike_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["rhodok_trained_spearman","Ouchi Keigo-shu Marine","Ouchi Keigo-shu Marines",tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_5,
   [itm_hatchet,itm_javelin,itm_gk_tachi_1,itm_tab_shield_round_a,itm_onr_haramaki_dou_c,itm_gk_jingasa_2,itm_onr_kyahan,itm_onr_waraji_b],
   str_12|agi_12|int_4|cha_4|level(15),wp(90)|wp_throwing(110),knows_common|knows_power_throw_3|knows_ironflesh_2|knows_power_strike_2|knows_shield_2|knows_athletics_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["rhodok_veteran_spearman","Ouchi Samurai","Ouchi Samurai",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_5,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_b,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate],
   str_13|agi_10|int_4|cha_4|level(16),wp(95),knows_common|knows_ironflesh_3|knows_power_strike_3|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["rhodok_sergeant","Ouchi Kango Elite Guard","Ouchi Kango Elite Guards",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_5,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_3,itm_onr_o_yoroi_g,itm_onr_kasa_jikoro_kabuto_2,itm_onr_shino_suneate_c],
   str_15|agi_12|int_5|cha_5|level(21),wp_melee(120),knows_common|knows_ironflesh_4|knows_power_strike_4|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["rhodok_crossbowman","Ouchi Yumi Ashigaru","Ouchi Yumi Ashigaru",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_5,
   [itm_gk_yumi_1,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_kosode_d,itm_gk_jingasa_1,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_9|int_4|cha_4|level(9),wp(60)|wp_archery(80),knows_common|knows_power_draw_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["rhodok_trained_crossbowman","Ouchi Yumi Samurai","Ouchi Yumi Samurai",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_5,
   [itm_gk_yumi_3,itm_gk_arrows_1,itm_gk_tachi_2,itm_onr_haramaki_dou_d,itm_onr_samurai_eboshi,itm_onr_shino_suneate],
   str_11|agi_12|int_4|cha_4|level(15),wp(85)|wp_archery(105),knows_common|knows_power_draw_2|knows_ironflesh_2|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["rhodok_veteran_crossbowman","Ouchi Master Bowman","Ouchi Master Bowmen",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_5,
   [itm_gk_yumi_2,itm_gk_arrows_2,itm_gk_tachi_3,itm_onr_haramaki_dout_a,itm_onr_kasa_jikoro_kabuto_3,itm_onr_shino_suneate_c],
   str_13|agi_15|int_5|cha_5|level(21),wp(100)|wp_archery(135),knows_common|knows_power_draw_4|knows_ironflesh_3|knows_athletics_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["rhodok_sharpshooter","Sue Vanguard Cavalry","Sue Vanguard Cavalry",tf_mounted|tf_guarantee_horse|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_5,
   [itm_gk_tachi_4,itm_gk_fukuro_yari_2,itm_onr_o_yoroi_h,itm_onr_kasa_jikoro_kabuto_5,itm_onr_shino_suneate_d,itm_onr_kegutsu,itm_onr_deer_warhorse],
   str_18|agi_16|int_6|cha_6|level(25),wp(140),knows_common|knows_riding_5|knows_ironflesh_5|knows_power_strike_4|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["rhodok_messenger","Ouchi Messenger","Ouchi Messengers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_kingdom_5,
   [itm_gk_tachi_1,itm_onr_kosode_b,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_15|int_4|cha_4|level(15),wp(80),knows_common|knows_athletics_5,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["rhodok_deserter","Ouchi Deserter","Ouchi Deserters",tf_guarantee_armor,0,0,fac_deserters,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_coarse_kosode_c,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(9),wp(65),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["rhodok_prison_guard","Ouchi Prison Guard","Ouchi Prison Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_5,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_gk_jingasa_3,itm_onr_shino_suneate],
   def_attrib|level(19),wp(105),knows_common|knows_shield_3|knows_ironflesh_3|knows_power_strike_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],
  ["rhodok_castle_guard","Ouchi Castle Guard","Ouchi Castle Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_5,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_b,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   def_attrib|level(21),wp(115),knows_common|knows_shield_3|knows_ironflesh_4|knows_power_strike_4,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  # ============================================================================
  # S4: Kingdom 6 - Yamana Clan (但马山名氏)
  # Tactics: High Defense, Board Shieldmen, Inaba Huntsmen, Pure Infantry (Zero Cav)
  # Unique: Tajima Iron Shieldman (Board Shield + Spiked Mace / Pick)
  # ============================================================================
  ["sarranid_recruit","Yamana Ashigaru Recruit","Yamana Ashigaru Recruits",tf_guarantee_armor,0,0,fac_kingdom_6,
   [itm_gk_yari_bamboo_1,itm_club,itm_onr_coarse_kosode_a,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(4),wp(40),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["sarranid_footman","Yamana Yari Ashigaru","Yamana Yari Ashigaru",tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_6,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_kosode_c,itm_gk_jingasa_1,itm_onr_kyahan,itm_onr_waraji_b],
   str_10|agi_7|int_4|cha_4|level(9),wp(65),knows_common|knows_ironflesh_2|knows_power_strike_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["sarranid_veteran_footman","Tajima Jizamurai","Tajima Jizamurais",tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_onr_samurai_eboshi,itm_onr_shino_suneate],
   str_12|agi_9|int_4|cha_4|level(14),wp(85),knows_common|knows_ironflesh_3|knows_power_strike_2|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["sarranid_infantry","Tajima Iron Shieldman","Tajima Iron Shieldmen",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_spiked_mace,itm_fighting_pick,itm_gk_tachi_1,itm_tab_shield_pavise_a,itm_onr_haramaki_dou_a,itm_gk_jingasa_3,itm_onr_shino_suneate_b],
   str_14|agi_9|int_4|cha_4|level(16),wp_melee(95),knows_common|knows_ironflesh_4|knows_power_strike_3|knows_shield_3|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["sarranid_guard","Takeda Mountain Samurai","Takeda Mountain Samurai",tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_3,itm_onr_haramaki_dout_b,itm_onr_kasa_jikoro_kabuto_2,itm_onr_shino_suneate_c],
   str_16|agi_10|int_5|cha_5|level(21),wp_melee(120),knows_common|knows_ironflesh_5|knows_power_strike_4|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["sarranid_skirmisher","Inaba Huntsman Bowman","Inaba Huntsman Bowmen",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots,0,0,fac_kingdom_6,
   [itm_gk_yumi_1,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_kosode_e,itm_gk_jingasa_2,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_9|int_4|cha_4|level(9),wp(60)|wp_archery(75),knows_common|knows_power_draw_1,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],

  ["sarranid_archer","Inaba Trained Bowman","Inaba Trained Bowmen",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_gk_yumi_3,itm_gk_arrows_1,itm_gk_tachi_1,itm_onr_haramaki_dou_d,itm_onr_samurai_eboshi,itm_onr_shino_suneate],
   str_11|agi_11|int_4|cha_4|level(15),wp(80)|wp_archery(100),knows_common|knows_power_draw_2|knows_ironflesh_2|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["sarranid_master_archer","Inaba Master Bowman","Inaba Master Bowmen",tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_gk_yumi_2,itm_gk_arrows_2,itm_gk_tachi_2,itm_onr_haramaki_douo,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_c],
   str_13|agi_14|int_5|cha_5|level(21),wp(95)|wp_archery(130),knows_common|knows_power_draw_3|knows_ironflesh_3|knows_athletics_2,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["sarranid_horseman","Yamana Veteran Defender","Yamana Veteran Defenders",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_gk_tachi_3,itm_gk_fukuro_yari_2,itm_tab_shield_pavise_a,itm_onr_haramaki_dout_b,itm_onr_kasa_jikoro_kabuto_2,itm_onr_shino_suneate_c],
   str_15|agi_11|int_5|cha_5|level(20),wp_melee(115),knows_common|knows_ironflesh_4|knows_power_strike_4|knows_shield_3|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["sarranid_mamluke","Yamana Master Defender","Yamana Master Defenders",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_gk_tachi_4,itm_gk_fukuro_yari_2,itm_tab_shield_pavise_b,itm_onr_o_yoroi_f,itm_onr_kasa_jikoro_kabuto_3,itm_onr_shino_suneate_c],
   str_17|agi_11|int_5|cha_5|level(25),wp_melee(130),knows_common|knows_ironflesh_5|knows_power_strike_5|knows_shield_4|knows_athletics_1,japanese_man_face_samurai_1,japanese_man_face_samurai_2],

  ["sarranid_messenger","Yamana Messenger","Yamana Messengers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_kingdom_6,
   [itm_gk_tachi_1,itm_onr_kosode_c,itm_onr_kyahan,itm_onr_waraji_b],
   str_8|agi_15|int_4|cha_4|level(15),wp(80),knows_common|knows_athletics_5,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["sarranid_deserter","Yamana Deserter","Yamana Deserters",tf_guarantee_armor,0,0,fac_deserters,
   [itm_gk_fukuro_yari_1,itm_gk_tachi_1,itm_onr_coarse_kosode_a,itm_gk_sugegasa_1,itm_onr_waraji_a],
   def_attrib|level(9),wp(65),knows_common,japanese_man_face_ashigaru_1,japanese_man_face_ashigaru_2],
  ["sarranid_prison_guard","Yamana Prison Guard","Yamana Prison Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_c,itm_gk_jingasa_3,itm_onr_shino_suneate],
   def_attrib|level(19),wp(105),knows_common|knows_shield_3|knows_ironflesh_3|knows_power_strike_3,japanese_man_face_samurai_1,japanese_man_face_samurai_2],
  ["sarranid_castle_guard","Yamana Castle Guard","Yamana Castle Guards",tf_guarantee_shield|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_kingdom_6,
   [itm_gk_fukuro_yari_2,itm_gk_tachi_2,itm_onr_haramaki_dou_b,itm_onr_kasa_jikoro_kabuto,itm_onr_shino_suneate_b],
   def_attrib|level(21),wp(115),knows_common|knows_shield_3|knows_ironflesh_4|knows_power_strike_4,japanese_man_face_samurai_1,japanese_man_face_samurai_2],
'''

UPGRADES_BLOCK = '''# ==============================================================================
# S4: Kingdom 1 ~ 6 Japanese Troop Tree Upgrades
# ==============================================================================
# Kingdom 1: Rokkaku Clan
upgrade2(troops,"swadian_recruit","swadian_militia","swadian_skirmisher")
upgrade2(troops,"swadian_militia","swadian_footman","swadian_infantry")
upgrade(troops,"swadian_skirmisher","swadian_crossbowman")
upgrade(troops,"swadian_footman","swadian_man_at_arms")
upgrade(troops,"swadian_infantry","swadian_sergeant")
upgrade(troops,"swadian_crossbowman","swadian_sharpshooter")
upgrade(troops,"swadian_man_at_arms","swadian_knight")

# Kingdom 2: Ashikaga Shogunate Exile
upgrade2(troops,"vaegir_recruit","vaegir_footman","vaegir_skirmisher")
upgrade2(troops,"vaegir_footman","vaegir_veteran","vaegir_infantry")
upgrade(troops,"vaegir_skirmisher","vaegir_archer")
upgrade(troops,"vaegir_veteran","vaegir_horseman")
upgrade(troops,"vaegir_infantry","vaegir_guard")
upgrade(troops,"vaegir_archer","vaegir_marksman")
upgrade(troops,"vaegir_horseman","vaegir_knight")

# Kingdom 3: Hatakeyama Clan
upgrade(troops,"khergit_tribesman","khergit_skirmisher")
upgrade2(troops,"khergit_skirmisher","khergit_horseman","khergit_horse_archer")
upgrade(troops,"khergit_horseman","khergit_lancer")
upgrade(troops,"khergit_horse_archer","khergit_veteran_horse_archer")

# Kingdom 4: Asakura Clan
upgrade2(troops,"nord_recruit","nord_footman","nord_huntsman")
upgrade(troops,"nord_footman","nord_trained_footman")
upgrade(troops,"nord_trained_footman","nord_warrior")
upgrade(troops,"nord_warrior","nord_veteran")
upgrade(troops,"nord_veteran","nord_champion")
upgrade(troops,"nord_huntsman","nord_archer")
upgrade(troops,"nord_archer","nord_veteran_archer")

# Kingdom 5: Ouchi Clan
upgrade2(troops,"rhodok_tribesman","rhodok_spearman","rhodok_crossbowman")
upgrade(troops,"rhodok_spearman","rhodok_trained_spearman")
upgrade(troops,"rhodok_trained_spearman","rhodok_veteran_spearman")
upgrade2(troops,"rhodok_veteran_spearman","rhodok_sergeant","rhodok_sharpshooter")
upgrade(troops,"rhodok_crossbowman","rhodok_trained_crossbowman")
upgrade(troops,"rhodok_trained_crossbowman","rhodok_veteran_crossbowman")

# Kingdom 6: Yamana Clan
upgrade2(troops,"sarranid_recruit","sarranid_footman","sarranid_skirmisher")
upgrade2(troops,"sarranid_footman","sarranid_veteran_footman","sarranid_infantry")
upgrade(troops,"sarranid_skirmisher","sarranid_archer")
upgrade(troops,"sarranid_veteran_footman","sarranid_guard")
upgrade(troops,"sarranid_infantry","sarranid_horseman")
upgrade(troops,"sarranid_archer","sarranid_master_archer")
upgrade(troops,"sarranid_horseman","sarranid_mamluke")
'''

def apply_generation():
    with open(TROOPS_FILE, "r") as f:
        content = f.read()

    # 1. Replace troop definitions between swadian_recruit and hosokawa_ashigaru_recruit
    start_match = re.search(r'([ \t]*\["swadian_recruit",.+)', content)
    end_match = re.search(r'([ \t]*# S4: Hosokawa Clan Troop Tree)', content)
    if not start_match or not end_match:
        print("ERROR: Could not find start or end bounds for kingdom 1~6 troops!")
        sys.exit(1)

    start_pos = start_match.start()
    end_pos = end_match.start()

    new_content = content[:start_pos] + TROOP_BLOCK.strip() + "\n\n  " + content[end_pos:]

    # 2. Update Hosokawa Hatamoto Cavalry horse to itm_onr_dragon_warhorse
    new_content = new_content.replace(
        'itm_hunter,itm_warhorse',
        'itm_onr_dragon_warhorse'
    )
    new_content = new_content.replace(
        'itm_hunter, itm_warhorse',
        'itm_onr_dragon_warhorse'
    )

    # 3. Replace upgrade lines between upgrade(troops,"swadian_recruit"... and upgrade(troops,"looter","bandit")
    upg_start = re.search(r'upgrade2?\(troops,"swadian_recruit",', new_content)
    upg_end = re.search(r'upgrade\(troops,"looter",', new_content)
    if not upg_start or not upg_end:
        print("ERROR: Could not find upgrade lines bounds!")
        sys.exit(1)

    upg_start_pos = upg_start.start()
    upg_end_pos = upg_end.start()

    final_content = new_content[:upg_start_pos] + UPGRADES_BLOCK.strip() + "\n\n" + new_content[upg_end_pos:]

    with open(TROOPS_FILE, "w") as f:
        f.write(final_content)

    print("SUCCESS: module_troops.py updated with S4 Alpha Japanese Troop Trees!")

if __name__ == "__main__":
    apply_generation()
