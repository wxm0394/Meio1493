# -*- coding: utf-8 -*-
from header_common import *
from header_operations import *
from header_triggers import *
from header_scenes import *
from module_constants import *

# ==============================================================================
# MEIO 1493: BUSHI EDITION 0.1 REMADE SCENES
# ==============================================================================

bushi_scenes = [
  ("bushi_town_1_center",sf_generate,"none", "none", (0,0),(100,100),-100,"0x000000003002498000035cd50000104100005e940000147b",[],[],"outer_terrain_plain"),
  ("bushi_town_5_center",sf_generate,"none", "none", (0,0),(100,100),-100,"0x000000003002498000035cd50000104100005e940000147b",[],[],"outer_terrain_plain"),
  ("bushi_town_23_center",sf_generate,"none", "none", (0,0),(100,100),-100,"0x000000003002498000035cd50000104100005e940000147b",[],[],"outer_terrain_plain"),
  ("bushi_town_1_castle",sf_indoors, "gekokujo_interior_palace", "bo_gekokujo_interior_palace", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_town_5_castle",sf_indoors, "gekokujo_interior_small", "bo_gekokujo_interior_small", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_town_7_castle",sf_indoors, "gekokujo_interior_palace", "bo_gekokujo_interior_palace", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_town_23_castle",sf_indoors, "gekokujo_interior_palace", "bo_gekokujo_interior_palace", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_town_25_castle",sf_indoors, "gekokujo_interior_palace", "bo_gekokujo_interior_palace", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_town_5_tavern",sf_indoors, "gekokujo_interior_inn", "bo_gekokujo_interior_inn", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_town_23_tavern",sf_indoors, "gekokujo_interior_inn", "bo_gekokujo_interior_inn", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_arena_3",sf_indoors, "gekokujo_interior_dojo", "bo_gekokujo_interior_dojo", (-200,-200),(200,200),-100,"0",["exit"],[]),
  ("bushi_arena_4",sf_indoors, "gekokujo_interior_dojo", "bo_gekokujo_interior_dojo", (-200,-200),(200,200),-100,"0",["exit"],[]),
  ("bushi_arena_1",sf_indoors, "gekokujo_interior_dojo", "bo_gekokujo_interior_dojo", (-200,-200),(200,200),-100,"0",["exit"],[]),
  ("bushi_arena_2",sf_indoors, "gekokujo_interior_dojo", "bo_gekokujo_interior_dojo", (-200,-200),(200,200),-100,"0",["exit"],[]),
  ("bushi_castle_6_interior",sf_indoors, "gekokujo_interior_palace", "bo_gekokujo_interior_palace", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_castle_11_interior",sf_indoors, "gekokujo_interior_palace", "bo_gekokujo_interior_palace", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_castle_51_interior",sf_indoors, "gekokujo_interior_small", "bo_gekokujo_interior_small", (-100,-100),(100,100),-100,"0",["exit"],[]),
  ("bushi_quick_battle_1",sf_generate,"none", "none", (0,0),(120,120),-100,"0x000000023002dee300045d1d000001bf0000299a0000638f",  [],[], "outer_terrain_plain"),
  ("bushi_quick_battle_2",sf_generate,"none", "none", (0,0),(120,120),-100,"0x0000000250001d630005114300006228000053bf00004eb9",  [],[], "outer_terrain_desert_b"),
  ("bushi_quick_battle_3",sf_generate,"none", "none", (0,0),(120,120),-100,"0x000000023002b76300046d2400000190000076300000692a",  [],[], "outer_terrain_plain"),
  ("bushi_quick_battle_4",sf_generate,"none", "none", (0,0),(120,120),-100,"0x000000025a00f23700057d5f00006d6a000050ba000036df",  [],[], "outer_terrain_desert_b"),
  ("bushi_quick_battle_5",sf_generate,"none", "none", (0,0),(100,100),-100,"0x000000012007985300055550000064d500005c060000759e", [],[],"outer_terrain_plain"),
  ("bushi_bogmir_village", sf_generate, "none", "none", (0,0), (100,100), -100, "0x000000023002dd19000691a40000566a000012a000001037", [], []),
  ("bushi_bogmir_smithy", sf_indoors, "smithy_interior", "bo_smithy_interior", (-40,-40), (40,40), -100, "0", [], [])
]
