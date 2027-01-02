# -*- coding: utf-8 -*-
# MEIO 1493 S11: Sengoku Naval Battle Settlement Hooks (ModMerger module)
# - Complements sengoku_naval_mission_templates.py (drowning + 2-phase boarding AI)
# - Adds VC-style post-battle hull wear & enemy ship capture on victory
#   inside ship_battle and ship_battle_reversed.
# - Zero edits to redline module_mission_templates.py (D4), zero WSE opcodes (D18).

from header_common import *
from header_operations import *
from header_mission_templates import *
from module_constants import *
from util_wrappers import *
from util_scripts import *

vc_naval_battle_victory_hook = (
    1.0, 0, ti_once,
    [
        (store_mission_timer_a, ":elapsed"),
        (ge, ":elapsed", 5),
        (all_enemies_defeated, 5),
        (neg | main_hero_fallen),
    ],
    [
        (call_script, "script_vc_naval_apply_battle_wear", "p_main_party", 16),
        (call_script, "script_vc_naval_try_capture_ship"),
    ]
)

vc_naval_battle_defeat_wear = (
    1.0, 0, ti_once,
    [
        (main_hero_fallen),
    ],
    [
        (call_script, "script_vc_naval_apply_battle_wear", "p_main_party", 26),
    ]
)

VC_NAVAL_TRIGGERS = [
    vc_naval_battle_victory_hook,
    vc_naval_battle_defeat_wear,
]

VC_NAVAL_TEMPLATES = [
    "ship_battle",
    "ship_battle_reversed",
]


def modmerge_mission_templates(orig_mission_templates):
    for tmpl_name in VC_NAVAL_TEMPLATES:
        find_i = find_object(orig_mission_templates, tmpl_name)
        if find_i >= 0:
            orig_mission_templates[find_i][5].extend(VC_NAVAL_TRIGGERS)


def modmerge(var_set):
    try:
        orig_mission_templates = var_set["mission_templates"]
        modmerge_mission_templates(orig_mission_templates)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "mission_templates".')
