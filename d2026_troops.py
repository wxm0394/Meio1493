# -*- coding: utf-8 -*-
from header_common import *
from header_troops import *
from header_skills import *
from module_troops import (
    wp, wp_melee, wp_archery, def_attrib, level, lord_attrib, reserved,
    knight_attrib_5, knight_attrib_4, knight_attrib_3,
    knight_skills_5, knight_skills_4, knight_skills_3,
    knows_trainer_6, knows_trainer_4, knows_trainer_3, knows_trainer_2,
    knows_common, knows_riding_2, knows_riding_4, knows_riding_5,
    knows_ironflesh_1, knows_power_strike_1,
    knows_ironflesh_2, knows_power_strike_2, knows_athletics_1,
    knows_ironflesh_3, knows_power_strike_3, knows_athletics_2, knows_shield_1,
    knows_ironflesh_4, knows_power_strike_4, knows_athletics_3, knows_shield_2,
    knows_ironflesh_5, knows_power_strike_5, knows_athletics_4, knows_shield_3,
    knows_power_draw_2, knows_power_draw_3, knows_power_draw_4,
    str_8, str_10, str_11, str_12, str_13, str_14, str_15, str_17, str_20, str_21,
    agi_7, agi_9, agi_10, agi_11, agi_12, agi_13, agi_15, agi_17, agi_18,
    int_4, int_5, int_6, int_7,
    cha_4, cha_5, cha_6, cha_7,
    japanese_man_face_1, japanese_man_face_2,
    japanese_man_face_samurai_1, japanese_man_face_samurai_2,
    japanese_man_face_ashigaru_1, japanese_man_face_ashigaru_2,
    woman_face_1, woman_face_2
)
from ID_factions import fac_neutral

new_troops = {
  "trp_town_23_seneschal":   ["town_23_seneschal", "Town_Seneschal", "{!}Town_1_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_coarse_tunic", "itm_leather_boots"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_49_seneschal":   ["castle_49_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_50_seneschal":   ["castle_50_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_51_seneschal":   ["castle_51_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_52_seneschal":   ["castle_52_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_53_seneschal":   ["castle_53_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_54_seneschal":   ["castle_54_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_55_seneschal":   ["castle_55_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_56_seneschal":   ["castle_56_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_57_seneschal":   ["castle_57_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_58_seneschal":   ["castle_58_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_59_seneschal":   ["castle_59_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_60_seneschal":   ["castle_60_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_61_seneschal":   ["castle_61_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_62_seneschal":   ["castle_62_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_63_seneschal":   ["castle_63_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_64_seneschal":   ["castle_64_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_65_seneschal":   ["castle_65_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_66_seneschal":   ["castle_66_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_67_seneschal":   ["castle_67_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_68_seneschal":   ["castle_68_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_69_seneschal":   ["castle_69_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_castle_70_seneschal":   ["castle_70_seneschal", "Castle_Seneschal", "{!}Castle_20_Seneschal", 4112, 0, 0, "fac_neutral", ["itm_padded_leather", "itm_woolen_hose"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_town_23_arena_master":   ["town_23_arena_master", "Tournament_Master", "{!}Tournament_Master", 32784, 3408040, 0, "fac_commoners", ["itm_coarse_tunic", "itm_hide_boots"], def_attrib|level(2), wp(20), 0, 34359738369, 1315051091194281984],
  "trp_town_23_armorer":   ["town_23_armorer", "Armorer", "{!}Armorer", 36880, 0, 0, "fac_commoners", ["itm_linen_tunic", "itm_leather_boots"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_town_23_weaponsmith":   ["town_23_weaponsmith", "Weaponsmith", "{!}Weaponsmith", 36881, 0, 0, "fac_commoners", ["itm_linen_tunic", "itm_hide_boots", "itm_straw_hat"], def_attrib|level(2), wp(20), 0, 65, 0],
  "trp_town_23_tavernkeeper":   ["town_23_tavernkeeper", "Tavern_Keeper", "{!}Tavern_Keeper", 32784, 589946, 0, "fac_commoners", ["itm_leather_apron", "itm_wrapping_boots"], def_attrib|level(2), wp(20), 0, 0, 0],
  "trp_town_23_merchant":   ["town_23_merchant", "Merchant", "{!}Merchant", 36880, 589969, 0, "fac_commoners", ["itm_leather_apron", "itm_leather_boots"], def_attrib|level(2), wp(20), 0, 17179869185, 1315051091194281984],
  "trp_town_23_horse_merchant":   ["town_23_horse_merchant", "Horse_Merchant", "{!}Town_23_Horse_Merchant", 36881, 0, 0, "fac_commoners", ["itm_blue_dress", "itm_blue_hose", "itm_female_hood"], def_attrib|level(2), wp(20), 0, 65, 0],
  "trp_town_23_mayor":   ["town_23_mayor", "Guild_Master", "{!}Guild_Master", 32784, 0, 0, "fac_neutral", ["itm_courtly_outfit", "itm_leather_boots"], def_attrib|level(2), wp(20), 0, 34359738369, 1315051091194281984],
  "trp_village_111_elder":   ["village_111_elder", "Village_Elder", "{!}village_1_elder", 36880, 0, 0, "fac_commoners", ["itm_robe", "itm_wrapping_boots"], def_attrib|level(2), wp(20), 0, 55834574849, 1315051091194281984],
  "trp_village_112_elder":   ["village_112_elder", "Village_Elder", "{!}village_1_elder", 36880, 0, 0, "fac_commoners", ["itm_robe", "itm_wrapping_boots"], def_attrib|level(2), wp(20), 0, 55834574849, 1315051091194281984],
  "trp_town_23_master_craftsman":   ["town_23_master_craftsman", "{!}Town_23_Craftsman", "{!}Town_1_Craftsman", 4112, 0, 0, "fac_neutral", ["itm_leather_apron", "itm_leather_boots"], def_attrib|level(2), wp(20), 0, 973890195, 5110937085766973155],
  "trp_temp_array_x":   ["temp_array_x", "{!}temp_array_x", "{!}temp_array_x", 48, 0, 0, "fac_neutral", [], def_attrib|level(18), wp(60), 0, 0, 0],
  "trp_temp_array_y":   ["temp_array_y", "{!}temp_array_y", "{!}temp_array_y", 48, 0, 0, "fac_neutral", [], def_attrib|level(18), wp(60), 0, 0, 0],
  "trp_temp_array_lock":   ["temp_array_lock", "{!}temp_array_lock", "{!}temp_array_lock", 48, 0, 0, "fac_neutral", [], def_attrib|level(18), wp(60), 0, 0, 0],
  "trp_temp_array_sort":   ["temp_array_sort", "{!}temp_array_sort", "{!}temp_array_sort", 48, 0, 0, "fac_neutral", [], def_attrib|level(18), wp(60), 0, 0, 0],
  "trp_dplmc_pool_2":   ["dplmc_pool_2", "DPLMC_Loot_Pool_2", "DPLMC_Loot_Pool_2", 16, 0, 0, "fac_commoners", [], def_attrib|level(0), wp(0), 0, 0, 0],
  "trp_dplmc_pool_3":   ["dplmc_pool_3", "DPLMC_Loot_Pool_3", "DPLMC_Loot_Pool_3", 16, 0, 0, "fac_commoners", [], def_attrib|level(0), wp(0), 0, 0, 0],
  "trp_cstm_custom_troop_4_0_0_0":   ["cstm_custom_troop_4_0_0_0", "Unit_A", "Unit_A", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_1_0":   ["cstm_custom_troop_4_0_1_0", "Unit_B1", "Unit_B1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_2_0":   ["cstm_custom_troop_4_0_2_0", "Unit_B2", "Unit_B2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_3_0":   ["cstm_custom_troop_4_0_3_0", "Unit_C1", "Unit_C1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_4_0":   ["cstm_custom_troop_4_0_4_0", "Unit_C2", "Unit_C2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_5_0":   ["cstm_custom_troop_4_0_5_0", "Unit_C3", "Unit_C3", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_6_0":   ["cstm_custom_troop_4_0_6_0", "Unit_C4", "Unit_C4", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_7_0":   ["cstm_custom_troop_4_0_7_0", "Unit_D1", "Unit_D1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_8_0":   ["cstm_custom_troop_4_0_8_0", "Unit_D2", "Unit_D2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_9_0":   ["cstm_custom_troop_4_0_9_0", "Unit_D3", "Unit_D3", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_10_0":   ["cstm_custom_troop_4_0_10_0", "Unit_D4", "Unit_D4", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_11_0":   ["cstm_custom_troop_4_0_11_0", "Unit_D5", "Unit_D5", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_12_0":   ["cstm_custom_troop_4_0_12_0", "Unit_D6", "Unit_D6", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_13_0":   ["cstm_custom_troop_4_0_13_0", "Unit_E1", "Unit_E1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_14_0":   ["cstm_custom_troop_4_0_14_0", "Unit_E2", "Unit_E2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_15_0":   ["cstm_custom_troop_4_0_15_0", "Unit_E3", "Unit_E3", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_16_0":   ["cstm_custom_troop_4_0_16_0", "Unit_E4", "Unit_E4", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_17_0":   ["cstm_custom_troop_4_0_17_0", "Unit_E5", "Unit_E5", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_18_0":   ["cstm_custom_troop_4_0_18_0", "Unit_E6", "Unit_E6", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_19_0":   ["cstm_custom_troop_4_0_19_0", "Unit_F1", "Unit_F1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_20_0":   ["cstm_custom_troop_4_0_20_0", "Unit_F2", "Unit_F2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_0_21_0":   ["cstm_custom_troop_4_0_21_0", "Unit_F3", "Unit_F3", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_4_1_0_0":   ["cstm_custom_troop_4_1_0_0", "Unit_A", "Unit_A", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_1_0":   ["cstm_custom_troop_4_1_1_0", "Unit_B1", "Unit_B1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_2_0":   ["cstm_custom_troop_4_1_2_0", "Unit_B2", "Unit_B2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_3_0":   ["cstm_custom_troop_4_1_3_0", "Unit_C1", "Unit_C1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_4_0":   ["cstm_custom_troop_4_1_4_0", "Unit_C2", "Unit_C2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_5_0":   ["cstm_custom_troop_4_1_5_0", "Unit_C3", "Unit_C3", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_6_0":   ["cstm_custom_troop_4_1_6_0", "Unit_C4", "Unit_C4", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_7_0":   ["cstm_custom_troop_4_1_7_0", "Unit_D1", "Unit_D1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_8_0":   ["cstm_custom_troop_4_1_8_0", "Unit_D2", "Unit_D2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_9_0":   ["cstm_custom_troop_4_1_9_0", "Unit_D3", "Unit_D3", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_10_0":   ["cstm_custom_troop_4_1_10_0", "Unit_D4", "Unit_D4", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_11_0":   ["cstm_custom_troop_4_1_11_0", "Unit_D5", "Unit_D5", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_12_0":   ["cstm_custom_troop_4_1_12_0", "Unit_D6", "Unit_D6", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_13_0":   ["cstm_custom_troop_4_1_13_0", "Unit_E1", "Unit_E1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_14_0":   ["cstm_custom_troop_4_1_14_0", "Unit_E2", "Unit_E2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_15_0":   ["cstm_custom_troop_4_1_15_0", "Unit_E3", "Unit_E3", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_16_0":   ["cstm_custom_troop_4_1_16_0", "Unit_E4", "Unit_E4", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_17_0":   ["cstm_custom_troop_4_1_17_0", "Unit_E5", "Unit_E5", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_18_0":   ["cstm_custom_troop_4_1_18_0", "Unit_E6", "Unit_E6", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_19_0":   ["cstm_custom_troop_4_1_19_0", "Unit_F1", "Unit_F1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_20_0":   ["cstm_custom_troop_4_1_20_0", "Unit_F2", "Unit_F2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_1_21_0":   ["cstm_custom_troop_4_1_21_0", "Unit_F3", "Unit_F3", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_4_end":   ["cstm_custom_troop_4_end", "cstm_custom_troop_4_end", "cstm_custom_troop_4_end", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_cstm_custom_troop_5_0_0_0":   ["cstm_custom_troop_5_0_0_0", "Unit_A1", "Unit_A1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_1_0":   ["cstm_custom_troop_5_0_1_0", "Unit_B1", "Unit_B1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_2_0":   ["cstm_custom_troop_5_0_2_0", "Unit_C1", "Unit_C1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_3_0":   ["cstm_custom_troop_5_0_3_0", "Unit_C2", "Unit_C2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_4_0":   ["cstm_custom_troop_5_0_4_0", "Unit_D1", "Unit_D1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_5_0":   ["cstm_custom_troop_5_0_5_0", "Unit_D2", "Unit_D2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_6_0":   ["cstm_custom_troop_5_0_6_0", "Unit_D3", "Unit_D3", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_7_0":   ["cstm_custom_troop_5_0_7_0", "Unit_E1", "Unit_E1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_8_0":   ["cstm_custom_troop_5_0_8_0", "Unit_E2", "Unit_E2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_0_9_0":   ["cstm_custom_troop_5_0_9_0", "Unit_E3", "Unit_E3", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_5_1_0_0":   ["cstm_custom_troop_5_1_0_0", "Unit_A1", "Unit_A1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_1_0":   ["cstm_custom_troop_5_1_1_0", "Unit_B1", "Unit_B1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_2_0":   ["cstm_custom_troop_5_1_2_0", "Unit_C1", "Unit_C1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_3_0":   ["cstm_custom_troop_5_1_3_0", "Unit_C2", "Unit_C2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_4_0":   ["cstm_custom_troop_5_1_4_0", "Unit_D1", "Unit_D1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_5_0":   ["cstm_custom_troop_5_1_5_0", "Unit_D2", "Unit_D2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_6_0":   ["cstm_custom_troop_5_1_6_0", "Unit_D3", "Unit_D3", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_7_0":   ["cstm_custom_troop_5_1_7_0", "Unit_E1", "Unit_E1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_8_0":   ["cstm_custom_troop_5_1_8_0", "Unit_E2", "Unit_E2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_1_9_0":   ["cstm_custom_troop_5_1_9_0", "Unit_E3", "Unit_E3", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_5_end":   ["cstm_custom_troop_5_end", "cstm_custom_troop_5_end", "cstm_custom_troop_5_end", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_cstm_custom_troop_6_0_0_0":   ["cstm_custom_troop_6_0_0_0", "Unit_A1", "Unit_A1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_6_0_1_0":   ["cstm_custom_troop_6_0_1_0", "Unit_B1", "Unit_B1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_6_0_2_0":   ["cstm_custom_troop_6_0_2_0", "Unit_C1", "Unit_C1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_6_0_3_0":   ["cstm_custom_troop_6_0_3_0", "Unit_C2", "Unit_C2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_6_0_4_0":   ["cstm_custom_troop_6_0_4_0", "Unit_D1", "Unit_D1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_6_0_5_0":   ["cstm_custom_troop_6_0_5_0", "Unit_D2", "Unit_D2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_6_1_0_0":   ["cstm_custom_troop_6_1_0_0", "Unit_A1", "Unit_A1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_6_1_1_0":   ["cstm_custom_troop_6_1_1_0", "Unit_B1", "Unit_B1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_6_1_2_0":   ["cstm_custom_troop_6_1_2_0", "Unit_C1", "Unit_C1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_6_1_3_0":   ["cstm_custom_troop_6_1_3_0", "Unit_C2", "Unit_C2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_6_1_4_0":   ["cstm_custom_troop_6_1_4_0", "Unit_D1", "Unit_D1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_6_1_5_0":   ["cstm_custom_troop_6_1_5_0", "Unit_D2", "Unit_D2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_6_end":   ["cstm_custom_troop_6_end", "cstm_custom_troop_6_end", "cstm_custom_troop_6_end", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_cstm_custom_troop_7_0_0_0":   ["cstm_custom_troop_7_0_0_0", "Unit_A", "Unit_A", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_0_1_0":   ["cstm_custom_troop_7_0_1_0", "Unit_B1", "Unit_B1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_0_2_0":   ["cstm_custom_troop_7_0_2_0", "Unit_B2", "Unit_B2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_0_3_0":   ["cstm_custom_troop_7_0_3_0", "Unit_C1", "Unit_C1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_0_4_0":   ["cstm_custom_troop_7_0_4_0", "Unit_C2", "Unit_C2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_0_5_0":   ["cstm_custom_troop_7_0_5_0", "Unit_D1", "Unit_D1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_0_6_0":   ["cstm_custom_troop_7_0_6_0", "Unit_D2", "Unit_D2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_0_7_0":   ["cstm_custom_troop_7_0_7_0", "Unit_E1", "Unit_E1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_0_8_0":   ["cstm_custom_troop_7_0_8_0", "Unit_F1", "Unit_F1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_7_1_0_0":   ["cstm_custom_troop_7_1_0_0", "Unit_A", "Unit_A", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_1_1_0":   ["cstm_custom_troop_7_1_1_0", "Unit_B1", "Unit_B1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_1_2_0":   ["cstm_custom_troop_7_1_2_0", "Unit_B2", "Unit_B2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_1_3_0":   ["cstm_custom_troop_7_1_3_0", "Unit_C1", "Unit_C1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_1_4_0":   ["cstm_custom_troop_7_1_4_0", "Unit_C2", "Unit_C2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_1_5_0":   ["cstm_custom_troop_7_1_5_0", "Unit_D1", "Unit_D1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_1_6_0":   ["cstm_custom_troop_7_1_6_0", "Unit_D2", "Unit_D2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_1_7_0":   ["cstm_custom_troop_7_1_7_0", "Unit_E1", "Unit_E1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_1_8_0":   ["cstm_custom_troop_7_1_8_0", "Unit_F1", "Unit_F1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_7_end":   ["cstm_custom_troop_7_end", "cstm_custom_troop_7_end", "cstm_custom_troop_7_end", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_cstm_custom_troop_8_0_0_0":   ["cstm_custom_troop_8_0_0_0", "Unit_A1", "Unit_A1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_0_1_0":   ["cstm_custom_troop_8_0_1_0", "Unit_B1", "Unit_B1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_0_2_0":   ["cstm_custom_troop_8_0_2_0", "Unit_B2", "Unit_B2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_0_3_0":   ["cstm_custom_troop_8_0_3_0", "Unit_C1", "Unit_C1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_0_4_0":   ["cstm_custom_troop_8_0_4_0", "Unit_C2", "Unit_C2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_0_5_0":   ["cstm_custom_troop_8_0_5_0", "Unit_D1", "Unit_D1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_0_6_0":   ["cstm_custom_troop_8_0_6_0", "Unit_D2", "Unit_D2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_0_7_0":   ["cstm_custom_troop_8_0_7_0", "Unit_E1", "Unit_E1", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_0_8_0":   ["cstm_custom_troop_8_0_8_0", "Unit_E2", "Unit_E2", 133169152, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 1315051091194281984],
  "trp_cstm_custom_troop_8_1_0_0":   ["cstm_custom_troop_8_1_0_0", "Unit_A1", "Unit_A1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_1_1_0":   ["cstm_custom_troop_8_1_1_0", "Unit_B1", "Unit_B1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_1_2_0":   ["cstm_custom_troop_8_1_2_0", "Unit_B2", "Unit_B2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_1_3_0":   ["cstm_custom_troop_8_1_3_0", "Unit_C1", "Unit_C1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_1_4_0":   ["cstm_custom_troop_8_1_4_0", "Unit_C2", "Unit_C2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_1_5_0":   ["cstm_custom_troop_8_1_5_0", "Unit_D1", "Unit_D1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_1_6_0":   ["cstm_custom_troop_8_1_6_0", "Unit_D2", "Unit_D2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_1_7_0":   ["cstm_custom_troop_8_1_7_0", "Unit_E1", "Unit_E1", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_1_8_0":   ["cstm_custom_troop_8_1_8_0", "Unit_E2", "Unit_E2", 133169153, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 1, 0],
  "trp_cstm_custom_troop_8_end":   ["cstm_custom_troop_8_end", "cstm_custom_troop_8_end", "cstm_custom_troop_8_end", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_cstm_custom_troop_4_0_0_0_dummy":   ["cstm_custom_troop_4_0_0_0_dummy", "Unit_A", "Unit_A", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_1_0_dummy":   ["cstm_custom_troop_4_0_1_0_dummy", "Unit_B1", "Unit_B1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_2_0_dummy":   ["cstm_custom_troop_4_0_2_0_dummy", "Unit_B2", "Unit_B2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_3_0_dummy":   ["cstm_custom_troop_4_0_3_0_dummy", "Unit_C1", "Unit_C1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_4_0_dummy":   ["cstm_custom_troop_4_0_4_0_dummy", "Unit_C2", "Unit_C2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_5_0_dummy":   ["cstm_custom_troop_4_0_5_0_dummy", "Unit_C3", "Unit_C3", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_6_0_dummy":   ["cstm_custom_troop_4_0_6_0_dummy", "Unit_C4", "Unit_C4", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_7_0_dummy":   ["cstm_custom_troop_4_0_7_0_dummy", "Unit_D1", "Unit_D1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_8_0_dummy":   ["cstm_custom_troop_4_0_8_0_dummy", "Unit_D2", "Unit_D2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_9_0_dummy":   ["cstm_custom_troop_4_0_9_0_dummy", "Unit_D3", "Unit_D3", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_10_0_dummy":   ["cstm_custom_troop_4_0_10_0_dummy", "Unit_D4", "Unit_D4", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_11_0_dummy":   ["cstm_custom_troop_4_0_11_0_dummy", "Unit_D5", "Unit_D5", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_12_0_dummy":   ["cstm_custom_troop_4_0_12_0_dummy", "Unit_D6", "Unit_D6", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_13_0_dummy":   ["cstm_custom_troop_4_0_13_0_dummy", "Unit_E1", "Unit_E1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_14_0_dummy":   ["cstm_custom_troop_4_0_14_0_dummy", "Unit_E2", "Unit_E2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_15_0_dummy":   ["cstm_custom_troop_4_0_15_0_dummy", "Unit_E3", "Unit_E3", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_16_0_dummy":   ["cstm_custom_troop_4_0_16_0_dummy", "Unit_E4", "Unit_E4", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_17_0_dummy":   ["cstm_custom_troop_4_0_17_0_dummy", "Unit_E5", "Unit_E5", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_18_0_dummy":   ["cstm_custom_troop_4_0_18_0_dummy", "Unit_E6", "Unit_E6", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_19_0_dummy":   ["cstm_custom_troop_4_0_19_0_dummy", "Unit_F1", "Unit_F1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_20_0_dummy":   ["cstm_custom_troop_4_0_20_0_dummy", "Unit_F2", "Unit_F2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_0_21_0_dummy":   ["cstm_custom_troop_4_0_21_0_dummy", "Unit_F3", "Unit_F3", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_0_0_dummy":   ["cstm_custom_troop_4_1_0_0_dummy", "Unit_A", "Unit_A", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_1_0_dummy":   ["cstm_custom_troop_4_1_1_0_dummy", "Unit_B1", "Unit_B1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_2_0_dummy":   ["cstm_custom_troop_4_1_2_0_dummy", "Unit_B2", "Unit_B2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_3_0_dummy":   ["cstm_custom_troop_4_1_3_0_dummy", "Unit_C1", "Unit_C1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_4_0_dummy":   ["cstm_custom_troop_4_1_4_0_dummy", "Unit_C2", "Unit_C2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_5_0_dummy":   ["cstm_custom_troop_4_1_5_0_dummy", "Unit_C3", "Unit_C3", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_6_0_dummy":   ["cstm_custom_troop_4_1_6_0_dummy", "Unit_C4", "Unit_C4", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_7_0_dummy":   ["cstm_custom_troop_4_1_7_0_dummy", "Unit_D1", "Unit_D1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_8_0_dummy":   ["cstm_custom_troop_4_1_8_0_dummy", "Unit_D2", "Unit_D2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_9_0_dummy":   ["cstm_custom_troop_4_1_9_0_dummy", "Unit_D3", "Unit_D3", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_10_0_dummy":   ["cstm_custom_troop_4_1_10_0_dummy", "Unit_D4", "Unit_D4", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_11_0_dummy":   ["cstm_custom_troop_4_1_11_0_dummy", "Unit_D5", "Unit_D5", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_12_0_dummy":   ["cstm_custom_troop_4_1_12_0_dummy", "Unit_D6", "Unit_D6", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_13_0_dummy":   ["cstm_custom_troop_4_1_13_0_dummy", "Unit_E1", "Unit_E1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_14_0_dummy":   ["cstm_custom_troop_4_1_14_0_dummy", "Unit_E2", "Unit_E2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_15_0_dummy":   ["cstm_custom_troop_4_1_15_0_dummy", "Unit_E3", "Unit_E3", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_16_0_dummy":   ["cstm_custom_troop_4_1_16_0_dummy", "Unit_E4", "Unit_E4", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_17_0_dummy":   ["cstm_custom_troop_4_1_17_0_dummy", "Unit_E5", "Unit_E5", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_18_0_dummy":   ["cstm_custom_troop_4_1_18_0_dummy", "Unit_E6", "Unit_E6", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_19_0_dummy":   ["cstm_custom_troop_4_1_19_0_dummy", "Unit_F1", "Unit_F1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_20_0_dummy":   ["cstm_custom_troop_4_1_20_0_dummy", "Unit_F2", "Unit_F2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_4_1_21_0_dummy":   ["cstm_custom_troop_4_1_21_0_dummy", "Unit_F3", "Unit_F3", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_0_0_dummy":   ["cstm_custom_troop_5_0_0_0_dummy", "Unit_A1", "Unit_A1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_1_0_dummy":   ["cstm_custom_troop_5_0_1_0_dummy", "Unit_B1", "Unit_B1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_2_0_dummy":   ["cstm_custom_troop_5_0_2_0_dummy", "Unit_C1", "Unit_C1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_3_0_dummy":   ["cstm_custom_troop_5_0_3_0_dummy", "Unit_C2", "Unit_C2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_4_0_dummy":   ["cstm_custom_troop_5_0_4_0_dummy", "Unit_D1", "Unit_D1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_5_0_dummy":   ["cstm_custom_troop_5_0_5_0_dummy", "Unit_D2", "Unit_D2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_6_0_dummy":   ["cstm_custom_troop_5_0_6_0_dummy", "Unit_D3", "Unit_D3", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_7_0_dummy":   ["cstm_custom_troop_5_0_7_0_dummy", "Unit_E1", "Unit_E1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_8_0_dummy":   ["cstm_custom_troop_5_0_8_0_dummy", "Unit_E2", "Unit_E2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_0_9_0_dummy":   ["cstm_custom_troop_5_0_9_0_dummy", "Unit_E3", "Unit_E3", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_0_0_dummy":   ["cstm_custom_troop_5_1_0_0_dummy", "Unit_A1", "Unit_A1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_1_0_dummy":   ["cstm_custom_troop_5_1_1_0_dummy", "Unit_B1", "Unit_B1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_2_0_dummy":   ["cstm_custom_troop_5_1_2_0_dummy", "Unit_C1", "Unit_C1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_3_0_dummy":   ["cstm_custom_troop_5_1_3_0_dummy", "Unit_C2", "Unit_C2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_4_0_dummy":   ["cstm_custom_troop_5_1_4_0_dummy", "Unit_D1", "Unit_D1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_5_0_dummy":   ["cstm_custom_troop_5_1_5_0_dummy", "Unit_D2", "Unit_D2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_6_0_dummy":   ["cstm_custom_troop_5_1_6_0_dummy", "Unit_D3", "Unit_D3", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_7_0_dummy":   ["cstm_custom_troop_5_1_7_0_dummy", "Unit_E1", "Unit_E1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_8_0_dummy":   ["cstm_custom_troop_5_1_8_0_dummy", "Unit_E2", "Unit_E2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_5_1_9_0_dummy":   ["cstm_custom_troop_5_1_9_0_dummy", "Unit_E3", "Unit_E3", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_6_0_0_0_dummy":   ["cstm_custom_troop_6_0_0_0_dummy", "Unit_A1", "Unit_A1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_6_0_1_0_dummy":   ["cstm_custom_troop_6_0_1_0_dummy", "Unit_B1", "Unit_B1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_6_0_2_0_dummy":   ["cstm_custom_troop_6_0_2_0_dummy", "Unit_C1", "Unit_C1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_6_0_3_0_dummy":   ["cstm_custom_troop_6_0_3_0_dummy", "Unit_C2", "Unit_C2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_6_0_4_0_dummy":   ["cstm_custom_troop_6_0_4_0_dummy", "Unit_D1", "Unit_D1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_6_0_5_0_dummy":   ["cstm_custom_troop_6_0_5_0_dummy", "Unit_D2", "Unit_D2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_6_1_0_0_dummy":   ["cstm_custom_troop_6_1_0_0_dummy", "Unit_A1", "Unit_A1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_6_1_1_0_dummy":   ["cstm_custom_troop_6_1_1_0_dummy", "Unit_B1", "Unit_B1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_6_1_2_0_dummy":   ["cstm_custom_troop_6_1_2_0_dummy", "Unit_C1", "Unit_C1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_6_1_3_0_dummy":   ["cstm_custom_troop_6_1_3_0_dummy", "Unit_C2", "Unit_C2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_6_1_4_0_dummy":   ["cstm_custom_troop_6_1_4_0_dummy", "Unit_D1", "Unit_D1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_6_1_5_0_dummy":   ["cstm_custom_troop_6_1_5_0_dummy", "Unit_D2", "Unit_D2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_0_0_dummy":   ["cstm_custom_troop_7_0_0_0_dummy", "Unit_A", "Unit_A", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_1_0_dummy":   ["cstm_custom_troop_7_0_1_0_dummy", "Unit_B1", "Unit_B1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_2_0_dummy":   ["cstm_custom_troop_7_0_2_0_dummy", "Unit_B2", "Unit_B2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_3_0_dummy":   ["cstm_custom_troop_7_0_3_0_dummy", "Unit_C1", "Unit_C1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_4_0_dummy":   ["cstm_custom_troop_7_0_4_0_dummy", "Unit_C2", "Unit_C2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_5_0_dummy":   ["cstm_custom_troop_7_0_5_0_dummy", "Unit_D1", "Unit_D1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_6_0_dummy":   ["cstm_custom_troop_7_0_6_0_dummy", "Unit_D2", "Unit_D2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_7_0_dummy":   ["cstm_custom_troop_7_0_7_0_dummy", "Unit_E1", "Unit_E1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_0_8_0_dummy":   ["cstm_custom_troop_7_0_8_0_dummy", "Unit_F1", "Unit_F1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_0_0_dummy":   ["cstm_custom_troop_7_1_0_0_dummy", "Unit_A", "Unit_A", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_1_0_dummy":   ["cstm_custom_troop_7_1_1_0_dummy", "Unit_B1", "Unit_B1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_2_0_dummy":   ["cstm_custom_troop_7_1_2_0_dummy", "Unit_B2", "Unit_B2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_3_0_dummy":   ["cstm_custom_troop_7_1_3_0_dummy", "Unit_C1", "Unit_C1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_4_0_dummy":   ["cstm_custom_troop_7_1_4_0_dummy", "Unit_C2", "Unit_C2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_5_0_dummy":   ["cstm_custom_troop_7_1_5_0_dummy", "Unit_D1", "Unit_D1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_6_0_dummy":   ["cstm_custom_troop_7_1_6_0_dummy", "Unit_D2", "Unit_D2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_7_0_dummy":   ["cstm_custom_troop_7_1_7_0_dummy", "Unit_E1", "Unit_E1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_7_1_8_0_dummy":   ["cstm_custom_troop_7_1_8_0_dummy", "Unit_F1", "Unit_F1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(40), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_0_0_dummy":   ["cstm_custom_troop_8_0_0_0_dummy", "Unit_A1", "Unit_A1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_1_0_dummy":   ["cstm_custom_troop_8_0_1_0_dummy", "Unit_B1", "Unit_B1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_2_0_dummy":   ["cstm_custom_troop_8_0_2_0_dummy", "Unit_B2", "Unit_B2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_3_0_dummy":   ["cstm_custom_troop_8_0_3_0_dummy", "Unit_C1", "Unit_C1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_4_0_dummy":   ["cstm_custom_troop_8_0_4_0_dummy", "Unit_C2", "Unit_C2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_5_0_dummy":   ["cstm_custom_troop_8_0_5_0_dummy", "Unit_D1", "Unit_D1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_6_0_dummy":   ["cstm_custom_troop_8_0_6_0_dummy", "Unit_D2", "Unit_D2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_7_0_dummy":   ["cstm_custom_troop_8_0_7_0_dummy", "Unit_E1", "Unit_E1", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_0_8_0_dummy":   ["cstm_custom_troop_8_0_8_0_dummy", "Unit_E2", "Unit_E2", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 528492803, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_0_0_dummy":   ["cstm_custom_troop_8_1_0_0_dummy", "Unit_A1", "Unit_A1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(4), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_1_0_dummy":   ["cstm_custom_troop_8_1_1_0_dummy", "Unit_B1", "Unit_B1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_2_0_dummy":   ["cstm_custom_troop_8_1_2_0_dummy", "Unit_B2", "Unit_B2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(10), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_3_0_dummy":   ["cstm_custom_troop_8_1_3_0_dummy", "Unit_C1", "Unit_C1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_4_0_dummy":   ["cstm_custom_troop_8_1_4_0_dummy", "Unit_C2", "Unit_C2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(18), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_5_0_dummy":   ["cstm_custom_troop_8_1_5_0_dummy", "Unit_D1", "Unit_D1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_6_0_dummy":   ["cstm_custom_troop_8_1_6_0_dummy", "Unit_D2", "Unit_D2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(26), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_7_0_dummy":   ["cstm_custom_troop_8_1_7_0_dummy", "Unit_E1", "Unit_E1", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_cstm_custom_troop_8_1_8_0_dummy":   ["cstm_custom_troop_8_1_8_0_dummy", "Unit_E2", "Unit_E2", 133169169, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(34), wp(0), 0, 8044681219, 13176245766935394011],
  "trp_kct_template_slot_0_meta":   ["kct_template_slot_0_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_0_node_00":   ["kct_template_slot_0_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_01":   ["kct_template_slot_0_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_02":   ["kct_template_slot_0_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_03":   ["kct_template_slot_0_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_04":   ["kct_template_slot_0_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_05":   ["kct_template_slot_0_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_06":   ["kct_template_slot_0_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_07":   ["kct_template_slot_0_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_08":   ["kct_template_slot_0_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_09":   ["kct_template_slot_0_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_10":   ["kct_template_slot_0_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_11":   ["kct_template_slot_0_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_12":   ["kct_template_slot_0_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_13":   ["kct_template_slot_0_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_14":   ["kct_template_slot_0_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_15":   ["kct_template_slot_0_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_16":   ["kct_template_slot_0_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_17":   ["kct_template_slot_0_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_18":   ["kct_template_slot_0_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_19":   ["kct_template_slot_0_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_20":   ["kct_template_slot_0_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_0_node_21":   ["kct_template_slot_0_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_meta":   ["kct_template_slot_1_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_1_node_00":   ["kct_template_slot_1_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_01":   ["kct_template_slot_1_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_02":   ["kct_template_slot_1_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_03":   ["kct_template_slot_1_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_04":   ["kct_template_slot_1_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_05":   ["kct_template_slot_1_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_06":   ["kct_template_slot_1_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_07":   ["kct_template_slot_1_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_08":   ["kct_template_slot_1_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_09":   ["kct_template_slot_1_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_10":   ["kct_template_slot_1_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_11":   ["kct_template_slot_1_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_12":   ["kct_template_slot_1_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_13":   ["kct_template_slot_1_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_14":   ["kct_template_slot_1_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_15":   ["kct_template_slot_1_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_16":   ["kct_template_slot_1_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_17":   ["kct_template_slot_1_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_18":   ["kct_template_slot_1_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_19":   ["kct_template_slot_1_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_20":   ["kct_template_slot_1_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_1_node_21":   ["kct_template_slot_1_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_meta":   ["kct_template_slot_2_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_2_node_00":   ["kct_template_slot_2_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_01":   ["kct_template_slot_2_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_02":   ["kct_template_slot_2_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_03":   ["kct_template_slot_2_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_04":   ["kct_template_slot_2_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_05":   ["kct_template_slot_2_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_06":   ["kct_template_slot_2_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_07":   ["kct_template_slot_2_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_08":   ["kct_template_slot_2_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_09":   ["kct_template_slot_2_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_10":   ["kct_template_slot_2_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_11":   ["kct_template_slot_2_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_12":   ["kct_template_slot_2_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_13":   ["kct_template_slot_2_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_14":   ["kct_template_slot_2_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_15":   ["kct_template_slot_2_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_16":   ["kct_template_slot_2_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_17":   ["kct_template_slot_2_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_18":   ["kct_template_slot_2_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_19":   ["kct_template_slot_2_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_20":   ["kct_template_slot_2_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_2_node_21":   ["kct_template_slot_2_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_meta":   ["kct_template_slot_3_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_3_node_00":   ["kct_template_slot_3_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_01":   ["kct_template_slot_3_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_02":   ["kct_template_slot_3_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_03":   ["kct_template_slot_3_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_04":   ["kct_template_slot_3_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_05":   ["kct_template_slot_3_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_06":   ["kct_template_slot_3_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_07":   ["kct_template_slot_3_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_08":   ["kct_template_slot_3_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_09":   ["kct_template_slot_3_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_10":   ["kct_template_slot_3_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_11":   ["kct_template_slot_3_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_12":   ["kct_template_slot_3_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_13":   ["kct_template_slot_3_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_14":   ["kct_template_slot_3_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_15":   ["kct_template_slot_3_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_16":   ["kct_template_slot_3_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_17":   ["kct_template_slot_3_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_18":   ["kct_template_slot_3_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_19":   ["kct_template_slot_3_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_20":   ["kct_template_slot_3_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_3_node_21":   ["kct_template_slot_3_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_meta":   ["kct_template_slot_4_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_4_node_00":   ["kct_template_slot_4_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_01":   ["kct_template_slot_4_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_02":   ["kct_template_slot_4_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_03":   ["kct_template_slot_4_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_04":   ["kct_template_slot_4_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_05":   ["kct_template_slot_4_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_06":   ["kct_template_slot_4_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_07":   ["kct_template_slot_4_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_08":   ["kct_template_slot_4_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_09":   ["kct_template_slot_4_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_10":   ["kct_template_slot_4_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_11":   ["kct_template_slot_4_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_12":   ["kct_template_slot_4_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_13":   ["kct_template_slot_4_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_14":   ["kct_template_slot_4_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_15":   ["kct_template_slot_4_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_16":   ["kct_template_slot_4_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_17":   ["kct_template_slot_4_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_18":   ["kct_template_slot_4_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_19":   ["kct_template_slot_4_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_20":   ["kct_template_slot_4_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_4_node_21":   ["kct_template_slot_4_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_meta":   ["kct_template_slot_5_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_5_node_00":   ["kct_template_slot_5_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_01":   ["kct_template_slot_5_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_02":   ["kct_template_slot_5_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_03":   ["kct_template_slot_5_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_04":   ["kct_template_slot_5_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_05":   ["kct_template_slot_5_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_06":   ["kct_template_slot_5_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_07":   ["kct_template_slot_5_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_08":   ["kct_template_slot_5_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_09":   ["kct_template_slot_5_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_10":   ["kct_template_slot_5_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_11":   ["kct_template_slot_5_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_12":   ["kct_template_slot_5_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_13":   ["kct_template_slot_5_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_14":   ["kct_template_slot_5_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_15":   ["kct_template_slot_5_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_16":   ["kct_template_slot_5_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_17":   ["kct_template_slot_5_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_18":   ["kct_template_slot_5_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_19":   ["kct_template_slot_5_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_20":   ["kct_template_slot_5_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_5_node_21":   ["kct_template_slot_5_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_meta":   ["kct_template_slot_6_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_6_node_00":   ["kct_template_slot_6_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_01":   ["kct_template_slot_6_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_02":   ["kct_template_slot_6_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_03":   ["kct_template_slot_6_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_04":   ["kct_template_slot_6_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_05":   ["kct_template_slot_6_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_06":   ["kct_template_slot_6_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_07":   ["kct_template_slot_6_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_08":   ["kct_template_slot_6_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_09":   ["kct_template_slot_6_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_10":   ["kct_template_slot_6_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_11":   ["kct_template_slot_6_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_12":   ["kct_template_slot_6_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_13":   ["kct_template_slot_6_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_14":   ["kct_template_slot_6_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_15":   ["kct_template_slot_6_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_16":   ["kct_template_slot_6_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_17":   ["kct_template_slot_6_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_18":   ["kct_template_slot_6_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_19":   ["kct_template_slot_6_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_20":   ["kct_template_slot_6_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_6_node_21":   ["kct_template_slot_6_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_meta":   ["kct_template_slot_7_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_7_node_00":   ["kct_template_slot_7_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_01":   ["kct_template_slot_7_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_02":   ["kct_template_slot_7_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_03":   ["kct_template_slot_7_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_04":   ["kct_template_slot_7_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_05":   ["kct_template_slot_7_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_06":   ["kct_template_slot_7_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_07":   ["kct_template_slot_7_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_08":   ["kct_template_slot_7_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_09":   ["kct_template_slot_7_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_10":   ["kct_template_slot_7_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_11":   ["kct_template_slot_7_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_12":   ["kct_template_slot_7_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_13":   ["kct_template_slot_7_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_14":   ["kct_template_slot_7_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_15":   ["kct_template_slot_7_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_16":   ["kct_template_slot_7_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_17":   ["kct_template_slot_7_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_18":   ["kct_template_slot_7_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_19":   ["kct_template_slot_7_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_20":   ["kct_template_slot_7_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_7_node_21":   ["kct_template_slot_7_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_meta":   ["kct_template_slot_8_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_8_node_00":   ["kct_template_slot_8_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_01":   ["kct_template_slot_8_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_02":   ["kct_template_slot_8_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_03":   ["kct_template_slot_8_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_04":   ["kct_template_slot_8_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_05":   ["kct_template_slot_8_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_06":   ["kct_template_slot_8_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_07":   ["kct_template_slot_8_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_08":   ["kct_template_slot_8_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_09":   ["kct_template_slot_8_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_10":   ["kct_template_slot_8_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_11":   ["kct_template_slot_8_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_12":   ["kct_template_slot_8_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_13":   ["kct_template_slot_8_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_14":   ["kct_template_slot_8_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_15":   ["kct_template_slot_8_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_16":   ["kct_template_slot_8_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_17":   ["kct_template_slot_8_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_18":   ["kct_template_slot_8_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_19":   ["kct_template_slot_8_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_20":   ["kct_template_slot_8_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_8_node_21":   ["kct_template_slot_8_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_meta":   ["kct_template_slot_9_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_9_node_00":   ["kct_template_slot_9_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_01":   ["kct_template_slot_9_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_02":   ["kct_template_slot_9_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_03":   ["kct_template_slot_9_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_04":   ["kct_template_slot_9_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_05":   ["kct_template_slot_9_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_06":   ["kct_template_slot_9_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_07":   ["kct_template_slot_9_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_08":   ["kct_template_slot_9_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_09":   ["kct_template_slot_9_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_10":   ["kct_template_slot_9_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_11":   ["kct_template_slot_9_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_12":   ["kct_template_slot_9_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_13":   ["kct_template_slot_9_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_14":   ["kct_template_slot_9_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_15":   ["kct_template_slot_9_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_16":   ["kct_template_slot_9_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_17":   ["kct_template_slot_9_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_18":   ["kct_template_slot_9_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_19":   ["kct_template_slot_9_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_20":   ["kct_template_slot_9_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_9_node_21":   ["kct_template_slot_9_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_meta":   ["kct_template_slot_10_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_10_node_00":   ["kct_template_slot_10_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_01":   ["kct_template_slot_10_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_02":   ["kct_template_slot_10_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_03":   ["kct_template_slot_10_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_04":   ["kct_template_slot_10_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_05":   ["kct_template_slot_10_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_06":   ["kct_template_slot_10_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_07":   ["kct_template_slot_10_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_08":   ["kct_template_slot_10_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_09":   ["kct_template_slot_10_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_10":   ["kct_template_slot_10_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_11":   ["kct_template_slot_10_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_12":   ["kct_template_slot_10_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_13":   ["kct_template_slot_10_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_14":   ["kct_template_slot_10_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_15":   ["kct_template_slot_10_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_16":   ["kct_template_slot_10_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_17":   ["kct_template_slot_10_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_18":   ["kct_template_slot_10_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_19":   ["kct_template_slot_10_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_20":   ["kct_template_slot_10_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_10_node_21":   ["kct_template_slot_10_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_meta":   ["kct_template_slot_11_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_11_node_00":   ["kct_template_slot_11_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_01":   ["kct_template_slot_11_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_02":   ["kct_template_slot_11_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_03":   ["kct_template_slot_11_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_04":   ["kct_template_slot_11_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_05":   ["kct_template_slot_11_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_06":   ["kct_template_slot_11_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_07":   ["kct_template_slot_11_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_08":   ["kct_template_slot_11_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_09":   ["kct_template_slot_11_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_10":   ["kct_template_slot_11_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_11":   ["kct_template_slot_11_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_12":   ["kct_template_slot_11_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_13":   ["kct_template_slot_11_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_14":   ["kct_template_slot_11_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_15":   ["kct_template_slot_11_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_16":   ["kct_template_slot_11_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_17":   ["kct_template_slot_11_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_18":   ["kct_template_slot_11_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_19":   ["kct_template_slot_11_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_20":   ["kct_template_slot_11_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_11_node_21":   ["kct_template_slot_11_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_meta":   ["kct_template_slot_12_meta", "_", "_", 16, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 0, 0],
  "trp_kct_template_slot_12_node_00":   ["kct_template_slot_12_node_00", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_01":   ["kct_template_slot_12_node_01", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_02":   ["kct_template_slot_12_node_02", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_03":   ["kct_template_slot_12_node_03", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_04":   ["kct_template_slot_12_node_04", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_05":   ["kct_template_slot_12_node_05", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_06":   ["kct_template_slot_12_node_06", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_07":   ["kct_template_slot_12_node_07", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_08":   ["kct_template_slot_12_node_08", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_09":   ["kct_template_slot_12_node_09", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_10":   ["kct_template_slot_12_node_10", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_11":   ["kct_template_slot_12_node_11", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_12":   ["kct_template_slot_12_node_12", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_13":   ["kct_template_slot_12_node_13", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_14":   ["kct_template_slot_12_node_14", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_15":   ["kct_template_slot_12_node_15", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_16":   ["kct_template_slot_12_node_16", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_17":   ["kct_template_slot_12_node_17", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_18":   ["kct_template_slot_12_node_18", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_19":   ["kct_template_slot_12_node_19", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_20":   ["kct_template_slot_12_node_20", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  "trp_kct_template_slot_12_node_21":   ["kct_template_slot_12_node_21", "_", "_", 133169168, 0, 0, "fac_player_supporters_faction", [], def_attrib|level(1), wp(0), 0, 1, 1315051091194281984],
  # === MEIO1493: K8/K9 君主/僭称者/领主/贵妇实装 ===
  "trp_kingdom_8_lord": ["kingdom_8_lord", "Hatakeyama Yoshitoyo", "Yoshitoyo", tf_hero, 0, reserved, "fac_kingdom_8", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_e", "itm_onr_kasa_jikoro_kabuto_5", "itm_onr_kegutsu", "itm_gk_tachi_5", "itm_onr_shino_suneate_d"], knight_attrib_5, wp(240), knight_skills_5|knows_trainer_6, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_kingdom_9_lord": ["kingdom_9_lord", "Amago Tsunehisa", "Tsunehisa", tf_hero, 0, reserved, "fac_kingdom_9", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_f", "itm_onr_kasa_jikoro_kabuto_4", "itm_onr_kegutsu", "itm_gk_tachi_5", "itm_onr_shino_suneate_d"], knight_attrib_5, wp(240), knight_skills_5|knows_trainer_6, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_kingdom_7_pretender": ["kingdom_7_pretender", "Ashikaga Yoshizumi", "Yoshizumi", tf_hero|tf_unmoveable_in_party_window, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_hitatare", "itm_onr_tateage_eboshi", "itm_onr_kyahan", "itm_gk_tachi_4", "itm_onr_waraji_b"], lord_attrib, wp(220), knight_skills_5, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_kingdom_8_pretender": ["kingdom_8_pretender", "Hatakeyama Yoshinari", "Yoshinari", tf_hero|tf_unmoveable_in_party_window, 0, reserved, "fac_kingdom_8", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_b", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], lord_attrib, wp(220), knight_skills_5, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_kingdom_9_pretender": ["kingdom_9_pretender", "Amago Haruhisa", "Haruhisa", tf_hero|tf_unmoveable_in_party_window, 0, reserved, "fac_kingdom_9", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_c", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], lord_attrib, wp(220), knight_skills_5, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    # === MEIO1493_K7_RETAINERS_START ===
    "trp_knight_7_1": ["knight_7_1", "Hosokawa Yoshiharu", "Yoshiharu", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_g", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_5, wp(240), knight_skills_5|knows_trainer_4, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_2": ["knight_7_2", "Hosokawa Katsumasu", "Katsumasu", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_5, wp(230), knight_skills_5|knows_trainer_4, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_3": ["knight_7_3", "Hosokawa Shigeyuki", "Shigeyuki", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_g", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_5, wp(230), knight_skills_5|knows_trainer_4, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_4": ["knight_7_4", "Hosokawa Naoharu", "Naoharu", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_4, wp(220), knight_skills_4|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_5": ["knight_7_5", "Kagawa Motoaki", "Motoaki", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_4, wp(220), knight_skills_4|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_6": ["knight_7_6", "Kono Michinao", "Michinao", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_4, wp(225), knight_skills_4|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_7": ["knight_7_7", "Saionji Kinhide", "Kinhide", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_3, wp(210), knight_skills_3|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_8": ["knight_7_8", "Ichijo Fusaie", "Fusaie", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_g", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_4, wp(210), knight_skills_4|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_9": ["knight_7_9", "Naito Motosada", "Motosada", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_4, wp(225), knight_skills_4|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_10": ["knight_7_10", "Uehara Motohide", "Motohide", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_g", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_5, wp(240), knight_skills_5|knows_trainer_4, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_11": ["knight_7_11", "Kawarabayashi Masayori", "Masayori", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_4, wp(220), knight_skills_4|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_12": ["knight_7_12", "Akazawa Tomotsune", "Tomotsune", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_g", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_5, wp(245), knight_skills_5|knows_trainer_4, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    "trp_knight_7_13": ["knight_7_13", "Chosokabe Kanetsugu", "Kanetsugu", tf_hero, 0, reserved, "fac_kingdom_7", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_4, wp(225), knight_skills_4|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
    # === MEIO1493_K7_RETAINERS_END ===
  "trp_knight_8_1": ["knight_8_1", "Hatakeyama Masanaga", "Masanaga", tf_hero, 0, reserved, "fac_kingdom_8", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_a", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_5, wp(240), knight_skills_5|knows_trainer_4, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_knight_8_2": ["knight_8_2", "Yusa Tsunemitsu", "Tsunemitsu", tf_hero, 0, reserved, "fac_kingdom_8", ["itm_onr_samurai_horse", "itm_onr_haramaki_dou_d", "itm_onr_kasa_jikoro_kabuto_2", "itm_onr_waraji_b", "itm_gk_tachi_3", "itm_onr_shino_suneate_b"], knight_attrib_4, wp(210), knight_skills_4|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_knight_8_3": ["knight_8_3", "Miyake Kojuro", "Kojuro", tf_hero, 0, reserved, "fac_kingdom_8", ["itm_onr_samurai_horse", "itm_onr_haramaki_dou_c", "itm_onr_kasa_jikoro_kabuto", "itm_onr_waraji_b", "itm_gk_tachi_2", "itm_onr_shino_suneate"], knight_attrib_3, wp(180), knight_skills_3|knows_trainer_2, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_knight_9_1": ["knight_9_1", "Amago Kiyosada", "Kiyosada", tf_hero, 0, reserved, "fac_kingdom_9", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_d", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_kegutsu", "itm_gk_tachi_4", "itm_onr_shino_suneate_c"], knight_attrib_5, wp(240), knight_skills_5|knows_trainer_4, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_knight_9_2": ["knight_9_2", "Yamanaka Yukimori", "Yukimori", tf_hero, 0, reserved, "fac_kingdom_9", ["itm_onr_samurai_horse", "itm_onr_o_yoroi_b", "itm_onr_kasa_jikoro_kabuto_4", "itm_onr_kegutsu", "itm_gk_tachi_5", "itm_jumonji_yari2", "itm_onr_shino_suneate_c"], knight_attrib_5, wp(250), knight_skills_5|knows_trainer_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_knight_9_3": ["knight_9_3", "Kamei Hidetsuna", "Hidetsuna", tf_hero, 0, reserved, "fac_kingdom_9", ["itm_onr_samurai_horse", "itm_onr_haramaki_dou_b", "itm_onr_kasa_jikoro_kabuto_2", "itm_onr_waraji_b", "itm_gk_tachi_3", "itm_onr_shino_suneate_b"], knight_attrib_4, wp(200), knight_skills_4|knows_trainer_2, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_kingdom_8_lady_1": ["kingdom_8_lady_1", "Hino Tomoko", "Tomoko", tf_hero|tf_female|tf_unmoveable_in_party_window, 0, reserved, "fac_kingdom_8", ["itm_onr_kosode_c", "itm_onr_waraji_a"], def_attrib|level(2), wp(50), knows_common|knows_riding_2, woman_face_1, woman_face_2],
  "trp_kingdom_9_lady_1": ["kingdom_9_lady_1", "Amago no Kata", "Amago no Kata", tf_hero|tf_female|tf_unmoveable_in_party_window, 0, reserved, "fac_kingdom_9", ["itm_onr_kosode_c", "itm_onr_waraji_a"], def_attrib|level(2), wp(50), knows_common|knows_riding_2, woman_face_1, woman_face_2],
  # === MEIO1493: K8 畠山总州家 / K9 尼子家 基础兵种树实装 ===
  "trp_hatakeyama_recruit": ["hatakeyama_recruit", "Hatakeyama Recruit", "Hatakeyama Recruits", tf_guarantee_armor, 0, 0, "fac_kingdom_8", ["itm_onr_coarse_kosode_a", "itm_take_yari1", "itm_onr_waraji_a", "itm_gk_sugegasa_1"], def_attrib|level(4), wp(40), knows_common, japanese_man_face_ashigaru_1, japanese_man_face_ashigaru_2],
  "trp_hatakeyama_ashigaru": ["hatakeyama_ashigaru", "Hatakeyama Ashigaru", "Hatakeyama Ashigaru", tf_guarantee_armor|tf_guarantee_boots, 0, 0, "fac_kingdom_8", ["itm_onr_kosode_c", "itm_su_yari1", "itm_wushidao", "itm_onr_waraji_b", "itm_gk_jingasa_2", "itm_onr_kyahan"], def_attrib|level(9), wp(65), knows_common|knows_ironflesh_1|knows_power_strike_1, japanese_man_face_ashigaru_1, japanese_man_face_ashigaru_2],
  "trp_hatakeyama_samurai": ["hatakeyama_samurai", "Hatakeyama Samurai", "Hatakeyama Samurai", tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet, 0, 0, "fac_kingdom_8", ["itm_onr_haramaki_dou_c", "itm_onr_kasa_jikoro_kabuto", "itm_onr_shino_suneate", "itm_gk_tachi_2", "itm_take_yari1"], def_attrib|level(19), wp(110), knows_common|knows_ironflesh_3|knows_power_strike_3|knows_athletics_2, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  "trp_amago_recruit": ["amago_recruit", "Amago Recruit", "Amago Recruits", tf_guarantee_armor, 0, 0, "fac_kingdom_9", ["itm_onr_coarse_kosode_c", "itm_take_yari1", "itm_onr_waraji_a", "itm_gk_sugegasa_1"], def_attrib|level(4), wp(40), knows_common, japanese_man_face_ashigaru_1, japanese_man_face_ashigaru_2],
  "trp_amago_ashigaru": ["amago_ashigaru", "Amago Ashigaru", "Amago Ashigaru", tf_guarantee_armor|tf_guarantee_boots, 0, 0, "fac_kingdom_9", ["itm_onr_kosode_b", "itm_su_yari1", "itm_wushidao", "itm_onr_waraji_b", "itm_gk_jingasa_1", "itm_onr_kyahan"], def_attrib|level(9), wp(65), knows_common|knows_ironflesh_1|knows_power_strike_1, japanese_man_face_ashigaru_1, japanese_man_face_ashigaru_2],
  "trp_amago_samurai": ["amago_samurai", "Amago Samurai", "Amago Samurai", tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet, 0, 0, "fac_kingdom_9", ["itm_onr_haramaki_dou_d", "itm_onr_kasa_jikoro_kabuto_2", "itm_onr_shino_suneate_b", "itm_gk_tachi_3", "itm_take_yari1"], def_attrib|level(19), wp(110), knows_common|knows_ironflesh_3|knows_power_strike_3|knows_athletics_2, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  # === MEIO1493: town_26/27/28 独立城镇 NPC（避免 offset 22..24 越界） ===
  "trp_town_26_armorer": ["town_26_armorer", "Armorer", "{!}Armorer", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_26_weaponsmith": ["town_26_weaponsmith", "Weaponsmith", "{!}Weaponsmith", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_b", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_26_tavernkeeper": ["town_26_tavernkeeper", "Tavern_Keeper", "{!}Tavern_Keeper", tf_hero|tf_randomize_face|tf_female, 0, 0, "fac_commoners", ["itm_onr_kosode_c", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_common, woman_face_1, woman_face_2],
  "trp_town_26_merchant": ["town_26_merchant", "Merchant", "{!}Merchant", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_26_horse_merchant": ["town_26_horse_merchant", "Horse Merchant", "{!}Town 26 Horse Merchant", tf_hero|tf_randomize_face|tf_is_merchant|tf_female, 0, 0, "fac_commoners", ["itm_onr_kosode_b", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, woman_face_1, woman_face_2],
  "trp_town_26_mayor": ["town_26_mayor", "Guild_Master", "{!}Guild_Master", tf_hero|tf_randomize_face, 0, reserved, "fac_neutral", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_common, japanese_man_face_1, japanese_man_face_2],
  "trp_town_27_armorer": ["town_27_armorer", "Armorer", "{!}Armorer", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_27_weaponsmith": ["town_27_weaponsmith", "Weaponsmith", "{!}Weaponsmith", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_b", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_27_tavernkeeper": ["town_27_tavernkeeper", "Tavern_Keeper", "{!}Tavern_Keeper", tf_hero|tf_randomize_face|tf_female, 0, 0, "fac_commoners", ["itm_onr_kosode_c", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_common, woman_face_1, woman_face_2],
  "trp_town_27_merchant": ["town_27_merchant", "Merchant", "{!}Merchant", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_27_horse_merchant": ["town_27_horse_merchant", "Horse Merchant", "{!}Town 27 Horse Merchant", tf_hero|tf_randomize_face|tf_is_merchant|tf_female, 0, 0, "fac_commoners", ["itm_onr_kosode_b", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, woman_face_1, woman_face_2],
  "trp_town_27_mayor": ["town_27_mayor", "Guild_Master", "{!}Guild_Master", tf_hero|tf_randomize_face, 0, reserved, "fac_neutral", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_common, japanese_man_face_1, japanese_man_face_2],
  "trp_town_28_armorer": ["town_28_armorer", "Armorer", "{!}Armorer", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_28_weaponsmith": ["town_28_weaponsmith", "Weaponsmith", "{!}Weaponsmith", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_b", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_28_tavernkeeper": ["town_28_tavernkeeper", "Tavern_Keeper", "{!}Tavern_Keeper", tf_hero|tf_randomize_face|tf_female, 0, 0, "fac_commoners", ["itm_onr_kosode_c", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_common, woman_face_1, woman_face_2],
  "trp_town_28_merchant": ["town_28_merchant", "Merchant", "{!}Merchant", tf_hero|tf_randomize_face|tf_is_merchant, 0, 0, "fac_commoners", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_inventory_management_10, japanese_man_face_1, japanese_man_face_2],
  "trp_town_28_horse_merchant": ["town_28_horse_merchant", "Horse Merchant", "{!}Town 28 Horse Merchant", tf_hero|tf_randomize_face|tf_is_merchant|tf_female, 0, 0, "fac_commoners", ["itm_onr_kosode_b", "itm_onr_waraji_a"], def_attrib|level(5), wp(20), knows_inventory_management_10, woman_face_1, woman_face_2],
  "trp_town_28_mayor": ["town_28_mayor", "Guild_Master", "{!}Guild_Master", tf_hero|tf_randomize_face, 0, reserved, "fac_neutral", ["itm_onr_kosode_a", "itm_onr_waraji_a"], def_attrib|level(2), wp(20), knows_common, japanese_man_face_1, japanese_man_face_2],
  # === MEIO1493: K7 细川家 兵种树扩展 (4个新兵种) ===
  "trp_hosokawa_veteran_yari_ashigaru": ["hosokawa_veteran_yari_ashigaru", "Hosokawa Veteran Yari Ashigaru", "Hosokawa Veteran Yari Ashigaru", tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet, 0, 0, "fac_kingdom_7", ["itm_gk_jingasa_3", "itm_onr_kosode_c", "itm_onr_kyahan", "itm_onr_shino_suneate", "itm_suqiang", "itm_wushidao"], def_attrib|level(18), wp(95), knows_common|knows_ironflesh_3|knows_power_strike_2|knows_athletics_2, japanese_man_face_ashigaru_1, japanese_man_face_ashigaru_2],
  "trp_hosokawa_elite_yari_ashigaru": ["hosokawa_elite_yari_ashigaru", "Hosokawa Elite Yari Ashigaru", "Hosokawa Elite Yari Ashigaru", tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet, 0, 0, "fac_kingdom_7", ["itm_gk_jingasa_3", "itm_onr_haramaki_dou_a", "itm_onr_kyahan", "itm_onr_shino_suneate_b", "itm_jumonji_yari1", "itm_wushidao"], def_attrib|level(21), wp(110), knows_common|knows_ironflesh_4|knows_power_strike_3|knows_athletics_2, japanese_man_face_ashigaru_1, japanese_man_face_ashigaru_2],
  "trp_hosokawa_veteran_yumi_ashigaru": ["hosokawa_veteran_yumi_ashigaru", "Hosokawa Veteran Yumi Ashigaru", "Hosokawa Veteran Yumi Ashigaru", tf_guarantee_ranged|tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet, 0, 0, "fac_kingdom_7", ["itm_gk_jingasa_2", "itm_onr_kosode_d", "itm_onr_waraji_b", "itm_onr_kyahan", "itm_gk_yumi_2", "itm_gk_arrows_1", "itm_wushidao"], def_attrib|level(18), wp(85)|wp_archery(100), knows_common|knows_power_draw_3|knows_ironflesh_2|knows_athletics_2, japanese_man_face_ashigaru_1, japanese_man_face_ashigaru_2],
  "trp_hosokawa_elite_foot_samurai": ["hosokawa_elite_foot_samurai", "Hosokawa Elite Foot Samurai", "Hosokawa Elite Foot Samurai", tf_guarantee_armor|tf_guarantee_boots|tf_guarantee_helmet, 0, 0, "fac_kingdom_7", ["itm_onr_kasa_jikoro_kabuto_4", "itm_onr_o_yoroi_c", "itm_onr_shino_suneate_c", "itm_onr_kegutsu", "itm_1no_dachi", "itm_gk_tachi_3"], def_attrib|level(28), wp(140), knows_common|knows_ironflesh_5|knows_power_strike_5|knows_athletics_3, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
  # === END K7 扩展 ===
  # === END K8/K9 实装 ===
}

target_troop_ids = ['trp_player', 'trp_multiplayer_profile_troop_male', 'trp_multiplayer_profile_troop_female', 'trp_temp_troop', 'trp_find_item_cheat', 'trp_random_town_sequence', 'trp_tournament_participants', 'trp_tutorial_maceman', 'trp_tutorial_archer', 'trp_tutorial_swordsman', 'trp_novice_fighter', 'trp_regular_fighter', 'trp_veteran_fighter', 'trp_champion_fighter', 'trp_arena_training_fighter_1', 'trp_arena_training_fighter_2', 'trp_arena_training_fighter_3', 'trp_arena_training_fighter_4', 'trp_arena_training_fighter_5', 'trp_arena_training_fighter_6', 'trp_arena_training_fighter_7', 'trp_arena_training_fighter_8', 'trp_arena_training_fighter_9', 'trp_arena_training_fighter_10', 'trp_cattle', 'trp_farmer', 'trp_townsman', 'trp_watchman', 'trp_caravan_guard', 'trp_mercenary_swordsman', 'trp_hired_blade', 'trp_mercenary_crossbowman', 'trp_mercenary_horseman', 'trp_mercenary_cavalry', 'trp_mercenaries_end', 'trp_swadian_recruit', 'trp_swadian_militia', 'trp_swadian_footman', 'trp_swadian_infantry', 'trp_swadian_sergeant', 'trp_swadian_skirmisher', 'trp_swadian_crossbowman', 'trp_swadian_sharpshooter', 'trp_swadian_man_at_arms', 'trp_swadian_knight', 'trp_swadian_messenger', 'trp_swadian_deserter', 'trp_swadian_prison_guard', 'trp_swadian_castle_guard', 'trp_vaegir_recruit', 'trp_vaegir_footman', 'trp_vaegir_skirmisher', 'trp_vaegir_archer', 'trp_vaegir_marksman', 'trp_vaegir_veteran', 'trp_vaegir_infantry', 'trp_vaegir_guard', 'trp_vaegir_horseman', 'trp_vaegir_knight', 'trp_vaegir_messenger', 'trp_vaegir_deserter', 'trp_vaegir_prison_guard', 'trp_vaegir_castle_guard', 'trp_khergit_tribesman', 'trp_khergit_skirmisher', 'trp_khergit_horseman', 'trp_khergit_horse_archer', 'trp_khergit_veteran_horse_archer', 'trp_khergit_lancer', 'trp_khergit_messenger', 'trp_khergit_deserter', 'trp_khergit_prison_guard', 'trp_khergit_castle_guard', 'trp_nord_recruit', 'trp_nord_footman', 'trp_nord_trained_footman', 'trp_nord_warrior', 'trp_nord_veteran', 'trp_nord_champion', 'trp_nord_huntsman', 'trp_nord_archer', 'trp_nord_veteran_archer', 'trp_nord_messenger', 'trp_nord_deserter', 'trp_nord_prison_guard', 'trp_nord_castle_guard', 'trp_rhodok_tribesman', 'trp_rhodok_spearman', 'trp_rhodok_trained_spearman', 'trp_rhodok_veteran_spearman', 'trp_rhodok_sergeant', 'trp_rhodok_crossbowman', 'trp_rhodok_trained_crossbowman', 'trp_rhodok_veteran_crossbowman', 'trp_rhodok_sharpshooter', 'trp_rhodok_messenger', 'trp_rhodok_deserter', 'trp_rhodok_prison_guard', 'trp_rhodok_castle_guard', 'trp_sarranid_recruit', 'trp_sarranid_footman', 'trp_sarranid_veteran_footman', 'trp_sarranid_infantry', 'trp_sarranid_guard', 'trp_sarranid_skirmisher', 'trp_sarranid_archer', 'trp_sarranid_master_archer', 'trp_sarranid_horseman', 'trp_sarranid_mamluke', 'trp_sarranid_messenger', 'trp_sarranid_deserter', 'trp_sarranid_prison_guard', 'trp_sarranid_castle_guard', 'trp_cstm_custom_troop_1_tier_0_0_0', 'trp_cstm_custom_troop_1_tier_0_0_1', 'trp_cstm_custom_troop_1_tier_0_0_2', 'trp_cstm_custom_troop_1_tier_0_0_3', 'trp_cstm_custom_troop_1_tier_0_0_4', 'trp_cstm_custom_troop_1_tier_0_0_5', 'trp_cstm_custom_troop_1_tier_0_0_6', 'trp_cstm_custom_troop_1_tier_1_0_0', 'trp_cstm_custom_troop_1_tier_1_0_1', 'trp_cstm_custom_troop_1_tier_1_0_2', 'trp_cstm_custom_troop_1_tier_1_0_3', 'trp_cstm_custom_troop_1_tier_1_0_4', 'trp_cstm_custom_troop_1_tier_1_0_5', 'trp_cstm_custom_troop_1_tier_1_0_6', 'trp_cstm_custom_troop_2_tiers_0_0_0', 'trp_cstm_custom_troop_2_tiers_0_0_1', 'trp_cstm_custom_troop_2_tiers_0_1_1', 'trp_cstm_custom_troop_2_tiers_0_0_2', 'trp_cstm_custom_troop_2_tiers_0_1_2', 'trp_cstm_custom_troop_2_tiers_0_0_3', 'trp_cstm_custom_troop_2_tiers_0_1_3', 'trp_cstm_custom_troop_2_tiers_0_0_4', 'trp_cstm_custom_troop_2_tiers_0_1_4', 'trp_cstm_custom_troop_2_tiers_0_0_5', 'trp_cstm_custom_troop_2_tiers_0_1_5', 'trp_cstm_custom_troop_2_tiers_1_0_0', 'trp_cstm_custom_troop_2_tiers_1_0_1', 'trp_cstm_custom_troop_2_tiers_1_1_1', 'trp_cstm_custom_troop_2_tiers_1_0_2', 'trp_cstm_custom_troop_2_tiers_1_1_2', 'trp_cstm_custom_troop_2_tiers_1_0_3', 'trp_cstm_custom_troop_2_tiers_1_1_3', 'trp_cstm_custom_troop_2_tiers_1_0_4', 'trp_cstm_custom_troop_2_tiers_1_1_4', 'trp_cstm_custom_troop_2_tiers_1_0_5', 'trp_cstm_custom_troop_2_tiers_1_1_5', 'trp_cstm_custom_troop_3_tiers_0_0_0', 'trp_cstm_custom_troop_3_tiers_0_0_1', 'trp_cstm_custom_troop_3_tiers_0_1_1', 'trp_cstm_custom_troop_3_tiers_0_0_2', 'trp_cstm_custom_troop_3_tiers_0_1_2', 'trp_cstm_custom_troop_3_tiers_0_2_2', 'trp_cstm_custom_troop_3_tiers_0_0_3', 'trp_cstm_custom_troop_3_tiers_0_1_3', 'trp_cstm_custom_troop_3_tiers_0_2_3', 'trp_cstm_custom_troop_3_tiers_0_0_4', 'trp_cstm_custom_troop_3_tiers_0_1_4', 'trp_cstm_custom_troop_3_tiers_0_2_4', 'trp_cstm_custom_troop_3_tiers_1_0_0', 'trp_cstm_custom_troop_3_tiers_1_0_1', 'trp_cstm_custom_troop_3_tiers_1_1_1', 'trp_cstm_custom_troop_3_tiers_1_0_2', 'trp_cstm_custom_troop_3_tiers_1_1_2', 'trp_cstm_custom_troop_3_tiers_1_2_2', 'trp_cstm_custom_troop_3_tiers_1_0_3', 'trp_cstm_custom_troop_3_tiers_1_1_3', 'trp_cstm_custom_troop_3_tiers_1_2_3', 'trp_cstm_custom_troop_3_tiers_1_0_4', 'trp_cstm_custom_troop_3_tiers_1_1_4', 'trp_cstm_custom_troop_3_tiers_1_2_4', 'trp_cstm_custom_troops_end', 'trp_looter', 'trp_bandit', 'trp_brigand', 'trp_mountain_bandit', 'trp_forest_bandit', 'trp_sea_raider', 'trp_steppe_bandit', 'trp_taiga_bandit', 'trp_desert_bandit', 'trp_black_khergit_horseman', 'trp_manhunter', 'trp_slave_driver', 'trp_slave_hunter', 'trp_slave_crusher', 'trp_slaver_chief', 'trp_follower_woman', 'trp_hunter_woman', 'trp_fighter_woman', 'trp_sword_sister', 'trp_refugee', 'trp_peasant_woman', 'trp_caravan_master', 'trp_kidnapped_girl', 'trp_town_walker_1', 'trp_town_walker_2', 'trp_khergit_townsman', 'trp_khergit_townswoman', 'trp_sarranid_townsman', 'trp_sarranid_townswoman', 'trp_village_walker_1', 'trp_village_walker_2', 'trp_spy_walker_1', 'trp_spy_walker_2', 'trp_tournament_master', 'trp_trainer', 'trp_Constable_Hareck', 'trp_Ramun_the_slave_trader', 'trp_guide', 'trp_Xerina', 'trp_Dranton', 'trp_Kradus', 'trp_tutorial_trainer', 'trp_tutorial_student_1', 'trp_tutorial_student_2', 'trp_tutorial_student_3', 'trp_tutorial_student_4', 'trp_Galeas', 'trp_farmer_from_bandit_village', 'trp_trainer_1', 'trp_trainer_2', 'trp_trainer_3', 'trp_trainer_4', 'trp_trainer_5', 'trp_ransom_broker_1', 'trp_ransom_broker_2', 'trp_ransom_broker_3', 'trp_ransom_broker_4', 'trp_ransom_broker_5', 'trp_ransom_broker_6', 'trp_ransom_broker_7', 'trp_ransom_broker_8', 'trp_ransom_broker_9', 'trp_ransom_broker_10', 'trp_tavern_traveler_1', 'trp_tavern_traveler_2', 'trp_tavern_traveler_3', 'trp_tavern_traveler_4', 'trp_tavern_traveler_5', 'trp_tavern_traveler_6', 'trp_tavern_traveler_7', 'trp_tavern_traveler_8', 'trp_tavern_traveler_9', 'trp_tavern_traveler_10', 'trp_tavern_bookseller_1', 'trp_tavern_bookseller_2', 'trp_tavern_minstrel_1', 'trp_tavern_minstrel_2', 'trp_tavern_minstrel_3', 'trp_tavern_minstrel_4', 'trp_tavern_minstrel_5', 'trp_kingdom_heroes_including_player_begin', 'trp_npc1', 'trp_npc2', 'trp_npc3', 'trp_npc4', 'trp_npc5', 'trp_npc6', 'trp_npc7', 'trp_npc8', 'trp_npc9', 'trp_npc10', 'trp_npc11', 'trp_npc12', 'trp_npc13', 'trp_npc14', 'trp_npc15', 'trp_npc16', 'trp_kingdom_1_lord', 'trp_kingdom_2_lord', 'trp_kingdom_3_lord', 'trp_kingdom_4_lord', 'trp_kingdom_5_lord', 'trp_kingdom_6_lord', 'trp_kingdom_7_lord', 'trp_kingdom_8_lord', 'trp_kingdom_9_lord', 'trp_knight_1_1', 'trp_knight_1_2', 'trp_knight_1_3', 'trp_knight_1_4', 'trp_knight_1_5', 'trp_knight_1_6', 'trp_knight_1_7', 'trp_knight_1_8', 'trp_knight_1_9', 'trp_knight_1_10', 'trp_knight_1_11', 'trp_knight_1_12', 'trp_knight_1_13', 'trp_knight_1_14', 'trp_knight_1_15', 'trp_knight_1_16', 'trp_knight_1_17', 'trp_knight_1_18', 'trp_knight_1_19', 'trp_knight_1_20', 'trp_knight_2_1', 'trp_knight_2_2', 'trp_knight_2_3', 'trp_knight_2_4', 'trp_knight_2_5', 'trp_knight_2_6', 'trp_knight_2_7', 'trp_knight_2_8', 'trp_knight_2_9', 'trp_knight_2_10', 'trp_knight_2_11', 'trp_knight_2_12', 'trp_knight_2_13', 'trp_knight_2_14', 'trp_knight_2_15', 'trp_knight_2_16', 'trp_knight_2_17', 'trp_knight_2_18', 'trp_knight_2_19', 'trp_knight_2_20', 'trp_knight_3_1', 'trp_knight_3_2', 'trp_knight_3_3', 'trp_knight_3_4', 'trp_knight_3_5', 'trp_knight_3_6', 'trp_knight_3_7', 'trp_knight_3_8', 'trp_knight_3_9', 'trp_knight_3_10', 'trp_knight_3_11', 'trp_knight_3_12', 'trp_knight_3_13', 'trp_knight_3_14', 'trp_knight_3_15', 'trp_knight_3_16', 'trp_knight_3_17', 'trp_knight_3_18', 'trp_knight_3_19', 'trp_knight_3_20', 'trp_knight_4_1', 'trp_knight_4_2', 'trp_knight_4_3', 'trp_knight_4_4', 'trp_knight_4_5', 'trp_knight_4_6', 'trp_knight_4_7', 'trp_knight_4_8', 'trp_knight_4_9', 'trp_knight_4_10', 'trp_knight_4_11', 'trp_knight_4_12', 'trp_knight_4_13', 'trp_knight_4_14', 'trp_knight_4_15', 'trp_knight_4_16', 'trp_knight_4_17', 'trp_knight_4_18', 'trp_knight_4_19', 'trp_knight_4_20', 'trp_knight_5_1', 'trp_knight_5_2', 'trp_knight_5_3', 'trp_knight_5_4', 'trp_knight_5_5', 'trp_knight_5_6', 'trp_knight_5_7', 'trp_knight_5_8', 'trp_knight_5_9', 'trp_knight_5_10', 'trp_knight_5_11', 'trp_knight_5_12', 'trp_knight_5_13', 'trp_knight_5_14', 'trp_knight_5_15', 'trp_knight_5_16', 'trp_knight_5_17', 'trp_knight_5_18', 'trp_knight_5_19', 'trp_knight_5_20', 'trp_knight_6_1', 'trp_knight_6_2', 'trp_knight_6_3', 'trp_knight_6_4', 'trp_knight_6_5', 'trp_knight_6_6', 'trp_knight_6_7', 'trp_knight_6_8', 'trp_knight_6_9', 'trp_knight_6_10', 'trp_knight_6_11', 'trp_knight_6_12', 'trp_knight_6_13', 'trp_knight_6_14', 'trp_knight_6_15', 'trp_knight_6_16', 'trp_knight_6_17', 'trp_knight_6_18', 'trp_knight_6_19', 'trp_knight_6_20', 'trp_knight_7_1', 'trp_knight_7_2', 'trp_knight_7_3', 'trp_knight_7_4', 'trp_knight_7_5', 'trp_knight_7_6', 'trp_knight_7_7', 'trp_knight_7_8', 'trp_knight_7_9', 'trp_knight_7_10', 'trp_knight_7_11', 'trp_knight_7_12', 'trp_knight_7_13', 'trp_knight_8_1', 'trp_knight_8_2', 'trp_knight_8_3', 'trp_knight_9_1', 'trp_knight_9_2', 'trp_knight_9_3', 'trp_kingdom_1_pretender', 'trp_kingdom_2_pretender', 'trp_kingdom_3_pretender', 'trp_kingdom_4_pretender', 'trp_kingdom_5_pretender', 'trp_kingdom_6_pretender', 'trp_kingdom_7_pretender', 'trp_kingdom_8_pretender', 'trp_kingdom_9_pretender', 'trp_knight_1_1_wife', 'trp_kingdom_1_lady_1', 'trp_kingdom_1_lady_2', 'trp_knight_1_lady_3', 'trp_knight_1_lady_4', 'trp_kingdom_l_lady_5', 'trp_kingdom_1_lady_6', 'trp_kingdom_1_lady_7', 'trp_kingdom_1_lady_8', 'trp_kingdom_1_lady_9', 'trp_kingdom_1_lady_10', 'trp_kingdom_1_lady_11', 'trp_kingdom_1_lady_12', 'trp_kingdom_l_lady_13', 'trp_kingdom_1_lady_14', 'trp_kingdom_1_lady_15', 'trp_kingdom_1_lady_16', 'trp_kingdom_1_lady_17', 'trp_kingdom_1_lady_18', 'trp_kingdom_1_lady_19', 'trp_kingdom_1_lady_20', 'trp_kingdom_2_lady_1', 'trp_kingdom_2_lady_2', 'trp_kingdom_2_lady_3', 'trp_kingdom_2_lady_4', 'trp_kingdom_2_lady_5', 'trp_kingdom_2_lady_6', 'trp_kingdom_2_lady_7', 'trp_kingdom_2_lady_8', 'trp_kingdom_2_lady_9', 'trp_kingdom_2_lady_10', 'trp_kingdom_2_lady_11', 'trp_kingdom_2_lady_12', 'trp_kingdom_2_lady_13', 'trp_kingdom_2_lady_14', 'trp_kingdom_2_lady_15', 'trp_kingdom_2_lady_16', 'trp_kingdom_2_lady_17', 'trp_kingdom_2_lady_18', 'trp_kingdom_2_lady_19', 'trp_kingdom_2_lady_20', 'trp_kingdom_3_lady_1', 'trp_kingdom_3_lady_2', 'trp_kingdom_3_lady_3', 'trp_kingdom_3_lady_4', 'trp_kingdom_3_lady_5', 'trp_kingdom_3_lady_6', 'trp_kingdom_3_lady_7', 'trp_kingdom_3_lady_8', 'trp_kingdom_3_lady_9', 'trp_kingdom_3_lady_10', 'trp_kingdom_3_lady_11', 'trp_kingdom_3_lady_12', 'trp_kingdom_3_lady_13', 'trp_kingdom_3_lady_14', 'trp_kingdom_3_lady_15', 'trp_kingdom_3_lady_16', 'trp_kingdom_3_lady_17', 'trp_kingdom_3_lady_18', 'trp_kingdom_3_lady_19', 'trp_kingdom_3_lady_20', 'trp_kingdom_4_lady_1', 'trp_kingdom_4_lady_2', 'trp_kingdom_4_lady_3', 'trp_kingdom_4_lady_4', 'trp_kingdom_4_lady_5', 'trp_kingdom_4_lady_6', 'trp_kingdom_4_lady_7', 'trp_knight_4_2b_daughter_1', 'trp_kingdom_4_lady_9', 'trp_knight_4_2c_wife_1', 'trp_kingdom_4_lady_11', 'trp_knight_4_2c_daughter', 'trp_knight_4_1b_wife', 'trp_kingdom_4_lady_14', 'trp_knight_4_1b_daughter', 'trp_knight_4_2b_daughter_2', 'trp_kingdom_4_lady_17', 'trp_knight_4_2c_wife_2', 'trp_knight_4_1c_daughter', 'trp_kingdom_4_lady_20', 'trp_kingdom_5_lady_1', 'trp_kingdom_5_lady_2', 'trp_kingdom_5_lady_3', 'trp_kingdom_5_lady_4', 'trp_kingdom_5_5_wife', 'trp_kingdom_5_2b_wife_1', 'trp_kingdom_5_1c_daughter_1', 'trp_kingdom_5_2c_daughter_1', 'trp_kingdom_5_1c_wife_1', 'trp_kingdom_5_2c_wife_1', 'trp_kingdom_5_1c_daughter_2', 'trp_kingdom_5_2c_daughter_2', 'trp_kingdom_5_1b_wife', 'trp_kingdom_5_2b_wife_2', 'trp_kingdom_5_1c_daughter_3', 'trp_kingdom_5_lady_16', 'trp_kingdom_5_1c_wife_2', 'trp_kingdom_5_2c_wife_2', 'trp_kingdom_5_1c_daughter_4', 'trp_kingdom_5_lady_20', 'trp_kingdom_6_lady_1', 'trp_kingdom_6_lady_2', 'trp_kingdom_6_lady_3', 'trp_kingdom_6_lady_4', 'trp_kingdom_6_lady_5', 'trp_kingdom_6_lady_6', 'trp_kingdom_6_lady_7', 'trp_kingdom_6_lady_8', 'trp_kingdom_6_lady_9', 'trp_kingdom_6_lady_10', 'trp_kingdom_6_lady_11', 'trp_kingdom_6_lady_12', 'trp_kingdom_6_lady_13', 'trp_kingdom_6_lady_14', 'trp_kingdom_6_lady_15', 'trp_kingdom_6_lady_16', 'trp_kingdom_6_lady_17', 'trp_kingdom_6_lady_18', 'trp_kingdom_6_lady_19', 'trp_kingdom_6_lady_20', 'trp_kingdom_8_lady_1', 'trp_kingdom_9_lady_1', 'trp_heroes_end', 'trp_town_1_seneschal', 'trp_town_2_seneschal', 'trp_town_3_seneschal', 'trp_town_4_seneschal', 'trp_town_5_seneschal', 'trp_town_6_seneschal', 'trp_town_7_seneschal', 'trp_town_8_seneschal', 'trp_town_9_seneschal', 'trp_town_10_seneschal', 'trp_town_11_seneschal', 'trp_town_12_seneschal', 'trp_town_13_seneschal', 'trp_town_14_seneschal', 'trp_town_15_seneschal', 'trp_town_16_seneschal', 'trp_town_17_seneschal', 'trp_town_18_seneschal', 'trp_town_19_seneschal', 'trp_town_20_seneschal', 'trp_town_21_seneschal', 'trp_town_22_seneschal', 'trp_town_23_seneschal', 'trp_castle_1_seneschal', 'trp_castle_2_seneschal', 'trp_castle_3_seneschal', 'trp_castle_4_seneschal', 'trp_castle_5_seneschal', 'trp_castle_6_seneschal', 'trp_castle_7_seneschal', 'trp_castle_8_seneschal', 'trp_castle_9_seneschal', 'trp_castle_10_seneschal', 'trp_castle_11_seneschal', 'trp_castle_12_seneschal', 'trp_castle_13_seneschal', 'trp_castle_14_seneschal', 'trp_castle_15_seneschal', 'trp_castle_16_seneschal', 'trp_castle_17_seneschal', 'trp_castle_18_seneschal', 'trp_castle_19_seneschal', 'trp_castle_20_seneschal', 'trp_castle_21_seneschal', 'trp_castle_22_seneschal', 'trp_castle_23_seneschal', 'trp_castle_24_seneschal', 'trp_castle_25_seneschal', 'trp_castle_26_seneschal', 'trp_castle_27_seneschal', 'trp_castle_28_seneschal', 'trp_castle_29_seneschal', 'trp_castle_30_seneschal', 'trp_castle_31_seneschal', 'trp_castle_32_seneschal', 'trp_castle_33_seneschal', 'trp_castle_34_seneschal', 'trp_castle_35_seneschal', 'trp_castle_36_seneschal', 'trp_castle_37_seneschal', 'trp_castle_38_seneschal', 'trp_castle_39_seneschal', 'trp_castle_40_seneschal', 'trp_castle_41_seneschal', 'trp_castle_42_seneschal', 'trp_castle_43_seneschal', 'trp_castle_44_seneschal', 'trp_castle_45_seneschal', 'trp_castle_46_seneschal', 'trp_castle_47_seneschal', 'trp_castle_48_seneschal', 'trp_castle_49_seneschal', 'trp_castle_50_seneschal', 'trp_castle_51_seneschal', 'trp_castle_52_seneschal', 'trp_castle_53_seneschal', 'trp_castle_54_seneschal', 'trp_castle_55_seneschal', 'trp_castle_56_seneschal', 'trp_castle_57_seneschal', 'trp_castle_58_seneschal', 'trp_castle_59_seneschal', 'trp_castle_60_seneschal', 'trp_castle_61_seneschal', 'trp_castle_62_seneschal', 'trp_castle_63_seneschal', 'trp_castle_64_seneschal', 'trp_castle_65_seneschal', 'trp_castle_66_seneschal', 'trp_castle_67_seneschal', 'trp_castle_68_seneschal', 'trp_castle_69_seneschal', 'trp_castle_70_seneschal', 'trp_town_1_arena_master', 'trp_town_2_arena_master', 'trp_town_3_arena_master', 'trp_town_4_arena_master', 'trp_town_5_arena_master', 'trp_town_6_arena_master', 'trp_town_7_arena_master', 'trp_town_8_arena_master', 'trp_town_9_arena_master', 'trp_town_10_arena_master', 'trp_town_11_arena_master', 'trp_town_12_arena_master', 'trp_town_13_arena_master', 'trp_town_14_arena_master', 'trp_town_15_arena_master', 'trp_town_16_arena_master', 'trp_town_17_arena_master', 'trp_town_18_arena_master', 'trp_town_19_arena_master', 'trp_town_20_arena_master', 'trp_town_21_arena_master', 'trp_town_22_arena_master', 'trp_town_23_arena_master', 'trp_town_1_armorer', 'trp_town_2_armorer', 'trp_town_3_armorer', 'trp_town_4_armorer', 'trp_town_5_armorer', 'trp_town_6_armorer', 'trp_town_7_armorer', 'trp_town_8_armorer', 'trp_town_9_armorer', 'trp_town_10_armorer', 'trp_town_11_armorer', 'trp_town_12_armorer', 'trp_town_13_armorer', 'trp_town_14_armorer', 'trp_town_15_armorer', 'trp_town_16_armorer', 'trp_town_17_armorer', 'trp_town_18_armorer', 'trp_town_19_armorer', 'trp_town_20_armorer', 'trp_town_21_armorer', 'trp_town_22_armorer', 'trp_town_23_armorer', 'trp_town_1_weaponsmith', 'trp_town_2_weaponsmith', 'trp_town_3_weaponsmith', 'trp_town_4_weaponsmith', 'trp_town_5_weaponsmith', 'trp_town_6_weaponsmith', 'trp_town_7_weaponsmith', 'trp_town_8_weaponsmith', 'trp_town_9_weaponsmith', 'trp_town_10_weaponsmith', 'trp_town_11_weaponsmith', 'trp_town_12_weaponsmith', 'trp_town_13_weaponsmith', 'trp_town_14_weaponsmith', 'trp_town_15_weaponsmith', 'trp_town_16_weaponsmith', 'trp_town_17_weaponsmith', 'trp_town_18_weaponsmith', 'trp_town_19_weaponsmith', 'trp_town_20_weaponsmith', 'trp_town_21_weaponsmith', 'trp_town_22_weaponsmith', 'trp_town_23_weaponsmith', 'trp_town_1_tavernkeeper', 'trp_town_2_tavernkeeper', 'trp_town_3_tavernkeeper', 'trp_town_4_tavernkeeper', 'trp_town_5_tavernkeeper', 'trp_town_6_tavernkeeper', 'trp_town_7_tavernkeeper', 'trp_town_8_tavernkeeper', 'trp_town_9_tavernkeeper', 'trp_town_10_tavernkeeper', 'trp_town_11_tavernkeeper', 'trp_town_12_tavernkeeper', 'trp_town_13_tavernkeeper', 'trp_town_14_tavernkeeper', 'trp_town_15_tavernkeeper', 'trp_town_16_tavernkeeper', 'trp_town_17_tavernkeeper', 'trp_town_18_tavernkeeper', 'trp_town_19_tavernkeeper', 'trp_town_20_tavernkeeper', 'trp_town_21_tavernkeeper', 'trp_town_22_tavernkeeper', 'trp_town_23_tavernkeeper', 'trp_town_1_merchant', 'trp_town_2_merchant', 'trp_town_3_merchant', 'trp_town_4_merchant', 'trp_town_5_merchant', 'trp_town_6_merchant', 'trp_town_7_merchant', 'trp_town_8_merchant', 'trp_town_9_merchant', 'trp_town_10_merchant', 'trp_town_11_merchant', 'trp_town_12_merchant', 'trp_town_13_merchant', 'trp_town_14_merchant', 'trp_town_15_merchant', 'trp_town_16_merchant', 'trp_town_17_merchant', 'trp_town_18_merchant', 'trp_town_19_merchant', 'trp_town_20_merchant', 'trp_town_21_merchant', 'trp_town_22_merchant', 'trp_town_23_merchant', 'trp_salt_mine_merchant', 'trp_town_1_horse_merchant', 'trp_town_2_horse_merchant', 'trp_town_3_horse_merchant', 'trp_town_4_horse_merchant', 'trp_town_5_horse_merchant', 'trp_town_6_horse_merchant', 'trp_town_7_horse_merchant', 'trp_town_8_horse_merchant', 'trp_town_9_horse_merchant', 'trp_town_10_horse_merchant', 'trp_town_11_horse_merchant', 'trp_town_12_horse_merchant', 'trp_town_13_horse_merchant', 'trp_town_14_horse_merchant', 'trp_town_15_horse_merchant', 'trp_town_16_horse_merchant', 'trp_town_17_horse_merchant', 'trp_town_18_horse_merchant', 'trp_town_19_horse_merchant', 'trp_town_20_horse_merchant', 'trp_town_21_horse_merchant', 'trp_town_22_horse_merchant', 'trp_town_23_horse_merchant', 'trp_town_1_mayor', 'trp_town_2_mayor', 'trp_town_3_mayor', 'trp_town_4_mayor', 'trp_town_5_mayor', 'trp_town_6_mayor', 'trp_town_7_mayor', 'trp_town_8_mayor', 'trp_town_9_mayor', 'trp_town_10_mayor', 'trp_town_11_mayor', 'trp_town_12_mayor', 'trp_town_13_mayor', 'trp_town_14_mayor', 'trp_town_15_mayor', 'trp_town_16_mayor', 'trp_town_17_mayor', 'trp_town_18_mayor', 'trp_town_19_mayor', 'trp_town_20_mayor', 'trp_town_21_mayor', 'trp_town_22_mayor', 'trp_town_23_mayor', 'trp_village_1_elder', 'trp_village_2_elder', 'trp_village_3_elder', 'trp_village_4_elder', 'trp_village_5_elder', 'trp_village_6_elder', 'trp_village_7_elder', 'trp_village_8_elder', 'trp_village_9_elder', 'trp_village_10_elder', 'trp_village_11_elder', 'trp_village_12_elder', 'trp_village_13_elder', 'trp_village_14_elder', 'trp_village_15_elder', 'trp_village_16_elder', 'trp_village_17_elder', 'trp_village_18_elder', 'trp_village_19_elder', 'trp_village_20_elder', 'trp_village_21_elder', 'trp_village_22_elder', 'trp_village_23_elder', 'trp_village_24_elder', 'trp_village_25_elder', 'trp_village_26_elder', 'trp_village_27_elder', 'trp_village_28_elder', 'trp_village_29_elder', 'trp_village_30_elder', 'trp_village_31_elder', 'trp_village_32_elder', 'trp_village_33_elder', 'trp_village_34_elder', 'trp_village_35_elder', 'trp_village_36_elder', 'trp_village_37_elder', 'trp_village_38_elder', 'trp_village_39_elder', 'trp_village_40_elder', 'trp_village_41_elder', 'trp_village_42_elder', 'trp_village_43_elder', 'trp_village_44_elder', 'trp_village_45_elder', 'trp_village_46_elder', 'trp_village_47_elder', 'trp_village_48_elder', 'trp_village_49_elder', 'trp_village_50_elder', 'trp_village_51_elder', 'trp_village_52_elder', 'trp_village_53_elder', 'trp_village_54_elder', 'trp_village_55_elder', 'trp_village_56_elder', 'trp_village_57_elder', 'trp_village_58_elder', 'trp_village_59_elder', 'trp_village_60_elder', 'trp_village_61_elder', 'trp_village_62_elder', 'trp_village_63_elder', 'trp_village_64_elder', 'trp_village_65_elder', 'trp_village_66_elder', 'trp_village_67_elder', 'trp_village_68_elder', 'trp_village_69_elder', 'trp_village_70_elder', 'trp_village_71_elder', 'trp_village_72_elder', 'trp_village_73_elder', 'trp_village_74_elder', 'trp_village_75_elder', 'trp_village_76_elder', 'trp_village_77_elder', 'trp_village_78_elder', 'trp_village_79_elder', 'trp_village_80_elder', 'trp_village_81_elder', 'trp_village_82_elder', 'trp_village_83_elder', 'trp_village_84_elder', 'trp_village_85_elder', 'trp_village_86_elder', 'trp_village_87_elder', 'trp_village_88_elder', 'trp_village_89_elder', 'trp_village_90_elder', 'trp_village_91_elder', 'trp_village_92_elder', 'trp_village_93_elder', 'trp_village_94_elder', 'trp_village_95_elder', 'trp_village_96_elder', 'trp_village_97_elder', 'trp_village_98_elder', 'trp_village_99_elder', 'trp_village_100_elder', 'trp_village_101_elder', 'trp_village_102_elder', 'trp_village_103_elder', 'trp_village_104_elder', 'trp_village_105_elder', 'trp_village_106_elder', 'trp_village_107_elder', 'trp_village_108_elder', 'trp_village_109_elder', 'trp_village_110_elder', 'trp_village_111_elder', 'trp_village_112_elder', 'trp_merchants_end', 'trp_town_1_master_craftsman', 'trp_town_2_master_craftsman', 'trp_town_3_master_craftsman', 'trp_town_4_master_craftsman', 'trp_town_5_master_craftsman', 'trp_town_6_master_craftsman', 'trp_town_7_master_craftsman', 'trp_town_8_master_craftsman', 'trp_town_9_master_craftsman', 'trp_town_10_master_craftsman', 'trp_town_11_master_craftsman', 'trp_town_12_master_craftsman', 'trp_town_13_master_craftsman', 'trp_town_14_master_craftsman', 'trp_town_15_master_craftsman', 'trp_town_16_master_craftsman', 'trp_town_17_master_craftsman', 'trp_town_18_master_craftsman', 'trp_town_19_master_craftsman', 'trp_town_20_master_craftsman', 'trp_town_21_master_craftsman', 'trp_town_22_master_craftsman', 'trp_town_23_master_craftsman', 'trp_zendar_chest', 'trp_tutorial_chest_1', 'trp_tutorial_chest_2', 'trp_bonus_chest_1', 'trp_bonus_chest_2', 'trp_bonus_chest_3', 'trp_household_possessions', 'trp_temp_array_a', 'trp_temp_array_b', 'trp_temp_array_c', 'trp_temp_array_d', 'trp_temp_array_e', 'trp_temp_array_f', 'trp_temp_array_x', 'trp_temp_array_y', 'trp_temp_array_lock', 'trp_temp_array_sort', 'trp_stack_selection_amounts', 'trp_stack_selection_ids', 'trp_notification_menu_types', 'trp_notification_menu_var1', 'trp_notification_menu_var2', 'trp_banner_background_color_array', 'trp_multiplayer_data', 'trp_local_merchant', 'trp_tax_rebel', 'trp_trainee_peasant', 'trp_fugitive', 'trp_belligerent_drunk', 'trp_hired_assassin', 'trp_fight_promoter', 'trp_spy', 'trp_spy_partner', 'trp_nurse_for_lady', 'trp_temporary_minister', 'trp_quick_battle_6_player', 'trp_swadian_crossbowman_multiplayer_ai', 'trp_swadian_infantry_multiplayer_ai', 'trp_swadian_man_at_arms_multiplayer_ai', 'trp_vaegir_archer_multiplayer_ai', 'trp_vaegir_spearman_multiplayer_ai', 'trp_vaegir_horseman_multiplayer_ai', 'trp_khergit_dismounted_lancer_multiplayer_ai', 'trp_khergit_veteran_horse_archer_multiplayer_ai', 'trp_khergit_lancer_multiplayer_ai', 'trp_nord_veteran_multiplayer_ai', 'trp_nord_scout_multiplayer_ai', 'trp_nord_archer_multiplayer_ai', 'trp_rhodok_veteran_crossbowman_multiplayer_ai', 'trp_rhodok_veteran_spearman_multiplayer_ai', 'trp_rhodok_scout_multiplayer_ai', 'trp_sarranid_infantry_multiplayer_ai', 'trp_sarranid_archer_multiplayer_ai', 'trp_sarranid_horseman_multiplayer_ai', 'trp_swadian_crossbowman_multiplayer', 'trp_swadian_infantry_multiplayer', 'trp_swadian_man_at_arms_multiplayer', 'trp_vaegir_archer_multiplayer', 'trp_vaegir_spearman_multiplayer', 'trp_vaegir_horseman_multiplayer', 'trp_khergit_veteran_horse_archer_multiplayer', 'trp_khergit_infantry_multiplayer', 'trp_khergit_lancer_multiplayer', 'trp_nord_archer_multiplayer', 'trp_nord_veteran_multiplayer', 'trp_nord_scout_multiplayer', 'trp_rhodok_veteran_crossbowman_multiplayer', 'trp_rhodok_sergeant_multiplayer', 'trp_rhodok_horseman_multiplayer', 'trp_sarranid_archer_multiplayer', 'trp_sarranid_footman_multiplayer', 'trp_sarranid_mamluke_multiplayer', 'trp_multiplayer_end', 'trp_log_array_entry_type', 'trp_log_array_entry_time', 'trp_log_array_actor', 'trp_log_array_center_object', 'trp_log_array_center_object_lord', 'trp_log_array_center_object_faction', 'trp_log_array_troop_object', 'trp_log_array_troop_object_faction', 'trp_log_array_faction_object', 'trp_quick_battle_troop_1', 'trp_quick_battle_troop_2', 'trp_quick_battle_troop_3', 'trp_quick_battle_troop_4', 'trp_quick_battle_troop_5', 'trp_quick_battle_troop_6', 'trp_quick_battle_troop_7', 'trp_quick_battle_troop_8', 'trp_quick_battle_troop_9', 'trp_quick_battle_troop_10', 'trp_quick_battle_troop_11', 'trp_quick_battle_troops_end', 'trp_tutorial_fighter_1', 'trp_tutorial_fighter_2', 'trp_tutorial_fighter_3', 'trp_tutorial_fighter_4', 'trp_tutorial_archer_1', 'trp_tutorial_master_archer', 'trp_tutorial_rider_1', 'trp_tutorial_rider_2', 'trp_tutorial_master_horseman', 'trp_swadian_merchant', 'trp_vaegir_merchant', 'trp_khergit_merchant', 'trp_nord_merchant', 'trp_rhodok_merchant', 'trp_sarranid_merchant', 'trp_startup_merchants_end', 'trp_sea_raider_leader', 'trp_looter_leader', 'trp_bandit_leaders_end', 'trp_relative_of_merchant', 'trp_relative_of_merchants_end', 'trp_dplmc_chamberlain', 'trp_dplmc_constable', 'trp_dplmc_chancellor', 'trp_dplmc_messenger', 'trp_dplmc_scout', 'trp_dplmc_recruiter', 'trp_tpe_presobj', 'trp_tpe_xp_table', 'trp_tpe_array_static_troops', 'trp_tpe_array_sorted_troops', 'trp_tpe_array_tournament_stats', 'trp_tpe_settings', 'trp_tpe_appearance', 'trp_tpe_weapons', 'trp_tpe_center_menus', 'trp_tpe_options', 'trp_tpe_generic_troop_1', 'trp_tpe_generic_troop_2', 'trp_tpe_generic_troop_3', 'trp_tpe_generic_troop_4', 'trp_tpe_generic_troop_5', 'trp_tpe_generic_troop_6', 'trp_tpe_generic_troop_7', 'trp_tpe_generic_troop_8', 'trp_tpe_generic_troop_9', 'trp_tpe_generic_troop_10', 'trp_tpe_generic_troop_11', 'trp_tpe_generic_troop_12', 'trp_tpe_generic_troop_13', 'trp_tpe_generic_troop_14', 'trp_tpe_generic_troop_15', 'trp_tpe_generic_troop_16', 'trp_tpe_generic_troop_17', 'trp_tpe_generic_troop_18', 'trp_tpe_generic_troop_19', 'trp_tpe_generic_troop_20', 'trp_tpe_generic_troop_21', 'trp_tpe_generic_troop_22', 'trp_tpe_generic_troop_23', 'trp_tpe_generic_troop_24', 'trp_tpe_generic_troop_25', 'trp_tpe_generic_troop_26', 'trp_tpe_generic_troop_27', 'trp_tpe_generic_troop_28', 'trp_tpe_generic_troop_29', 'trp_tpe_generic_troop_30', 'trp_tpe_generic_troop_31', 'trp_tpe_generic_troop_32', 'trp_black_khergit_guard', 'trp_dark_knight', 'trp_dark_hunter', 'trp_brothel_madam', 'trp_prostitute', 'trp_courtesan', 'trp_new_troops_end', 'trp_coop_companion_equipment_ui_0', 'trp_coop_companion_equipment_ui_0_f', 'trp_coop_companion_equipment_ui_1', 'trp_coop_companion_equipment_ui_1_f', 'trp_coop_companion_equipment_sets_end', 'trp_dplmc_pool_2', 'trp_dplmc_pool_3', 'trp_cstm_custom_troop_1_tier_0_0_0_dummy', 'trp_cstm_custom_troop_1_tier_0_0_1_dummy', 'trp_cstm_custom_troop_1_tier_0_0_2_dummy', 'trp_cstm_custom_troop_1_tier_0_0_3_dummy', 'trp_cstm_custom_troop_1_tier_0_0_4_dummy', 'trp_cstm_custom_troop_1_tier_0_0_5_dummy', 'trp_cstm_custom_troop_1_tier_0_0_6_dummy', 'trp_cstm_custom_troop_1_tier_1_0_0_dummy', 'trp_cstm_custom_troop_1_tier_1_0_1_dummy', 'trp_cstm_custom_troop_1_tier_1_0_2_dummy', 'trp_cstm_custom_troop_1_tier_1_0_3_dummy', 'trp_cstm_custom_troop_1_tier_1_0_4_dummy', 'trp_cstm_custom_troop_1_tier_1_0_5_dummy', 'trp_cstm_custom_troop_1_tier_1_0_6_dummy', 'trp_cstm_custom_troop_2_tiers_0_0_0_dummy', 'trp_cstm_custom_troop_2_tiers_0_0_1_dummy', 'trp_cstm_custom_troop_2_tiers_0_1_1_dummy', 'trp_cstm_custom_troop_2_tiers_0_0_2_dummy', 'trp_cstm_custom_troop_2_tiers_0_1_2_dummy', 'trp_cstm_custom_troop_2_tiers_0_0_3_dummy', 'trp_cstm_custom_troop_2_tiers_0_1_3_dummy', 'trp_cstm_custom_troop_2_tiers_0_0_4_dummy', 'trp_cstm_custom_troop_2_tiers_0_1_4_dummy', 'trp_cstm_custom_troop_2_tiers_0_0_5_dummy', 'trp_cstm_custom_troop_2_tiers_0_1_5_dummy', 'trp_cstm_custom_troop_2_tiers_1_0_0_dummy', 'trp_cstm_custom_troop_2_tiers_1_0_1_dummy', 'trp_cstm_custom_troop_2_tiers_1_1_1_dummy', 'trp_cstm_custom_troop_2_tiers_1_0_2_dummy', 'trp_cstm_custom_troop_2_tiers_1_1_2_dummy', 'trp_cstm_custom_troop_2_tiers_1_0_3_dummy', 'trp_cstm_custom_troop_2_tiers_1_1_3_dummy', 'trp_cstm_custom_troop_2_tiers_1_0_4_dummy', 'trp_cstm_custom_troop_2_tiers_1_1_4_dummy', 'trp_cstm_custom_troop_2_tiers_1_0_5_dummy', 'trp_cstm_custom_troop_2_tiers_1_1_5_dummy', 'trp_cstm_custom_troop_3_tiers_0_0_0_dummy', 'trp_cstm_custom_troop_3_tiers_0_0_1_dummy', 'trp_cstm_custom_troop_3_tiers_0_1_1_dummy', 'trp_cstm_custom_troop_3_tiers_0_0_2_dummy', 'trp_cstm_custom_troop_3_tiers_0_1_2_dummy', 'trp_cstm_custom_troop_3_tiers_0_2_2_dummy', 'trp_cstm_custom_troop_3_tiers_0_0_3_dummy', 'trp_cstm_custom_troop_3_tiers_0_1_3_dummy', 'trp_cstm_custom_troop_3_tiers_0_2_3_dummy', 'trp_cstm_custom_troop_3_tiers_0_0_4_dummy', 'trp_cstm_custom_troop_3_tiers_0_1_4_dummy', 'trp_cstm_custom_troop_3_tiers_0_2_4_dummy', 'trp_cstm_custom_troop_3_tiers_1_0_0_dummy', 'trp_cstm_custom_troop_3_tiers_1_0_1_dummy', 'trp_cstm_custom_troop_3_tiers_1_1_1_dummy', 'trp_cstm_custom_troop_3_tiers_1_0_2_dummy', 'trp_cstm_custom_troop_3_tiers_1_1_2_dummy', 'trp_cstm_custom_troop_3_tiers_1_2_2_dummy', 'trp_cstm_custom_troop_3_tiers_1_0_3_dummy', 'trp_cstm_custom_troop_3_tiers_1_1_3_dummy', 'trp_cstm_custom_troop_3_tiers_1_2_3_dummy', 'trp_cstm_custom_troop_3_tiers_1_0_4_dummy', 'trp_cstm_custom_troop_3_tiers_1_1_4_dummy', 'trp_cstm_custom_troop_3_tiers_1_2_4_dummy', 'trp_cstm_presentation_troop_0', 'trp_cstm_presentation_troop_1', 'trp_cstm_custom_troop_dummies_end', 'trp_cstm_inventory_values', 'trp_cstm_proficiency_requirements', 'trp_cstm_items_horses', 'trp_cstm_items_one_handed_weapons', 'trp_cstm_items_two_handed_weapons', 'trp_cstm_items_polearms', 'trp_cstm_items_arrows', 'trp_cstm_items_bolts', 'trp_cstm_items_shields', 'trp_cstm_items_bows', 'trp_cstm_items_crossbows', 'trp_cstm_items_throwing_weapons', 'trp_cstm_items_caps_and_helmets', 'trp_cstm_items_body_armour', 'trp_cstm_items_boots_and_greaves', 'trp_cstm_items_gloves_and_gauntlets', 'trp_cstm_items_pistols', 'trp_cstm_items_bullets', 'trp_cstm_overlay_troops', 'trp_cstm_overlay_items', 'trp_cstm_overlay_is_store_item', 'trp_cstm_overlay_is_attribute_box', 'trp_cstm_overlay_attribute', 'trp_cstm_overlay_is_skill_box', 'trp_cstm_overlay_skill', 'trp_cstm_overlay_is_proficiency_box', 'trp_cstm_overlay_proficiency', 'trp_cstm_load_check', 'trp_cstm_custom_troop_4_0_0_0', 'trp_cstm_custom_troop_4_0_1_0', 'trp_cstm_custom_troop_4_0_2_0', 'trp_cstm_custom_troop_4_0_3_0', 'trp_cstm_custom_troop_4_0_4_0', 'trp_cstm_custom_troop_4_0_5_0', 'trp_cstm_custom_troop_4_0_6_0', 'trp_cstm_custom_troop_4_0_7_0', 'trp_cstm_custom_troop_4_0_8_0', 'trp_cstm_custom_troop_4_0_9_0', 'trp_cstm_custom_troop_4_0_10_0', 'trp_cstm_custom_troop_4_0_11_0', 'trp_cstm_custom_troop_4_0_12_0', 'trp_cstm_custom_troop_4_0_13_0', 'trp_cstm_custom_troop_4_0_14_0', 'trp_cstm_custom_troop_4_0_15_0', 'trp_cstm_custom_troop_4_0_16_0', 'trp_cstm_custom_troop_4_0_17_0', 'trp_cstm_custom_troop_4_0_18_0', 'trp_cstm_custom_troop_4_0_19_0', 'trp_cstm_custom_troop_4_0_20_0', 'trp_cstm_custom_troop_4_0_21_0', 'trp_cstm_custom_troop_4_1_0_0', 'trp_cstm_custom_troop_4_1_1_0', 'trp_cstm_custom_troop_4_1_2_0', 'trp_cstm_custom_troop_4_1_3_0', 'trp_cstm_custom_troop_4_1_4_0', 'trp_cstm_custom_troop_4_1_5_0', 'trp_cstm_custom_troop_4_1_6_0', 'trp_cstm_custom_troop_4_1_7_0', 'trp_cstm_custom_troop_4_1_8_0', 'trp_cstm_custom_troop_4_1_9_0', 'trp_cstm_custom_troop_4_1_10_0', 'trp_cstm_custom_troop_4_1_11_0', 'trp_cstm_custom_troop_4_1_12_0', 'trp_cstm_custom_troop_4_1_13_0', 'trp_cstm_custom_troop_4_1_14_0', 'trp_cstm_custom_troop_4_1_15_0', 'trp_cstm_custom_troop_4_1_16_0', 'trp_cstm_custom_troop_4_1_17_0', 'trp_cstm_custom_troop_4_1_18_0', 'trp_cstm_custom_troop_4_1_19_0', 'trp_cstm_custom_troop_4_1_20_0', 'trp_cstm_custom_troop_4_1_21_0', 'trp_cstm_custom_troop_4_end', 'trp_cstm_custom_troop_5_0_0_0', 'trp_cstm_custom_troop_5_0_1_0', 'trp_cstm_custom_troop_5_0_2_0', 'trp_cstm_custom_troop_5_0_3_0', 'trp_cstm_custom_troop_5_0_4_0', 'trp_cstm_custom_troop_5_0_5_0', 'trp_cstm_custom_troop_5_0_6_0', 'trp_cstm_custom_troop_5_0_7_0', 'trp_cstm_custom_troop_5_0_8_0', 'trp_cstm_custom_troop_5_0_9_0', 'trp_cstm_custom_troop_5_1_0_0', 'trp_cstm_custom_troop_5_1_1_0', 'trp_cstm_custom_troop_5_1_2_0', 'trp_cstm_custom_troop_5_1_3_0', 'trp_cstm_custom_troop_5_1_4_0', 'trp_cstm_custom_troop_5_1_5_0', 'trp_cstm_custom_troop_5_1_6_0', 'trp_cstm_custom_troop_5_1_7_0', 'trp_cstm_custom_troop_5_1_8_0', 'trp_cstm_custom_troop_5_1_9_0', 'trp_cstm_custom_troop_5_end', 'trp_cstm_custom_troop_6_0_0_0', 'trp_cstm_custom_troop_6_0_1_0', 'trp_cstm_custom_troop_6_0_2_0', 'trp_cstm_custom_troop_6_0_3_0', 'trp_cstm_custom_troop_6_0_4_0', 'trp_cstm_custom_troop_6_0_5_0', 'trp_cstm_custom_troop_6_1_0_0', 'trp_cstm_custom_troop_6_1_1_0', 'trp_cstm_custom_troop_6_1_2_0', 'trp_cstm_custom_troop_6_1_3_0', 'trp_cstm_custom_troop_6_1_4_0', 'trp_cstm_custom_troop_6_1_5_0', 'trp_cstm_custom_troop_6_end', 'trp_cstm_custom_troop_7_0_0_0', 'trp_cstm_custom_troop_7_0_1_0', 'trp_cstm_custom_troop_7_0_2_0', 'trp_cstm_custom_troop_7_0_3_0', 'trp_cstm_custom_troop_7_0_4_0', 'trp_cstm_custom_troop_7_0_5_0', 'trp_cstm_custom_troop_7_0_6_0', 'trp_cstm_custom_troop_7_0_7_0', 'trp_cstm_custom_troop_7_0_8_0', 'trp_cstm_custom_troop_7_1_0_0', 'trp_cstm_custom_troop_7_1_1_0', 'trp_cstm_custom_troop_7_1_2_0', 'trp_cstm_custom_troop_7_1_3_0', 'trp_cstm_custom_troop_7_1_4_0', 'trp_cstm_custom_troop_7_1_5_0', 'trp_cstm_custom_troop_7_1_6_0', 'trp_cstm_custom_troop_7_1_7_0', 'trp_cstm_custom_troop_7_1_8_0', 'trp_cstm_custom_troop_7_end', 'trp_cstm_custom_troop_8_0_0_0', 'trp_cstm_custom_troop_8_0_1_0', 'trp_cstm_custom_troop_8_0_2_0', 'trp_cstm_custom_troop_8_0_3_0', 'trp_cstm_custom_troop_8_0_4_0', 'trp_cstm_custom_troop_8_0_5_0', 'trp_cstm_custom_troop_8_0_6_0', 'trp_cstm_custom_troop_8_0_7_0', 'trp_cstm_custom_troop_8_0_8_0', 'trp_cstm_custom_troop_8_1_0_0', 'trp_cstm_custom_troop_8_1_1_0', 'trp_cstm_custom_troop_8_1_2_0', 'trp_cstm_custom_troop_8_1_3_0', 'trp_cstm_custom_troop_8_1_4_0', 'trp_cstm_custom_troop_8_1_5_0', 'trp_cstm_custom_troop_8_1_6_0', 'trp_cstm_custom_troop_8_1_7_0', 'trp_cstm_custom_troop_8_1_8_0', 'trp_cstm_custom_troop_8_end', 'trp_cstm_custom_troop_4_0_0_0_dummy', 'trp_cstm_custom_troop_4_0_1_0_dummy', 'trp_cstm_custom_troop_4_0_2_0_dummy', 'trp_cstm_custom_troop_4_0_3_0_dummy', 'trp_cstm_custom_troop_4_0_4_0_dummy', 'trp_cstm_custom_troop_4_0_5_0_dummy', 'trp_cstm_custom_troop_4_0_6_0_dummy', 'trp_cstm_custom_troop_4_0_7_0_dummy', 'trp_cstm_custom_troop_4_0_8_0_dummy', 'trp_cstm_custom_troop_4_0_9_0_dummy', 'trp_cstm_custom_troop_4_0_10_0_dummy', 'trp_cstm_custom_troop_4_0_11_0_dummy', 'trp_cstm_custom_troop_4_0_12_0_dummy', 'trp_cstm_custom_troop_4_0_13_0_dummy', 'trp_cstm_custom_troop_4_0_14_0_dummy', 'trp_cstm_custom_troop_4_0_15_0_dummy', 'trp_cstm_custom_troop_4_0_16_0_dummy', 'trp_cstm_custom_troop_4_0_17_0_dummy', 'trp_cstm_custom_troop_4_0_18_0_dummy', 'trp_cstm_custom_troop_4_0_19_0_dummy', 'trp_cstm_custom_troop_4_0_20_0_dummy', 'trp_cstm_custom_troop_4_0_21_0_dummy', 'trp_cstm_custom_troop_4_1_0_0_dummy', 'trp_cstm_custom_troop_4_1_1_0_dummy', 'trp_cstm_custom_troop_4_1_2_0_dummy', 'trp_cstm_custom_troop_4_1_3_0_dummy', 'trp_cstm_custom_troop_4_1_4_0_dummy', 'trp_cstm_custom_troop_4_1_5_0_dummy', 'trp_cstm_custom_troop_4_1_6_0_dummy', 'trp_cstm_custom_troop_4_1_7_0_dummy', 'trp_cstm_custom_troop_4_1_8_0_dummy', 'trp_cstm_custom_troop_4_1_9_0_dummy', 'trp_cstm_custom_troop_4_1_10_0_dummy', 'trp_cstm_custom_troop_4_1_11_0_dummy', 'trp_cstm_custom_troop_4_1_12_0_dummy', 'trp_cstm_custom_troop_4_1_13_0_dummy', 'trp_cstm_custom_troop_4_1_14_0_dummy', 'trp_cstm_custom_troop_4_1_15_0_dummy', 'trp_cstm_custom_troop_4_1_16_0_dummy', 'trp_cstm_custom_troop_4_1_17_0_dummy', 'trp_cstm_custom_troop_4_1_18_0_dummy', 'trp_cstm_custom_troop_4_1_19_0_dummy', 'trp_cstm_custom_troop_4_1_20_0_dummy', 'trp_cstm_custom_troop_4_1_21_0_dummy', 'trp_cstm_custom_troop_5_0_0_0_dummy', 'trp_cstm_custom_troop_5_0_1_0_dummy', 'trp_cstm_custom_troop_5_0_2_0_dummy', 'trp_cstm_custom_troop_5_0_3_0_dummy', 'trp_cstm_custom_troop_5_0_4_0_dummy', 'trp_cstm_custom_troop_5_0_5_0_dummy', 'trp_cstm_custom_troop_5_0_6_0_dummy', 'trp_cstm_custom_troop_5_0_7_0_dummy', 'trp_cstm_custom_troop_5_0_8_0_dummy', 'trp_cstm_custom_troop_5_0_9_0_dummy', 'trp_cstm_custom_troop_5_1_0_0_dummy', 'trp_cstm_custom_troop_5_1_1_0_dummy', 'trp_cstm_custom_troop_5_1_2_0_dummy', 'trp_cstm_custom_troop_5_1_3_0_dummy', 'trp_cstm_custom_troop_5_1_4_0_dummy', 'trp_cstm_custom_troop_5_1_5_0_dummy', 'trp_cstm_custom_troop_5_1_6_0_dummy', 'trp_cstm_custom_troop_5_1_7_0_dummy', 'trp_cstm_custom_troop_5_1_8_0_dummy', 'trp_cstm_custom_troop_5_1_9_0_dummy', 'trp_cstm_custom_troop_6_0_0_0_dummy', 'trp_cstm_custom_troop_6_0_1_0_dummy', 'trp_cstm_custom_troop_6_0_2_0_dummy', 'trp_cstm_custom_troop_6_0_3_0_dummy', 'trp_cstm_custom_troop_6_0_4_0_dummy', 'trp_cstm_custom_troop_6_0_5_0_dummy', 'trp_cstm_custom_troop_6_1_0_0_dummy', 'trp_cstm_custom_troop_6_1_1_0_dummy', 'trp_cstm_custom_troop_6_1_2_0_dummy', 'trp_cstm_custom_troop_6_1_3_0_dummy', 'trp_cstm_custom_troop_6_1_4_0_dummy', 'trp_cstm_custom_troop_6_1_5_0_dummy', 'trp_cstm_custom_troop_7_0_0_0_dummy', 'trp_cstm_custom_troop_7_0_1_0_dummy', 'trp_cstm_custom_troop_7_0_2_0_dummy', 'trp_cstm_custom_troop_7_0_3_0_dummy', 'trp_cstm_custom_troop_7_0_4_0_dummy', 'trp_cstm_custom_troop_7_0_5_0_dummy', 'trp_cstm_custom_troop_7_0_6_0_dummy', 'trp_cstm_custom_troop_7_0_7_0_dummy', 'trp_cstm_custom_troop_7_0_8_0_dummy', 'trp_cstm_custom_troop_7_1_0_0_dummy', 'trp_cstm_custom_troop_7_1_1_0_dummy', 'trp_cstm_custom_troop_7_1_2_0_dummy', 'trp_cstm_custom_troop_7_1_3_0_dummy', 'trp_cstm_custom_troop_7_1_4_0_dummy', 'trp_cstm_custom_troop_7_1_5_0_dummy', 'trp_cstm_custom_troop_7_1_6_0_dummy', 'trp_cstm_custom_troop_7_1_7_0_dummy', 'trp_cstm_custom_troop_7_1_8_0_dummy', 'trp_cstm_custom_troop_8_0_0_0_dummy', 'trp_cstm_custom_troop_8_0_1_0_dummy', 'trp_cstm_custom_troop_8_0_2_0_dummy', 'trp_cstm_custom_troop_8_0_3_0_dummy', 'trp_cstm_custom_troop_8_0_4_0_dummy', 'trp_cstm_custom_troop_8_0_5_0_dummy', 'trp_cstm_custom_troop_8_0_6_0_dummy', 'trp_cstm_custom_troop_8_0_7_0_dummy', 'trp_cstm_custom_troop_8_0_8_0_dummy', 'trp_cstm_custom_troop_8_1_0_0_dummy', 'trp_cstm_custom_troop_8_1_1_0_dummy', 'trp_cstm_custom_troop_8_1_2_0_dummy', 'trp_cstm_custom_troop_8_1_3_0_dummy', 'trp_cstm_custom_troop_8_1_4_0_dummy', 'trp_cstm_custom_troop_8_1_5_0_dummy', 'trp_cstm_custom_troop_8_1_6_0_dummy', 'trp_cstm_custom_troop_8_1_7_0_dummy', 'trp_cstm_custom_troop_8_1_8_0_dummy', 'trp_kct_template_slot_0_meta', 'trp_kct_template_slot_0_node_00', 'trp_kct_template_slot_0_node_01', 'trp_kct_template_slot_0_node_02', 'trp_kct_template_slot_0_node_03', 'trp_kct_template_slot_0_node_04', 'trp_kct_template_slot_0_node_05', 'trp_kct_template_slot_0_node_06', 'trp_kct_template_slot_0_node_07', 'trp_kct_template_slot_0_node_08', 'trp_kct_template_slot_0_node_09', 'trp_kct_template_slot_0_node_10', 'trp_kct_template_slot_0_node_11', 'trp_kct_template_slot_0_node_12', 'trp_kct_template_slot_0_node_13', 'trp_kct_template_slot_0_node_14', 'trp_kct_template_slot_0_node_15', 'trp_kct_template_slot_0_node_16', 'trp_kct_template_slot_0_node_17', 'trp_kct_template_slot_0_node_18', 'trp_kct_template_slot_0_node_19', 'trp_kct_template_slot_0_node_20', 'trp_kct_template_slot_0_node_21', 'trp_kct_template_slot_1_meta', 'trp_kct_template_slot_1_node_00', 'trp_kct_template_slot_1_node_01', 'trp_kct_template_slot_1_node_02', 'trp_kct_template_slot_1_node_03', 'trp_kct_template_slot_1_node_04', 'trp_kct_template_slot_1_node_05', 'trp_kct_template_slot_1_node_06', 'trp_kct_template_slot_1_node_07', 'trp_kct_template_slot_1_node_08', 'trp_kct_template_slot_1_node_09', 'trp_kct_template_slot_1_node_10', 'trp_kct_template_slot_1_node_11', 'trp_kct_template_slot_1_node_12', 'trp_kct_template_slot_1_node_13', 'trp_kct_template_slot_1_node_14', 'trp_kct_template_slot_1_node_15', 'trp_kct_template_slot_1_node_16', 'trp_kct_template_slot_1_node_17', 'trp_kct_template_slot_1_node_18', 'trp_kct_template_slot_1_node_19', 'trp_kct_template_slot_1_node_20', 'trp_kct_template_slot_1_node_21', 'trp_kct_template_slot_2_meta', 'trp_kct_template_slot_2_node_00', 'trp_kct_template_slot_2_node_01', 'trp_kct_template_slot_2_node_02', 'trp_kct_template_slot_2_node_03', 'trp_kct_template_slot_2_node_04', 'trp_kct_template_slot_2_node_05', 'trp_kct_template_slot_2_node_06', 'trp_kct_template_slot_2_node_07', 'trp_kct_template_slot_2_node_08', 'trp_kct_template_slot_2_node_09', 'trp_kct_template_slot_2_node_10', 'trp_kct_template_slot_2_node_11', 'trp_kct_template_slot_2_node_12', 'trp_kct_template_slot_2_node_13', 'trp_kct_template_slot_2_node_14', 'trp_kct_template_slot_2_node_15', 'trp_kct_template_slot_2_node_16', 'trp_kct_template_slot_2_node_17', 'trp_kct_template_slot_2_node_18', 'trp_kct_template_slot_2_node_19', 'trp_kct_template_slot_2_node_20', 'trp_kct_template_slot_2_node_21', 'trp_kct_template_slot_3_meta', 'trp_kct_template_slot_3_node_00', 'trp_kct_template_slot_3_node_01', 'trp_kct_template_slot_3_node_02', 'trp_kct_template_slot_3_node_03', 'trp_kct_template_slot_3_node_04', 'trp_kct_template_slot_3_node_05', 'trp_kct_template_slot_3_node_06', 'trp_kct_template_slot_3_node_07', 'trp_kct_template_slot_3_node_08', 'trp_kct_template_slot_3_node_09', 'trp_kct_template_slot_3_node_10', 'trp_kct_template_slot_3_node_11', 'trp_kct_template_slot_3_node_12', 'trp_kct_template_slot_3_node_13', 'trp_kct_template_slot_3_node_14', 'trp_kct_template_slot_3_node_15', 'trp_kct_template_slot_3_node_16', 'trp_kct_template_slot_3_node_17', 'trp_kct_template_slot_3_node_18', 'trp_kct_template_slot_3_node_19', 'trp_kct_template_slot_3_node_20', 'trp_kct_template_slot_3_node_21', 'trp_kct_template_slot_4_meta', 'trp_kct_template_slot_4_node_00', 'trp_kct_template_slot_4_node_01', 'trp_kct_template_slot_4_node_02', 'trp_kct_template_slot_4_node_03', 'trp_kct_template_slot_4_node_04', 'trp_kct_template_slot_4_node_05', 'trp_kct_template_slot_4_node_06', 'trp_kct_template_slot_4_node_07', 'trp_kct_template_slot_4_node_08', 'trp_kct_template_slot_4_node_09', 'trp_kct_template_slot_4_node_10', 'trp_kct_template_slot_4_node_11', 'trp_kct_template_slot_4_node_12', 'trp_kct_template_slot_4_node_13', 'trp_kct_template_slot_4_node_14', 'trp_kct_template_slot_4_node_15', 'trp_kct_template_slot_4_node_16', 'trp_kct_template_slot_4_node_17', 'trp_kct_template_slot_4_node_18', 'trp_kct_template_slot_4_node_19', 'trp_kct_template_slot_4_node_20', 'trp_kct_template_slot_4_node_21', 'trp_kct_template_slot_5_meta', 'trp_kct_template_slot_5_node_00', 'trp_kct_template_slot_5_node_01', 'trp_kct_template_slot_5_node_02', 'trp_kct_template_slot_5_node_03', 'trp_kct_template_slot_5_node_04', 'trp_kct_template_slot_5_node_05', 'trp_kct_template_slot_5_node_06', 'trp_kct_template_slot_5_node_07', 'trp_kct_template_slot_5_node_08', 'trp_kct_template_slot_5_node_09', 'trp_kct_template_slot_5_node_10', 'trp_kct_template_slot_5_node_11', 'trp_kct_template_slot_5_node_12', 'trp_kct_template_slot_5_node_13', 'trp_kct_template_slot_5_node_14', 'trp_kct_template_slot_5_node_15', 'trp_kct_template_slot_5_node_16', 'trp_kct_template_slot_5_node_17', 'trp_kct_template_slot_5_node_18', 'trp_kct_template_slot_5_node_19', 'trp_kct_template_slot_5_node_20', 'trp_kct_template_slot_5_node_21', 'trp_kct_template_slot_6_meta', 'trp_kct_template_slot_6_node_00', 'trp_kct_template_slot_6_node_01', 'trp_kct_template_slot_6_node_02', 'trp_kct_template_slot_6_node_03', 'trp_kct_template_slot_6_node_04', 'trp_kct_template_slot_6_node_05', 'trp_kct_template_slot_6_node_06', 'trp_kct_template_slot_6_node_07', 'trp_kct_template_slot_6_node_08', 'trp_kct_template_slot_6_node_09', 'trp_kct_template_slot_6_node_10', 'trp_kct_template_slot_6_node_11', 'trp_kct_template_slot_6_node_12', 'trp_kct_template_slot_6_node_13', 'trp_kct_template_slot_6_node_14', 'trp_kct_template_slot_6_node_15', 'trp_kct_template_slot_6_node_16', 'trp_kct_template_slot_6_node_17', 'trp_kct_template_slot_6_node_18', 'trp_kct_template_slot_6_node_19', 'trp_kct_template_slot_6_node_20', 'trp_kct_template_slot_6_node_21', 'trp_kct_template_slot_7_meta', 'trp_kct_template_slot_7_node_00', 'trp_kct_template_slot_7_node_01', 'trp_kct_template_slot_7_node_02', 'trp_kct_template_slot_7_node_03', 'trp_kct_template_slot_7_node_04', 'trp_kct_template_slot_7_node_05', 'trp_kct_template_slot_7_node_06', 'trp_kct_template_slot_7_node_07', 'trp_kct_template_slot_7_node_08', 'trp_kct_template_slot_7_node_09', 'trp_kct_template_slot_7_node_10', 'trp_kct_template_slot_7_node_11', 'trp_kct_template_slot_7_node_12', 'trp_kct_template_slot_7_node_13', 'trp_kct_template_slot_7_node_14', 'trp_kct_template_slot_7_node_15', 'trp_kct_template_slot_7_node_16', 'trp_kct_template_slot_7_node_17', 'trp_kct_template_slot_7_node_18', 'trp_kct_template_slot_7_node_19', 'trp_kct_template_slot_7_node_20', 'trp_kct_template_slot_7_node_21', 'trp_kct_template_slot_8_meta', 'trp_kct_template_slot_8_node_00', 'trp_kct_template_slot_8_node_01', 'trp_kct_template_slot_8_node_02', 'trp_kct_template_slot_8_node_03', 'trp_kct_template_slot_8_node_04', 'trp_kct_template_slot_8_node_05', 'trp_kct_template_slot_8_node_06', 'trp_kct_template_slot_8_node_07', 'trp_kct_template_slot_8_node_08', 'trp_kct_template_slot_8_node_09', 'trp_kct_template_slot_8_node_10', 'trp_kct_template_slot_8_node_11', 'trp_kct_template_slot_8_node_12', 'trp_kct_template_slot_8_node_13', 'trp_kct_template_slot_8_node_14', 'trp_kct_template_slot_8_node_15', 'trp_kct_template_slot_8_node_16', 'trp_kct_template_slot_8_node_17', 'trp_kct_template_slot_8_node_18', 'trp_kct_template_slot_8_node_19', 'trp_kct_template_slot_8_node_20', 'trp_kct_template_slot_8_node_21', 'trp_kct_template_slot_9_meta', 'trp_kct_template_slot_9_node_00', 'trp_kct_template_slot_9_node_01', 'trp_kct_template_slot_9_node_02', 'trp_kct_template_slot_9_node_03', 'trp_kct_template_slot_9_node_04', 'trp_kct_template_slot_9_node_05', 'trp_kct_template_slot_9_node_06', 'trp_kct_template_slot_9_node_07', 'trp_kct_template_slot_9_node_08', 'trp_kct_template_slot_9_node_09', 'trp_kct_template_slot_9_node_10', 'trp_kct_template_slot_9_node_11', 'trp_kct_template_slot_9_node_12', 'trp_kct_template_slot_9_node_13', 'trp_kct_template_slot_9_node_14', 'trp_kct_template_slot_9_node_15', 'trp_kct_template_slot_9_node_16', 'trp_kct_template_slot_9_node_17', 'trp_kct_template_slot_9_node_18', 'trp_kct_template_slot_9_node_19', 'trp_kct_template_slot_9_node_20', 'trp_kct_template_slot_9_node_21', 'trp_kct_template_slot_10_meta', 'trp_kct_template_slot_10_node_00', 'trp_kct_template_slot_10_node_01', 'trp_kct_template_slot_10_node_02', 'trp_kct_template_slot_10_node_03', 'trp_kct_template_slot_10_node_04', 'trp_kct_template_slot_10_node_05', 'trp_kct_template_slot_10_node_06', 'trp_kct_template_slot_10_node_07', 'trp_kct_template_slot_10_node_08', 'trp_kct_template_slot_10_node_09', 'trp_kct_template_slot_10_node_10', 'trp_kct_template_slot_10_node_11', 'trp_kct_template_slot_10_node_12', 'trp_kct_template_slot_10_node_13', 'trp_kct_template_slot_10_node_14', 'trp_kct_template_slot_10_node_15', 'trp_kct_template_slot_10_node_16', 'trp_kct_template_slot_10_node_17', 'trp_kct_template_slot_10_node_18', 'trp_kct_template_slot_10_node_19', 'trp_kct_template_slot_10_node_20', 'trp_kct_template_slot_10_node_21', 'trp_kct_template_slot_11_meta', 'trp_kct_template_slot_11_node_00', 'trp_kct_template_slot_11_node_01', 'trp_kct_template_slot_11_node_02', 'trp_kct_template_slot_11_node_03', 'trp_kct_template_slot_11_node_04', 'trp_kct_template_slot_11_node_05', 'trp_kct_template_slot_11_node_06', 'trp_kct_template_slot_11_node_07', 'trp_kct_template_slot_11_node_08', 'trp_kct_template_slot_11_node_09', 'trp_kct_template_slot_11_node_10', 'trp_kct_template_slot_11_node_11', 'trp_kct_template_slot_11_node_12', 'trp_kct_template_slot_11_node_13', 'trp_kct_template_slot_11_node_14', 'trp_kct_template_slot_11_node_15', 'trp_kct_template_slot_11_node_16', 'trp_kct_template_slot_11_node_17', 'trp_kct_template_slot_11_node_18', 'trp_kct_template_slot_11_node_19', 'trp_kct_template_slot_11_node_20', 'trp_kct_template_slot_11_node_21', 'trp_kct_template_slot_12_meta', 'trp_kct_template_slot_12_node_00', 'trp_kct_template_slot_12_node_01', 'trp_kct_template_slot_12_node_02', 'trp_kct_template_slot_12_node_03', 'trp_kct_template_slot_12_node_04', 'trp_kct_template_slot_12_node_05', 'trp_kct_template_slot_12_node_06', 'trp_kct_template_slot_12_node_07', 'trp_kct_template_slot_12_node_08', 'trp_kct_template_slot_12_node_09', 'trp_kct_template_slot_12_node_10', 'trp_kct_template_slot_12_node_11', 'trp_kct_template_slot_12_node_12', 'trp_kct_template_slot_12_node_13', 'trp_kct_template_slot_12_node_14', 'trp_kct_template_slot_12_node_15', 'trp_kct_template_slot_12_node_16', 'trp_kct_template_slot_12_node_17', 'trp_kct_template_slot_12_node_18', 'trp_kct_template_slot_12_node_19', 'trp_kct_template_slot_12_node_20', 'trp_kct_template_slot_12_node_21', 'trp_hatakeyama_recruit', 'trp_hatakeyama_ashigaru', 'trp_hatakeyama_samurai', 'trp_amago_recruit', 'trp_amago_ashigaru', 'trp_amago_samurai', 'trp_town_26_armorer', 'trp_town_26_weaponsmith', 'trp_town_26_tavernkeeper', 'trp_town_26_merchant', 'trp_town_26_horse_merchant', 'trp_town_26_mayor', 'trp_town_27_armorer', 'trp_town_27_weaponsmith', 'trp_town_27_tavernkeeper', 'trp_town_27_merchant', 'trp_town_27_horse_merchant', 'trp_town_27_mayor', 'trp_town_28_armorer', 'trp_town_28_weaponsmith', 'trp_town_28_tavernkeeper', 'trp_town_28_merchant', 'trp_town_28_horse_merchant', 'trp_town_28_mayor', 'trp_hosokawa_veteran_yari_ashigaru', 'trp_hosokawa_elite_yari_ashigaru', 'trp_hosokawa_veteran_yumi_ashigaru', 'trp_hosokawa_elite_foot_samurai']

# === MEIO1493: 兵种装备覆盖（2026-10-11，incoming 验货阶段）===
# 用 modmerger 修改已存在兵种的装备（index 7），不碰红线 module_troops.py
# P0: D11 违规（西洋/卡拉迪亚装备）、缺马、Native 占位武器
troop_equipment_overrides = {
    # K3 町人：全套 Native → 日式町人装
    "trp_khergit_townsman": ["itm_onr_kosode_a", "itm_onr_kosode_b", "itm_gk_sugegasa_1", "itm_onr_waraji_a", "itm_onr_waraji_b"],
    
    # K2 家臣骑兵补马（原5件+马）
    "trp_vaegir_horseman": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_2", "itm_onr_haramaki_douo", "itm_onr_kasa_jikoro_kabuto", "itm_onr_shino_suneate_b", "itm_onr_samurai_horse"],
    "trp_kingdom_4_lord": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_kingdom_5_lord": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_kingdom_6_lord": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_jumonji_yari1", "itm_strange_short_sword"],
    "trp_kingdom_6_pretender": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_leather_gloves", "itm_strange_short_sword"],
    "trp_knight_1_10": ["itm_onr_samurai_horse", "itm_ryuzsamurai_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_1_11": ["itm_onr_samurai_horse", "itm_ronin_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_leather_gloves", "itm_wjddao", "itm_1wakizashi"],
    "trp_knight_1_12": ["itm_onr_samurai_horse", "itm_ronin_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_leather_gloves", "itm_wushidao", "itm_strange_short_sword"],
    "trp_knight_1_13": ["itm_onr_samurai_horse", "itm_ryuzsamurai_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_1no_dachi"],
    "trp_knight_1_14": ["itm_onr_samurai_horse", "itm_ronin_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_1wakizashi"],
    "trp_knight_1_8": ["itm_onr_samurai_horse", "itm_ronin_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_1no_dachi"],
    "trp_knight_1_9": ["itm_onr_samurai_horse", "itm_ronin_armor1", "itm_ronin_shoes1", "itm_brown_samuraiyuankui", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_1wakizashi"],
    "trp_knight_4_1": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_mail_mittens", "itm_1no_dachi", "itm_1wakizashi"],
    "trp_knight_4_10": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_4_11": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_mail_mittens", "itm_1no_dachi", "itm_1wakizashi"],
    "trp_knight_4_12": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_mail_mittens", "itm_wushidao", "itm_strange_short_sword"],
    "trp_knight_4_13": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_wushidaoq", "itm_strange_short_sword"],
    "trp_knight_4_14": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_1katana", "itm_1wakizashi"],
    "trp_knight_4_15": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_4_16": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_mail_mittens", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_4_17": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_mail_mittens", "itm_strange_short_sword", "itm_1wakizashi"],
    "trp_knight_4_18": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_4_19": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_dao081401b", "itm_strange_short_sword"],
    "trp_knight_4_2": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_1katana", "itm_strange_short_sword"],
    "trp_knight_4_20": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_4_3": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_4_4": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_1wakizashi"],
    "trp_knight_4_5": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_4_6": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_mail_mittens", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_4_7": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_mail_mittens", "itm_dao081401b", "itm_strange_short_sword"],
    "trp_knight_4_8": ["itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheiyuankuia", "itm_scale_gauntlets", "itm_wjddao", "itm_1wakizashi"],
    "trp_knight_4_9": ["itm_onr_samurai_horse", "itm_brown_samurai", "itm_brown_samurai_boot", "itm_brown_samuraiheikui", "itm_scale_gauntlets", "itm_wjddaoq", "itm_strange_short_sword", "itm_strange_sword", "itm_long_bow"],
    "trp_knight_5_1": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_10": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_11": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_12": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_13": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_14": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_15": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_16": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_17": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_18": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_19": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_2": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_20": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_3": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_4": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_5": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_6": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_7": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_8": ["itm_onr_samurai_horse", "itm_samurai_armor1c", "itm_samurai_boots_o", "itm_brown_samuraihongjiankui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_5_9": ["itm_onr_samurai_horse", "itm_samurai_armor_o", "itm_samurai_boots_o", "itm_samurai_helmet_red1", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_6_1": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_leather_gloves", "itm_jumonji_yari1", "itm_strange_short_sword"],
    "trp_knight_6_10": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_lamellar_gauntlets", "itm_take_yari1", "itm_strange_short_sword"],
    "trp_knight_6_11": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_leather_gloves", "itm_1katana", "itm_strange_short_sword"],
    "trp_knight_6_12": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_kagiyari1", "itm_strange_short_sword"],
    "trp_knight_6_13": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_6_14": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_kikuchi_yari1", "itm_strange_short_sword"],
    "trp_knight_6_15": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_6_16": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_leather_gloves", "itm_omi_no_yari1", "itm_wjddao"],
    "trp_knight_6_17": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_leather_gloves", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_6_18": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_jumonji_yari2", "itm_1katana"],
    "trp_knight_6_19": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_6_2": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_leather_gloves", "itm_kata_kamayari1", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_6_20": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_kata_kamayari2", "itm_strange_short_sword"],
    "trp_knight_6_3": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_6_4": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_lamellar_gauntlets", "itm_wjddao", "itm_su_yari1"],
    "trp_knight_6_5": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_strange_short_sword", "itm_strange_short_sword"],
    "trp_knight_6_6": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_o_naginata1", "itm_strange_short_sword"],
    "trp_knight_6_7": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_1katana", "itm_strange_short_sword"],
    "trp_knight_6_8": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraivkui", "itm_strange_short_sword", "itm_ko_naginata1", "itm_strange_short_sword"],
    "trp_knight_6_9": ["itm_onr_samurai_horse", "itm_strange_armor", "itm_brown_samurai_boot", "itm_brown_samuraishanzikui", "itm_lamellar_gauntlets", "itm_sasaho_yari", "itm_wjddao"],
    "trp_khergit_horse_archer": ["itm_dadao", "itm_wushidao", "itm_gk_tachi_1", "itm_gk_kimono_2_monk", "itm_onr_haramaki_dou_d", "itm_onr_samurai_eboshi", "itm_onr_shino_suneate_b"],
    "trp_khergit_horseman": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_2", "itm_onr_haramaki_dou_a", "itm_brown_samuraiheiyuankuia", "itm_onr_shino_suneate", "itm_onr_samurai_horse"],
    "trp_khergit_lancer": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_3", "itm_onr_o_yoroi_b", "itm_onr_kasa_jikoro_kabuto_2", "itm_onr_shino_suneate_c", "itm_onr_samurai_horse"],
    "trp_khergit_messenger": ["itm_gk_tachi_1", "itm_onr_kosode_d", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],
    "trp_khergit_skirmisher": ["itm_ztgong", "itm_gk_arrows_1", "itm_gk_tachi_1", "itm_onr_kosode_d", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],
    "trp_khergit_tribesman": ["itm_gk_yari_bamboo_1", "itm_dadao", "itm_onr_coarse_kosode_a", "itm_gk_sugegasa_1", "itm_onr_waraji_a"],
    "trp_swadian_crossbowman": ["itm_szbiao", "itm_szbiao", "itm_gk_tachi_1", "itm_duantidao", "itm_onr_kosode_e", "itm_onr_ori_eboshi", "itm_onr_waraji_b", "itm_onr_kyahan"],
    "trp_swadian_footman": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_2", "itm_onr_haramaki_dou_c", "itm_onr_haramaki_dou_d", "itm_onr_samurai_eboshi", "itm_brown_samuraiheikui", "itm_onr_shino_suneate"],
    "trp_swadian_infantry": ["itm_jumonji_yari1", "itm_gk_tachi_2", "itm_onr_haramaki_dou_a", "itm_onr_haramaki_dou_b", "itm_gk_jingasa_3", "itm_onr_kasa_jikoro_kabuto", "itm_onr_shino_suneate_b"],
    "trp_swadian_man_at_arms": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_3", "itm_brown_samurai", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_shino_suneate_b"],
    "trp_swadian_messenger": ["itm_gk_tachi_1", "itm_onr_kosode_a", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],
    "trp_swadian_recruit": ["itm_gk_yari_bamboo_1", "itm_szbiao", "itm_onr_coarse_kosode_a", "itm_onr_coarse_kosode_b", "itm_gk_sugegasa_1", "itm_onr_waraji_a", "itm_onr_waraji_b"],
    "trp_swadian_sergeant": ["itm_jumonji_yari2", "itm_gk_tachi_3", "itm_onr_haramaki_dout_a", "itm_onr_haramaki_dout_b", "itm_onr_kasa_jikoro_kabuto_2", "itm_onr_shino_suneate_c"],
    "trp_swadian_sharpshooter": ["itm_szbiao", "itm_szbiao", "itm_gk_tachi_3", "itm_gk_tachi_4", "itm_onr_hitatare", "itm_onr_tateage_eboshi", "itm_onr_kyahan", "itm_onr_shino_suneate"],
    "trp_swadian_skirmisher": ["itm_mtgong", "itm_gk_arrows_1", "itm_gk_tachi_1", "itm_onr_kosode_c", "itm_onr_kosode_d", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],
    "trp_vaegir_archer": ["itm_yingong", "itm_gk_arrows_1", "itm_gk_tachi_1", "itm_onr_kosode_e", "itm_gk_jingasa_3", "itm_onr_shino_suneate"],
    "trp_vaegir_messenger": ["itm_gk_tachi_1", "itm_onr_kosode_b", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],
    "trp_vaegir_recruit": ["itm_gk_yari_bamboo_1", "itm_duantidao", "itm_onr_coarse_kosode_b", "itm_onr_coarse_kosode_c", "itm_gk_sugegasa_1", "itm_onr_waraji_a"],
    "trp_vaegir_skirmisher": ["itm_tgong", "itm_gk_arrows_1", "itm_gk_tachi_1", "itm_onr_kosode_b", "itm_gk_jingasa_2", "itm_onr_kyahan", "itm_onr_waraji_b"],
    "trp_vaegir_veteran": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_2", "itm_onr_haramaki_dou_c", "itm_samurai_armor1c", "itm_onr_kasa_jikoro_kabuto", "itm_onr_shino_suneate"],

    # === K7 细川·幕府（京兆家）兵种树装备（2026-10-13 锁定）===
    # T1 细川领民兵 (Lv4)：藤紫额带，紫色粗小袖B单件，竹枪/胁差
    "trp_hosokawa_ashigaru_recruit": ["itm_toudai", "itm_onr_coarse_kosode_b", "itm_onr_waraji_a", "itm_onr_waraji_b", "itm_take_yari1", "itm_1wakizashi"],
    # T2 细川阵轻卒 (Lv9)：棕色阵笠单件，紫色小袖E单件，素枪/打刀
    "trp_hosokawa_ashigaru": ["itm_gk_jingasa_2", "itm_onr_kosode_e", "itm_onr_waraji_b", "itm_onr_kyahan", "itm_su_yari1", "itm_wushidao"],
    # T3 细川足轻枪卒 (Lv14)：锥形阵笠，叠胴/小袖，标准枪3.5m
    "trp_hosokawa_yari_ashigaru": ["itm_gk_jingasa_3", "itm_onr_kosode_c", "itm_onr_kyahan", "itm_onr_shino_suneate", "itm_suqiang", "itm_wushidao"],
    # T3 细川足轻弓手 (Lv14)：草笠/阵笠，轻便腹卷，和弓/竹矢
    "trp_hosokawa_yumi_ashigaru": ["itm_gk_sugegasa_1", "itm_gk_jingasa_2", "itm_onr_kosode_d", "itm_onr_waraji_b", "itm_onr_kyahan", "itm_gk_yumi_1", "itm_gk_arrows_1", "itm_wushidao"],
    # T3 细川乘马侍 (Lv19)：乌帽子，haramaki腹卷，骑枪/太刀（马镂空，待导入）
    "trp_hosokawa_samurai_retainer": ["itm_onr_samurai_eboshi", "itm_onr_haramaki_dou_a", "itm_onr_kyahan", "itm_onr_shino_suneate", "itm_su_yari2", "itm_taidao"],
    # 细川徒武者 (Lv24)：半首乌帽子，腹卷甲，太刀/薙刀
    "trp_hosokawa_yumi_samurai": ["itm_onr_happuri_eboshi", "itm_onr_haramaki_dou_a", "itm_onr_kyahan", "itm_onr_shino_suneate_b", "itm_gk_naginata_2", "itm_taidao"],
    # 细川精锐弓足轻 (Lv22)：阵笠付兜，直垂，精良和弓/柳叶矢
    "trp_hosokawa_master_bowman": ["itm_gk_jingasa_3", "itm_onr_hitatare", "itm_onr_shino_suneate_b", "itm_onr_kegutsu", "itm_gk_yumi_3", "itm_gk_arrows_2", "itm_taidao"],
    # T4 细川内众骑兵 (Lv24)：阵笠付兜，大铠，精美战马，骑枪/精制太刀
    "trp_hosokawa_samurai": ["itm_onr_kasa_jikoro_kabuto_4", "itm_onr_o_yoroi_c", "itm_onr_shino_suneate", "itm_onr_kegutsu", "itm_jumonji_yari1", "itm_gk_tachi_1", "itm_onr_dragon_warhorse"],
    # T5 细川京兆骑马武士 (Lv28)：高级兜，高级大铠，高级战马，重骑枪/名刀
    "trp_hosokawa_hatamoto_cavalry": ["itm_onr_kasa_jikoro_kabuto_5", "itm_onr_o_yoroi_d", "itm_onr_kegutsu", "itm_onr_shino_suneate", "itm_jumonji_yari2", "itm_gk_tachi_4", "itm_onr_dragon_warhorse"],
    # === END K7 细川 ===

    # === K6 山名氏（但马山名氏）兵种树装备（S5 阶段定稿）===
    # 足轻线（玩家可招）：
    # Lv4 山名足轻新兵：朱赤小袖，菅笠，竹枪
    "trp_sarranid_recruit": [
        "itm_onr_bamboo_spear",
        "itm_onr_kosode_b",
        "itm_onr_suge_gasa",
        "itm_takeyari",
        "itm_onr_coarse_kosode_c",
        "itm_onr_kosode_h",
        "itm_dou_waraji1",
    ],
    # Lv9 山名薙刀足轻：短素枪、小刀甲/乙、草鞋甲、武家礼装肩衣/武家肩衣辛、朱漆赤备阵笠/朱漆金涂胴前军笠/浅蓝糸足轻军笠
    "trp_sarranid_footman": [
        "itm_onr_short_su_yari",
        "itm_onr_ko_naginata",
        "itm_onr_ko_naginatab",
        "itm_onr_waraji_a",
        "itm_onr_kataginu_k",
        "itm_onr_kataginu_h",
        "itm_onr_jingasa_red_plain",
        "itm_onr_jingasa_red_crest",
        "itm_onr_jingasa_lightblue",
    ],
    # Lv14 山名重武器足轻：秘传户隐眉尖刀、钩镰枪、桶川腹当甲、畳腹当甲甲/乙、最上阵笠、草鞋、行脚布套草鞋
    "trp_sarranid_veteran_footman": [
        "itm_onr_togakure_bisento",
        "itm_onr_billhook_yari",
        "itm_gekokujo_okegawa_half_3",
        "itm_gekokujo_okegawa_half_6",
        "itm_gekokujo_tatami_half_3",
        "itm_gekokujo_haratearuda_5",
        "itm_gk_jingasa_3",
        "itm_waraji",
        "itm_onr_peasant_shoes_butao",
    ],
    # Lv21 山名大太刀众：相州薙刀，朱赤面頬，胫当乙，小札甲三款抽一
    "trp_sarranid_guard": [
        "itm_onr_kiyomasa_kamayari",
        "itm_gekokujo_okegawa_short_3",
        "itm_gekokujo_okegawa_short_12",
        "itm_gekokujo_retainer_takeda2",
        "itm_dou_hatuburi",
        "itm_hachimaki_helm_red",
        "itm_sune_ate_aka",
        "itm_eboshi_helm2_red",
        "itm_eboshi_helm1_red",       # 新增：Happuri Eboshi +25 红色版
        "itm_dou_hatuburi2",          # 新增：Dou Hatuburi2 (head_armor=15, value=460)
        "itm_ashi_kozane",                # 新增：Retainer Armor 1 (红甲 +33/+12)
    ],

    # 武士线（领主私兵 / 玩家不可招 / 战伤消失）：
    # Lv20 山名野太刀众：打刀丙，僧服Koromo，鉢巻/半首发带随机（副武器独钻杆/奇形短刀待补，按红线暂空）
    "trp_sarranid_horseman": [
        "itm_sugo_gen_clothes",
        "itm_hachimaki_sam",
        "itm_hachimaki1",
        "itm_onr_tokko",                  # 新增：独钻杵 (value=15, 钝伤20, speed=97)
        "itm_sbmiankuihong_8",            # 新增：Sbmiankuihong.8 面頬 (head_armor=45)
        "itm_dou_tekkou4",                # 新增：dou tekkou4 铁甲手 (body=5, difficulty=12)
        "itm_onr_nagimaki",               # 新增：长卷 (swing=42, thrust=24, range=136)
    ],
    # Lv28 山名宿老武士：长野太刀，菱缀甲/小札甲，椎形兜，锁手甲/手甲（副武器独钻杆、六文钱甲、面頬、胫当待补，按红线暂空）
    "trp_sarranid_mamluke": [
        "itm_spk3",                              # Zunari Kabuto 4
        "itm_gekokujo_kabuto_nanban_h_6",        # Momonari Kabuto 6
        "itm_sbmiankuihong",                     # Sbmiankuihong 面頬
        "itm_sbjiankuihong",                     # Sbjiankuihong 面頬
        "itm_gekokujo_tekko_3_3",                # Tekko 3 手甲
        "itm_gekokujo_mogami_long_3",            # Mogami Armor 15
        "itm_red_samurai_oke4",                  # Gunshi Gusoku 10
        "itm_gekokujo_mogami_long_13",           # Mogami Armor 13
        "itm_cruise_yoroi",                      # Mogami Armor 8
        "itm_scale_gusoku2",                     # Scale Gunshi Gusoku
        "itm_cruise_yoroi2",                     # Mogami Armor 9
        "itm_onr_shino_suneate_c",               # 新增：脛当(乙) 篠胫当（乙）(value=620, leg=26)
        "itm_onr_nageyari",                      # 新增：手投枪(投枪) 手投枪（投枪）(value=240, dmg=65, speed=91)
        "itm_dou_nagamaki",                      # 新增：Dou Nagamaki (value=4000, swing=53, length=200)
    ],
    # === END K6 山名 ===
}

# === MEIO1493: 陣營覆蓋：把山名名下 4 個遺留弓手/歩種改為 neutral（九家設計：山名無弓手）===
troop_faction_overrides = {
    "trp_sarranid_archer": fac_neutral,
    "trp_sarranid_master_archer": fac_neutral,
    "trp_sarranid_infantry": fac_neutral,
    "trp_sarranid_skirmisher": fac_neutral,
}

def modmerge(var_set):
    orig_troops = var_set["troops"]
    curr_id_map = {("trp_" + t[0]): idx for idx, t in enumerate(orig_troops)}
    
    # === MEIO1493: 装备覆盖（不碰红线 module_troops.py，用 modmerger 修改）===
    # troop 定义 index 7 是装备列表
    for troop_id, new_equipment in troop_equipment_overrides.items():
        if troop_id in curr_id_map:
            idx = curr_id_map[troop_id]
            orig_troops[idx][7] = new_equipment
    # === END 装备覆盖 ===

    # === MEIO1493: 陣營覆蓋（不碰红线 module_troops.py，用 modmerger 修改）===
    # troop 定义 index 6 是陣營
    for troop_id, new_faction in troop_faction_overrides.items():
        if troop_id in curr_id_map:
            idx = curr_id_map[troop_id]
            orig_troops[idx][6] = new_faction
    # === END 陣營覆蓋 ===

    # === MEIO1493: K7 细川兵种树扩展（2026-10-21）===
    # 升级路径：
    # ashigaru_recruit → ashigaru
    # ashigaru → skilled_yari_ashigaru (步兵) / skilled_yumi_ashigaru (弓兵)
    # skilled_yari_ashigaru → elite_yari_ashigaru
    # skilled_yumi_ashigaru → samurai
    # samurai → mounted_samurai (骑马武士) / elite_foot_samurai (精锐步武士)
    # troop 定义 index 14/15 是 upgrade_path_1/2
    def _set_upgrade(tid, up1_tid, up2_tid):
        if tid in curr_id_map:
            idx = curr_id_map[tid]
            troop = orig_troops[idx]
            # 确保有 16 个元素（upgrade() 会扩展到 16）
            while len(troop) < 16:
                troop.append(0)
            up1_no = curr_id_map.get(up1_tid, 0) if up1_tid else 0
            up2_no = curr_id_map.get(up2_tid, 0) if up2_tid else 0
            # curr_id_map 的 value 是 troops list 的 index，即 troop_no
            troop[14] = up1_no
            troop[15] = up2_no

    curr_idx = -1
    for full_tid in target_troop_ids:
        if full_tid in curr_id_map:
            curr_idx = curr_id_map[full_tid]
        elif full_tid in new_troops:
            troop_obj = new_troops[full_tid]
            curr_idx += 1
            orig_troops.insert(curr_idx, troop_obj)
            for k, v in curr_id_map.items():
                if v >= curr_idx:
                    curr_id_map[k] = v + 1
            curr_id_map[full_tid] = curr_idx

    # === MEIO1493: K8/K9 兵种升级链（插入后设置，确保在 curr_id_map 中生效）===
    _set_upgrade("trp_hatakeyama_recruit", "trp_hatakeyama_ashigaru", None)
    _set_upgrade("trp_hatakeyama_ashigaru", "trp_hatakeyama_samurai", None)
    _set_upgrade("trp_hatakeyama_samurai", None, None)
    _set_upgrade("trp_amago_recruit", "trp_amago_ashigaru", None)
    _set_upgrade("trp_amago_ashigaru", "trp_amago_samurai", None)
    _set_upgrade("trp_amago_samurai", None, None)
    # === END K8/K9 升级链 ===

    # === MEIO1493: K7 细川家 属性、等级与旗标覆盖（13 兵种树体系）===
    # 足轻系建议等级：4 -> 9 -> 14 -> 18 -> 21（枪）；14 -> 18 -> 22（弓）
    # 武士系建议等级：20 -> 24 -> 28（徒/骑马同级不同分支）
    hosokawa_troop_configs = {
        "trp_hosokawa_ashigaru_recruit": {
            "name": "Hosokawa Ashigaru Recruit",
            "plural": "Hosokawa Ashigaru Recruits",
            "flags": tf_guarantee_armor,
            "attrib": def_attrib | level(4),
            "wp": wp(40),
            "skills": knows_common,
        },
        "trp_hosokawa_ashigaru": {
            "name": "Hosokawa Ashigaru",
            "plural": "Hosokawa Ashigaru",
            "flags": tf_guarantee_armor | tf_guarantee_boots,
            "attrib": def_attrib | level(9),
            "wp": wp(60),
            "skills": knows_common | knows_ironflesh_1 | knows_power_strike_1,
        },
        "trp_hosokawa_yari_ashigaru": {
            "name": "Hosokawa Yari Ashigaru",
            "plural": "Hosokawa Yari Ashigaru",
            "flags": tf_guarantee_armor | tf_guarantee_boots | tf_guarantee_helmet,
            "attrib": def_attrib | level(14),
            "wp": wp(80),
            "skills": knows_common | knows_ironflesh_2 | knows_power_strike_2 | knows_athletics_1,
        },
        "trp_hosokawa_yumi_ashigaru": {
            "name": "Hosokawa Yumi Ashigaru",
            "plural": "Hosokawa Yumi Ashigaru",
            "flags": tf_guarantee_ranged | tf_guarantee_armor | tf_guarantee_boots,
            "attrib": def_attrib | level(14),
            "wp": wp(75) | wp_archery(85),
            "skills": knows_common | knows_power_draw_2 | knows_athletics_1,
        },
        "trp_hosokawa_master_bowman": {
            "name": "Hosokawa Elite Yumi Ashigaru",
            "plural": "Hosokawa Elite Yumi Ashigaru",
            "flags": tf_guarantee_ranged | tf_guarantee_armor | tf_guarantee_boots | tf_guarantee_helmet,
            "attrib": def_attrib | level(22),
            "wp": wp(100) | wp_archery(130),
            "skills": knows_common | knows_power_draw_4 | knows_ironflesh_3 | knows_athletics_2,
        },
        "trp_hosokawa_samurai_retainer": {
            "name": "Hosokawa Samurai Retainer",
            "plural": "Hosokawa Samurai Retainers",
            "flags": tf_guarantee_armor | tf_guarantee_boots | tf_guarantee_helmet,
            "attrib": def_attrib | level(20),
            "wp": wp(110),
            "skills": knows_common | knows_ironflesh_3 | knows_power_strike_3 | knows_athletics_2,
        },
        "trp_hosokawa_yumi_samurai": {
            "name": "Hosokawa Foot Samurai",
            "plural": "Hosokawa Foot Samurai",
            "flags": tf_guarantee_armor | tf_guarantee_boots | tf_guarantee_helmet,
            "attrib": def_attrib | level(24),
            "wp": wp(125),
            "skills": knows_common | knows_ironflesh_4 | knows_power_strike_4 | knows_athletics_2,
        },
        "trp_hosokawa_samurai": {
            "name": "Hosokawa Mounted Samurai",
            "plural": "Hosokawa Mounted Samurai",
            "flags": tf_mounted | tf_guarantee_horse | tf_guarantee_armor | tf_guarantee_boots | tf_guarantee_helmet,
            "attrib": def_attrib | level(24),
            "wp": wp(125),
            "skills": knows_common | knows_riding_4 | knows_ironflesh_4 | knows_power_strike_4 | knows_athletics_2,
        },
        "trp_hosokawa_hatamoto_cavalry": {
            "name": "Hosokawa Elite Mounted Samurai",
            "plural": "Hosokawa Elite Mounted Samurai",
            "flags": tf_mounted | tf_guarantee_horse | tf_guarantee_armor | tf_guarantee_boots | tf_guarantee_helmet,
            "attrib": def_attrib | level(28),
            "wp": wp(145),
            "skills": knows_common | knows_riding_5 | knows_ironflesh_5 | knows_power_strike_5 | knows_athletics_3,
        },
    }

    for tid, cfg in hosokawa_troop_configs.items():
        if tid in curr_id_map:
            t = orig_troops[curr_id_map[tid]]
            if "name" in cfg: t[1] = cfg["name"]
            if "plural" in cfg: t[2] = cfg["plural"]
            if "flags" in cfg: t[3] = cfg["flags"]
            if "attrib" in cfg: t[8] = cfg["attrib"]
            if "wp" in cfg: t[9] = cfg["wp"]
            if "skills" in cfg: t[10] = cfg["skills"]

    # 显式重置所有细川 13 兵种 upgrade 槽位（消除旧的双分支残余）
    hosokawa_all_troops = [
        "trp_hosokawa_ashigaru_recruit", "trp_hosokawa_ashigaru",
        "trp_hosokawa_yari_ashigaru", "trp_hosokawa_veteran_yari_ashigaru", "trp_hosokawa_elite_yari_ashigaru",
        "trp_hosokawa_yumi_ashigaru", "trp_hosokawa_veteran_yumi_ashigaru", "trp_hosokawa_master_bowman",
        "trp_hosokawa_samurai_retainer",
        "trp_hosokawa_yumi_samurai", "trp_hosokawa_elite_foot_samurai",
        "trp_hosokawa_samurai", "trp_hosokawa_hatamoto_cavalry",
    ]
    for t_name in hosokawa_all_troops:
        if t_name in curr_id_map:
            t = orig_troops[curr_id_map[t_name]]
            while len(t) < 16:
                t.append(0)
            t[14] = 0
            t[15] = 0

    # 细川氏双轨升级链（足轻与武士彻底独立）
    # 足轻单线：新募(4) -> 足轻(9) -> (枪足轻(14) -> 熟练枪(18) -> 精锐枪(21)) / (弓足轻(14) -> 熟练弓(18) -> 精锐弓(22))
    _set_upgrade("trp_hosokawa_ashigaru_recruit", "trp_hosokawa_ashigaru", None)
    _set_upgrade("trp_hosokawa_ashigaru", "trp_hosokawa_yari_ashigaru", "trp_hosokawa_yumi_ashigaru")
    _set_upgrade("trp_hosokawa_yari_ashigaru", "trp_hosokawa_veteran_yari_ashigaru", None)
    _set_upgrade("trp_hosokawa_veteran_yari_ashigaru", "trp_hosokawa_elite_yari_ashigaru", None)
    _set_upgrade("trp_hosokawa_elite_yari_ashigaru", None, None)
    _set_upgrade("trp_hosokawa_yumi_ashigaru", "trp_hosokawa_veteran_yumi_ashigaru", None)
    _set_upgrade("trp_hosokawa_veteran_yumi_ashigaru", "trp_hosokawa_master_bowman", None)
    _set_upgrade("trp_hosokawa_master_bowman", None, None)

    # 武士单线：被官武士(20) -> (徒武者(24) -> 精锐徒武者(28)) / (骑马武者(24) -> 精锐骑马武者(28))
    _set_upgrade("trp_hosokawa_samurai_retainer", "trp_hosokawa_yumi_samurai", "trp_hosokawa_samurai")
    _set_upgrade("trp_hosokawa_yumi_samurai", "trp_hosokawa_elite_foot_samurai", None)
    _set_upgrade("trp_hosokawa_elite_foot_samurai", None, None)
    _set_upgrade("trp_hosokawa_samurai", "trp_hosokawa_hatamoto_cavalry", None)
    _set_upgrade("trp_hosokawa_hatamoto_cavalry", None, None)
    # === END K7 细川 ===

    # === MEIO1493: K6 山名氏属性、等级、旗标覆盖与双轨升级链（S5 阶段）===
    yamana_troop_configs = {
        "trp_sarranid_recruit": {
            "name": "Yamana Ashigaru Recruit",
            "plural": "Yamana Ashigaru Recruits",
            "flags": tf_guarantee_armor | tf_guarantee_helmet,
            "attrib": def_attrib | level(4),
            "wp": wp(40),
            "skills": knows_common,
        },
        "trp_sarranid_footman": {
            "name": "Yamana Ashigaru",
            "plural": "Yamana Ashigaru",
            "flags": tf_guarantee_armor | tf_guarantee_boots,
            "attrib": def_attrib | level(9),
            "wp": wp(65),
            "skills": knows_common | knows_ironflesh_2 | knows_power_strike_1,
        },
        "trp_sarranid_veteran_footman": {
            "name": "Yamana Heavy Ashigaru",
            "plural": "Yamana Heavy Ashigaru",
            "flags": tf_guarantee_armor | tf_guarantee_boots | tf_guarantee_helmet,
            "attrib": def_attrib | level(14),
            "wp": wp(85),
            "skills": knows_common | knows_ironflesh_3 | knows_power_strike_2 | knows_athletics_1,
        },
        "trp_sarranid_guard": {
            "name": "Yamana Otachi Troops",
            "plural": "Yamana Otachi Troops",
            "flags": tf_guarantee_armor | tf_guarantee_boots | tf_guarantee_helmet,
            "attrib": def_attrib | level(21),
            "wp": wp_melee(120),
            "skills": knows_common | knows_ironflesh_5 | knows_power_strike_4 | knows_athletics_2,
        },
        "trp_sarranid_horseman": {
            "name": "Yamana Nodachi Samurai",
            "plural": "Yamana Nodachi Samurai",
            "flags": tf_guarantee_armor,
            "attrib": def_attrib | level(20),
            "wp": wp_melee(115),
            "skills": knows_common | knows_ironflesh_4 | knows_power_strike_4 | knows_athletics_2,
        },
        "trp_sarranid_mamluke": {
            "name": "Yamana Senior Samurai",
            "plural": "Yamana Senior Samurai",
            "flags": tf_guarantee_armor | tf_guarantee_helmet | tf_guarantee_gloves,
            "attrib": def_attrib | level(28),
            "wp": wp_melee(145),
            "skills": knows_common | knows_ironflesh_6 | knows_power_strike_6 | knows_athletics_2,
        },
    }

    for tid, cfg in yamana_troop_configs.items():
        if tid in curr_id_map:
            t = orig_troops[curr_id_map[tid]]
            t[1] = cfg["name"]
            t[2] = cfg["plural"]
            t[3] = cfg["flags"]
            t[8] = cfg["attrib"]
            t[9] = cfg["wp"]
            t[10] = cfg["skills"]

    # 显式重置所有山名兵种与强盗的 upgrade 槽位（消除旧的双分支残余）
    for t_name in ["trp_sarranid_recruit", "trp_sarranid_footman", "trp_sarranid_veteran_footman",
                   "trp_sarranid_guard", "trp_sarranid_horseman", "trp_sarranid_mamluke",
                   "trp_sarranid_infantry", "trp_sarranid_skirmisher", "trp_sarranid_archer",
                   "trp_sarranid_master_archer", "trp_desert_bandit"]:
        if t_name in curr_id_map:
            t = orig_troops[curr_id_map[t_name]]
            while len(t) < 16:
                t.append(0)
            t[14] = 0
            t[15] = 0

    # 山名氏双轨升级链（武士足轻彻底分离）
    # 足轻单线：新兵(4) -> 足轻(9) -> 重武器足轻(14) -> 大太刀众(21)
    _set_upgrade("trp_sarranid_recruit", "trp_sarranid_footman", None)
    _set_upgrade("trp_sarranid_footman", "trp_sarranid_veteran_footman", None)
    _set_upgrade("trp_sarranid_veteran_footman", "trp_sarranid_guard", None)
    _set_upgrade("trp_sarranid_guard", None, None)

    # 武士单线：野太刀众(20) -> 宿老武士(28)
    _set_upgrade("trp_sarranid_horseman", "trp_sarranid_mamluke", None)
    _set_upgrade("trp_sarranid_mamluke", None, None)

    # 封存断开闲置旧槽位
    _set_upgrade("trp_sarranid_infantry", None, None)
    _set_upgrade("trp_sarranid_skirmisher", None, None)
    _set_upgrade("trp_sarranid_archer", None, None)
    _set_upgrade("trp_sarranid_master_archer", None, None)
    _set_upgrade("trp_desert_bandit", None, None)

    # WRECK 编译器适配：清理 compiler.WRECK.upgrades 中的旧条目并写入新双轨升级
    try:
        import compiler
        if hasattr(compiler, "WRECK") and hasattr(compiler.WRECK, "upgrades"):
            filter_set = {
                "sarranid_recruit", "sarranid_footman", "sarranid_veteran_footman",
                "sarranid_infantry", "sarranid_guard", "sarranid_skirmisher",
                "sarranid_archer", "sarranid_master_archer", "sarranid_horseman",
                "sarranid_mamluke", "desert_bandit",
                "hosokawa_ashigaru_recruit", "hosokawa_ashigaru",
                "hosokawa_yari_ashigaru", "hosokawa_veteran_yari_ashigaru", "hosokawa_elite_yari_ashigaru",
                "hosokawa_yumi_ashigaru", "hosokawa_veteran_yumi_ashigaru", "hosokawa_master_bowman",
                "hosokawa_samurai_retainer",
                "hosokawa_yumi_samurai", "hosokawa_elite_foot_samurai",
                "hosokawa_samurai", "hosokawa_hatamoto_cavalry",
                "hosokawa_skilled_yari_ashigaru", "hosokawa_skilled_yumi_ashigaru", "hosokawa_mounted_samurai"
            }
            compiler.WRECK.upgrades = [
                u for u in compiler.WRECK.upgrades
                if not (u[1] in filter_set or (len(u) > 2 and u[2] in filter_set) or (len(u) > 3 and u[3] in filter_set))
            ]
            compiler.WRECK.upgrades.append(("troops", "sarranid_recruit", "sarranid_footman", 0))
            compiler.WRECK.upgrades.append(("troops", "sarranid_footman", "sarranid_veteran_footman", 0))
            compiler.WRECK.upgrades.append(("troops", "sarranid_veteran_footman", "sarranid_guard", 0))
            compiler.WRECK.upgrades.append(("troops", "sarranid_horseman", "sarranid_mamluke", 0))
            # K7 细川升级链
            compiler.WRECK.upgrades.append(("troops", "hosokawa_ashigaru_recruit", "hosokawa_ashigaru", 0))
            compiler.WRECK.upgrades.append(("troops", "hosokawa_ashigaru", "hosokawa_yari_ashigaru", "hosokawa_yumi_ashigaru"))
            compiler.WRECK.upgrades.append(("troops", "hosokawa_yari_ashigaru", "hosokawa_veteran_yari_ashigaru", 0))
            compiler.WRECK.upgrades.append(("troops", "hosokawa_veteran_yari_ashigaru", "hosokawa_elite_yari_ashigaru", 0))
            compiler.WRECK.upgrades.append(("troops", "hosokawa_yumi_ashigaru", "hosokawa_veteran_yumi_ashigaru", 0))
            compiler.WRECK.upgrades.append(("troops", "hosokawa_veteran_yumi_ashigaru", "hosokawa_master_bowman", 0))
            compiler.WRECK.upgrades.append(("troops", "hosokawa_samurai_retainer", "hosokawa_yumi_samurai", "hosokawa_samurai"))
            compiler.WRECK.upgrades.append(("troops", "hosokawa_yumi_samurai", "hosokawa_elite_foot_samurai", 0))
            compiler.WRECK.upgrades.append(("troops", "hosokawa_samurai", "hosokawa_hatamoto_cavalry", 0))
    except Exception:
        pass
    # === END K6 山名 ===
