# -*- coding: utf-8 -*-
# ==============================================================================
# Meio1493: ONR Tier 4 京都四区、室町寝殿造、延历寺、道场、宿屋与城下町场景定义 (共 41 个场景)
# ==============================================================================
from header_common import *
from header_operations import *
from header_triggers import *
from header_scenes import *
from module_constants import *

onr_scenes = [
  ("onr_novice_ground", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("village", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x0000000237200000c005b568000017ed0000575000001441", [], [], "outer_terrain_plain"),
  ("village_battle", sf_generate|sf_auto_entry_points, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x0000000237200000c005b568000017ed0000575000001441", [], [], "outer_terrain_plain"),
  ("town", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x0000000235600000c00a067c00007c6d0000075300004941", [], [], "outer_terrain_plain"),
  ("city", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x0000000233600000c00d234800003bb700006ab100004efd", [], [], "outer_terrain_plain"),
  ("city_south_ward", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x000000003a0005000005013e00006c2200007e040000221a", [], [], "outer_terrain_plain"),
  ("city_north_ward", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x0000000002000000c005856100003852000014f500000000", [], [], "outer_terrain_plain"),
  ("city_east_ward", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x0000000030000500000354d20000796d000015dd00003e5f", [], [], "outer_terrain_plain"),
  ("city_west_ward", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x0000000030000500000354d20000796d000015dd00003e5f", [], [], "outer_terrain_plain"),
  ("city_battle", sf_generate|sf_auto_entry_points, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x0000000233600000c00d234800003bb700006ab100004efd", [], [], "outer_terrain_plain"),
  ("guest_room", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("bandit_hideout", sf_indoors, "interior_room_ell", "bo_interior_room_ell", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("peddler", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0xba008c000001e0780000679c000042fa00004fc9", [], [], "outer_terrain_plain"),
  ("small_field", sf_generate|sf_auto_entry_points, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x3b22c505000344d500001d8b00003c4000000c13", [], [], "outer_terrain_plain"),
  ("onr_manor", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("store", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("smithy", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("inn", sf_indoors, "interior_room_ell", "bo_interior_room_ell", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("merchant_hall", sf_indoors, "interior_room_ell", "bo_interior_room_ell", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("temple", sf_indoors, "temple1", "bo_temple1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("south_kyoto_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("yodo_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("hikone_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("haga_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("imazu_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("oya_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("oe_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("iga_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("animation_test", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x300005000002709c000048ae000013fe00000ff6", [], [], "0"),
  ("shinden_main_hall", sf_indoors, "shinden_main_hall", "bo_shinden_hall", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("shinden_east_hall", sf_indoors, "shinden_east_hall", "bo_shinden_hall", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("shinden_west_hall", sf_indoors, "shinden_west_hall", "bo_shinden_hall", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("shinden_east_corridor", sf_indoors, "shinden_corridor", "bo_shinden_corridor", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("shinden_west_corridor", sf_indoors, "shinden_corridor", "bo_shinden_corridor", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("shinden_rear_corridor_1", sf_indoors, "shinden_corridor", "bo_shinden_corridor", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("shinden_rear_corridor_2", sf_indoors, "shinden_corridor", "bo_shinden_corridor", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("shinden_rear_hall", sf_indoors, "shinden_rear_hall", "bo_shinden_hall", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("forest_camp", sf_generate, "none", "none", (0.0, 0.0), (100.0, 100.0), -100.0, "0x00000000b7400809000715c500004cbc000032d90000760f", [], [], "outer_terrain_plain_2"),
  ("onr_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("onr_city_dojo", sf_indoors, "interior_room_1", "bo_interior_room_1", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
  ("onr_tatami_room", sf_indoors, "interior_room_ell", "bo_interior_room_ell", (-200.0, -200.0), (200.0, 200.0), -100.0, "0", [], [], "0"),
]
