# -*- coding: utf-8 -*-
# MEIO 1493: Naval Battle Cleanup & Basic Boarding AI (ModMerger module)
# - Zero edits to redline module_mission_templates.py / module_scripts.py (D4)
# - 100% pure native Linux Warband opcodes (< 3000, zero WSE, D18)
# Features:
#   1) Strips "@current mission: ship" / "@current mission: reverse" debug spam
#   2) Enforces af_override_horse on ship_battle / ship_battle_reversed spawn entries
#   3) Overboard drowning trigger (z < -1.5m) to prevent underwater battle soft-locks
#   4) 2-phase naval boarding AI: deck archer suppression + tight gangplank push -> full boarding charge

from header_common import *
from header_operations import *
from header_mission_templates import *
from module_constants import *
from util_wrappers import *
from util_scripts import *

# ---------------------------------------------------------------------------
# 1. Overboard Drowning Protection (every 1.5s)
#    Agents knocked below water plane (z < -150cm) take 18 drowning dmg/tick
#    so battles never soft-lock with soldiers walking on the sea floor.
# ---------------------------------------------------------------------------
sengoku_naval_drowning = (
    1.5, 0, 0, [],
    [
        (set_fixed_point_multiplier, 100),
        (try_for_agents, ":agent"),
            (agent_is_alive, ":agent"),
            (agent_is_human, ":agent"),
            (agent_get_position, pos50, ":agent"),
            (position_get_z, ":z_cm", pos50),
            (lt, ":z_cm", -150),
            (agent_deliver_damage_to_agent, ":agent", ":agent", 18),
        (try_end),
    ]
)

# ---------------------------------------------------------------------------
# 2. Naval Boarding Phase 1 (t = 1s, once):
#    Hold deck archers for covering fire; tighten infantry formation for gangplank push.
# ---------------------------------------------------------------------------
sengoku_naval_boarding_phase1 = (
    1.0, 0, ti_once, [],
    [
        (try_for_range, ":team", 0, 4),
            (team_give_order, ":team", grc_archers, mordr_hold),
            (team_give_order, ":team", grc_archers, mordr_fire_at_will),
            (team_give_order, ":team", grc_infantry, mordr_stand_closer),
            (team_give_order, ":team", grc_infantry, mordr_charge),
        (try_end),
    ]
)

# ---------------------------------------------------------------------------
# 3. Naval Boarding Phase 2 (t = 30s, once):
#    Release archers to advance/board once gangplank melee is established
#    so remaining troops do not stall on opposite decks.
# ---------------------------------------------------------------------------
sengoku_naval_boarding_phase2 = (
    1.0, 0, ti_once,
    [
        (store_mission_timer_a, ":elapsed"),
        (ge, ":elapsed", 30),
    ],
    [
        (try_for_range, ":team", 0, 4),
            (team_give_order, ":team", grc_archers, mordr_charge),
            (team_give_order, ":team", grc_infantry, mordr_charge),
        (try_end),
    ]
)

sengoku_naval_triggers = [
    sengoku_naval_drowning,
    sengoku_naval_boarding_phase1,
    sengoku_naval_boarding_phase2,
]

NAVAL_TEMPLATES = [
    "ship_battle",
    "ship_battle_reversed",
]

def _strip_debug_messages(triggers):
    """Remove leftover '@current mission: ship/reverse' display_message calls from ti_on_agent_spawn."""
    for trig in triggers:
        if isinstance(trig, tuple) and len(trig) >= 5 and trig[0] == ti_on_agent_spawn:
            conseq = trig[4]
            if isinstance(conseq, list):
                conseq[:] = [
                    op for op in conseq
                    if not (
                        isinstance(op, tuple)
                        and len(op) >= 2
                        and op[0] == display_message
                        and isinstance(op[1], str)
                        and op[1].startswith("@current mission:")
                    )
                ]

def _force_dismount_spawns(spawn_records):
    """Add af_override_horse to every spawn record so cavalry fight on foot on ship decks."""
    for idx, rec in enumerate(spawn_records):
        if isinstance(rec, tuple) and len(rec) >= 6:
            spawn_records[idx] = (rec[0], rec[1], rec[2] | af_override_horse, rec[3], rec[4], rec[5])

def modmerge_mission_templates(orig_mission_templates):
    for tmpl_name in NAVAL_TEMPLATES:
        find_i = find_object(orig_mission_templates, tmpl_name)
        if find_i >= 0:
            _force_dismount_spawns(orig_mission_templates[find_i][4])
            _strip_debug_messages(orig_mission_templates[find_i][5])
            orig_mission_templates[find_i][5].extend(sengoku_naval_triggers)

def modmerge(var_set):
    try:
        orig_mission_templates = var_set["mission_templates"]
        modmerge_mission_templates(orig_mission_templates)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "mission_templates".')
