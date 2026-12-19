# -*- coding: utf-8 -*-
# MEIO 1493 S7: Public Bathhouse (Sento) Visit Mission Template (ModMerger module)
# - Zero edits to redline module_mission_templates.py / module_scripts.py (D4)
# - 100% pure native Linux Warband opcodes (< 3000, zero WSE, D18)
# - Provides clean entry points 0..31 for player + adult bathhouse patrons/attendants,
#   NPC initialization via script_init_town_agent, and TAB exit back to town/testbench menu.

from header_common import *
from header_operations import *
from header_mission_templates import *
from header_triggers import *
from module_constants import *

_tp_bath_spawn_records = [
    (0, mtef_visitor_source | mtef_team_0, af_override_horse | af_override_weapons | af_override_head, 0, 1, []),
] + [
    (ep, mtef_visitor_source | mtef_team_0, af_override_horse | af_override_weapons, 0, 1, [])
    for ep in range(1, 32)
]

tp_bath_mission_templates = [
    (
        "tp_public_bath_visit",
        0,
        -1,
        "You enter the public bathhouse.",
        _tp_bath_spawn_records,
        [
            (
                ti_before_mission_start,
                0,
                0,
                [],
                [
                    (display_message, "@You step into the steaming bathhouse. Press TAB to leave."),
                ],
            ),
            (
                ti_on_agent_spawn,
                0,
                0,
                [],
                [
                    (store_trigger_param_1, ":agent_no"),
                    (call_script, "script_init_town_agent", ":agent_no"),
                ],
            ),
            (
                ti_inventory_key_pressed,
                0,
                0,
                [
                    (set_trigger_result, 1),
                ],
                [],
            ),
            (
                ti_tab_pressed,
                0,
                0,
                [
                    (set_trigger_result, 1),
                ],
                [
                    (finish_mission, 0),
                ],
            ),
        ],
    ),
]


def modmerge_mission_templates(orig_mission_templates):
    existing = set([mt[0] for mt in orig_mission_templates])
    for mt in tp_bath_mission_templates:
        if mt[0] not in existing:
            orig_mission_templates.append(mt)
            existing.add(mt[0])


def modmerge(var_set):
    try:
        orig_mission_templates = var_set["mission_templates"]
        modmerge_mission_templates(orig_mission_templates)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "mission_templates".')
