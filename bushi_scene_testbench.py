# -*- coding: utf-8 -*-
from header_game_menus import *
from header_operations import *
from module_constants import *

# ==============================================================================
# MEIO 1493: BUSHI EDITION 0.1 SCENE TESTBENCH MENU
# ==============================================================================

bushi_scene_testbench_menu = (
  "bushi_scene_testbench", 0,
  "【下克上·武士重制版 (Bushi Edition) 核心重制场景巡礼测试台 (第 {reg10} / 2 页)】^"
  "• 第 1 页为大型复合野战场、城下町与隐秘名刀锻造山村；^"
  "• 第 2 页为豪华大名天守殿堂、剑术道场与町中酒馆；^"
  "• 点击任意场景即可立即进入自由跑图/测试（按 Tab 键可直接退回本菜单）。",
  "none",
  [
    (store_add, reg10, "$g_bushi_tb_page", 1),
  ],
  [
    # --- PAGE 0: 大型野战战场、城下町与隐秘村庄 ---
    ("bushi_jump_qb3",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【快速战斗 3 (272KB)】战国高落差大型山城 + 城下町复合野战与攻防战场",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_quick_battle_3"),
       (change_screen_mission),
     ]),

    ("bushi_jump_qb2",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【快速战斗 2 (45KB)】密林关隘与涉水渡口防守阵地",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_quick_battle_2"),
       (change_screen_mission),
     ]),

    ("bushi_jump_qb4",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【快速战斗 4 (308KB)】大型平原丘陵决战复合战场",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_quick_battle_4"),
       (change_screen_mission),
     ]),

    ("bushi_jump_qb5",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【快速战斗 5 (250KB)】山地要塞关隘防御战",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_quick_battle_5"),
       (change_screen_mission),
     ]),

    ("bushi_jump_qb1",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【快速战斗 1 (178KB)】平原野战阵地战场",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_quick_battle_1"),
       (change_screen_mission),
     ]),

    ("bushi_jump_bogmir_village",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【金扇隐秘村落 (208KB)】名刀锻造隐秘山村 (瀑布、茅屋与演武场)",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_bogmir_village"),
       (change_screen_mission),
     ]),

    ("bushi_jump_bogmir_smithy",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【金扇名刀铁匠铺 (6KB)】隐秘山村名刀锻造工坊内室",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_bogmir_smithy"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_1_center",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【萨摩鹿儿岛城下町 (145KB)】町中主街与集市中心",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_1_center"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_23_center",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【江户城下町 (110KB)】关东重镇城下町主街",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_23_center"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_5_center",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "【宿场町城下町 (145KB)】宿场町集市街道中心",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_5_center"),
       (change_screen_mission),
     ]),

    # --- PAGE 1: 豪华天守殿堂、剑术道场与町中酒馆 ---
    ("bushi_jump_town_1_castle",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【鹿儿岛城大名评定殿 (17KB)】豪华天守内殿 (双排屏风/太刀架/大名主座)",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_1_castle"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_23_castle",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【江户城大名评定殿 (17KB)】江户豪华大名内殿 (屏风榻榻米与具足展架)",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_23_castle"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_5_castle",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【战国中型天守阁 (5.3KB)】名门天守评定室",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_5_castle"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_7_castle",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【名门会客天守殿 (5.8KB)】大名主客评定厅",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_7_castle"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_25_castle",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【守将内殿评定阁 (5.8KB)】武家守将天守内殿",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_25_castle"),
       (change_screen_mission),
     ]),

    ("bushi_jump_castle_11_interior",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【山城天守内殿 (5.8KB)】实战要塞天守内殿",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_castle_11_interior"),
       (change_screen_mission),
     ]),

    ("bushi_jump_castle_51_interior",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【山城小型内室 (5.3KB)】山城偏殿内室",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_castle_51_interior"),
       (change_screen_mission),
     ]),

    ("bushi_jump_castle_6_interior",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【战国天守阁内室 (5.8KB)】天守殿内厅",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_castle_6_interior"),
       (change_screen_mission),
     ]),

    ("bushi_jump_arena_1",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【战国剑术道场演武场 A】室内木质演武道场",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_arena_1"),
       (change_screen_mission),
     ]),

    ("bushi_jump_arena_2",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【战国剑术道场演武场 B】町中比武道场",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_arena_2"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_23_tavern",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【江户町中酒馆 (16.4KB)】町中和风酒亭内景",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_23_tavern"),
       (change_screen_mission),
     ]),

    ("bushi_jump_town_5_tavern",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "【宿场町酒馆 (16.4KB)】宿场町酒亭内景",
     [
       (set_jump_mission, "mt_ai_training"),
       (jump_to_scene, "scn_bushi_town_5_tavern"),
       (change_screen_mission),
     ]),

    # --- 翻页与返回控制 ---
    ("bushi_next_page",
     [
       (eq, "$g_bushi_tb_page", 0),
     ],
     "-> 前往下一页 (第 2 页：名城天守殿堂 / 剑术道场 / 町中酒馆)",
     [
       (assign, "$g_bushi_tb_page", 1),
       (jump_to_menu, "mnu_bushi_scene_testbench"),
     ]),

    ("bushi_prev_page",
     [
       (eq, "$g_bushi_tb_page", 1),
     ],
     "<- 返回上一页 (第 1 页：大型野战场 / 城下町 / 隐秘名刀山村)",
     [
       (assign, "$g_bushi_tb_page", 0),
       (jump_to_menu, "mnu_bushi_scene_testbench"),
     ]),

    ("bushi_back_camp", [], "返回扎营选单 (Back to Camp)",
     [
       (jump_to_menu, "mnu_camp"),
     ]),
  ]
)
