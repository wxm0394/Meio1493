# -*- coding: utf-8 -*-
# ==============================================================================
# Meio1493: ONR Tier 3 室町时代建筑、寝殿造、寺院室内与和风景观场景道具 (共 62 项)
# 包含：
# - 46 项 ONR 原版 `spr_*` 场景道具（保持原 ID 不变，100% 兼容 Tier 4 京都四区/寝殿造/佛寺/道场/宿屋 `.sco` 场景自动加载）
# - 16 项 补全挂载的室町屏风、书画挂轴、小判金、铜钱串、护符、落樱与寝殿造/佛寺室内大厅模型 (`spr_onr_*`)
# ==============================================================================
from header_common import *
from header_scene_props import *
from header_operations import *
from header_triggers import *

onr_scene_props = [
  # --- 1. 室町室内家具、障子、屏风与陈设 ---
  ("chabudai", 0, "chabudai", "bo_chabudai", []),
  ("tansu", 0, "tansu", "bo_tansu", []),
  ("futon", 0, "futon", "bo_futon", []),
  ("blue_cushion", 0, "blue_cushion", "bo_cushion", []),
  ("green_cushion", 0, "green_cushion", "bo_cushion", []),
  ("brown_cushion", 0, "brown_cushion", "bo_cushion", []),
  ("shoji_one_panel", 0, "shoji_one_panel", "bo_shoji_one_panel", []),
  ("shoji_two_panel", 0, "shoji_two_panel", "bo_shoji_two_panel", []),
  ("shoji_four_panel", 0, "shoji_four_panel", "bo_shoji_four_panel", []),
  ("banner_hosokawa", 0, "banner_hosokawa", "bo_banner_hosokawa", []),
  ("sign_merchant", 0, "sign_merchant", "0", []),
  ("sign_smithy", 0, "sign_smithy", "0", []),
  ("sign_inn", 0, "sign_inn", "0", []),
  ("sake_set", 0, "sake_set", "0", []),
  ("pillar1", 0, "pillar1", "bo_pillar1", []),
  ("box", 0, "wood_box", "bo_wood_box", []),
  ("table_lamp", 0, "lamp", "0", [
    (ti_on_scene_prop_init, [
      (set_position_delta, 0, 0, 25),
      (particle_system_add_new, "psys_candle_light"),
      (add_point_light, 10, 30),
    ]),
  ]),

  # --- 2. 庭园景观、阵幕与石灯笼 ---
  ("stone_lantern", 0, "stone_lantern_1", "bo_stone_lantern", [
    (ti_on_scene_prop_init, [
      (store_time_of_day, reg12),
      (neg|is_between, reg12, 5, 20),
      (set_position_delta, 0, 0, 145),
      (particle_system_add_new, "psys_candle_light"),
      (add_point_light, 15, 40),
    ]),
  ]),
  ("akunoya", 0, "akunoya", "bo_akunoya", []),
  ("cherry_tree", 0, "cherry_tree", "bo_tree_4_a", [
    (ti_on_scene_prop_init, [
      (set_position_delta, 0, 0, 400),
      (particle_system_add_new, "psys_fall_leafs_a"),
    ]),
  ]),
  ("cherry_tree_b", 0, "cherry_tree", "bo_tree_4_a", [
    (ti_on_scene_prop_init, [
      (set_position_delta, 0, 0, 400),
      (particle_system_add_new, "psys_fall_leafs_a"),
    ]),
  ]),

  # --- 3. 室町京都町屋、农舍、道场与寝殿造建筑外观 ---
  ("house_1", 0, "house_1", "bo_house_1", []),
  ("house_2", 0, "house_2", "bo_house_1", []),
  ("house_3", 0, "house_3", "bo_house_1", []),
  ("house_4", 0, "house_4", "bo_house_4", []),
  ("house_5", 0, "house_5", "bo_house_4", []),
  ("house_6", 0, "house_6", "bo_house_4", []),
  ("large_farmhouse1", 0, "large_farmhouse_1", "bo_large_house", []),
  ("large_farmhouse2", 0, "large_farmhouse_2", "bo_large_house", []),
  ("townhouse1", 0, "townhouse1", "bo_townhouse1", []),
  ("wood_stairs", 0, "wood_stairs", "bo_wood_stairs", []),
  ("dojo", 0, "house_2", "bo_house_1", []),
  ("shinden", 0, "shinden", "bo_shinden", []),
  ("small_manor", 0, "small_manor", "bo_small_manor", []),
  ("large_townhouse", 0, "shinden_small", "bo_shinden_small", []),

  # --- 4. 城郭、城墙、橹楼、城门与木桥 ---
  ("left_gate", 0, "left_gate", "bo_left_gate", []),
  ("right_gate", 0, "right_gate", "bo_right_gate", []),
  ("gate", 0, "gate", "bo_gate", []),
  ("tower", 0, "tower", "bo_tower", []),
  ("wall_30ft", 0, "wall_30ft", "bo_wall_30ft", []),
  ("wall_60ft", 0, "wall_60ft", "bo_wall_60ft", []),
  ("wall_120ft", 0, "wall_120ft", "bo_wall_120ft", []),
  ("wood_bridge_med", 0, "wood_bridge_med", "bo_wood_bridge_med", []),
  ("main_gate_house", 0, "main_gate_house", "bo_main_gate_house", []),
  ("gate_house_stairs", 0, "gate_house_stairs", "bo_gate_house_stairs", []),
  ("simple_fortifications", 0, "crude_defense", "bo_crude_defense", []),

  # --- 5. 额外补全挂载的 16 个 ONR 未注册建筑与摆件网格 ---
  ("onr_cherry_blossom", 0, "cherry_blossom", "0", []),
  ("onr_folding_screen", 0, "folding_screen", "bo_shoji_two_panel", []),
  ("onr_calligraphy_01", 0, "calligraphy01", "0", []),
  ("onr_calligraphy_02", 0, "calligraphy02", "0", []),
  ("onr_koban", 0, "koban", "0", []),
  ("onr_string_of_coins", 0, "string_of_coins", "0", []),
  ("onr_tendai_charm", 0, "tendai_charm", "0", []),
  ("onr_shinden_main_hall", 0, "shinden_main_hall", "bo_shinden_hall", []),
  ("onr_shinden_east_hall", 0, "shinden_east_hall", "bo_shinden_hall", []),
  ("onr_shinden_west_hall", 0, "shinden_west_hall", "bo_shinden_hall", []),
  ("onr_shinden_rear_hall", 0, "shinden_rear_hall", "bo_shinden_hall", []),
  ("onr_shinden_corridor", 0, "shinden_corridor", "bo_shinden_corridor", []),
  ("onr_temple1", 0, "temple1", "bo_temple1", []),
  ("onr_interior_room_1", 0, "interior_room_1", "bo_interior_room_1", []),
  ("onr_interior_room_ell", 0, "interior_room_ell", "bo_interior_room_ell", []),
  ("onr_cherry_tree_pink", 0, "cherry_tree", "bo_tree_4_a", []),
]
