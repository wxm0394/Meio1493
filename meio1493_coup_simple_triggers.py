# -*- coding: utf-8 -*-
# MEIO 1493 S10: 1493 Meio Coup Opening Event Trigger (ModMerger module)
# - Fires once on Day 1 as soon as the player enters the world map freely.
# - Sets $g_meio1493_coup_event_done = 1 and jumps to mnu_meio1493_coup_opening.
# - 100% pure native Linux Warband opcodes (< 3000, zero WSE, D18).

from header_common import *
from header_operations import *
from module_constants import *

meio1493_coup_simple_triggers = [
    (
        0.5,
        [
            (eq, "$g_meio1493_coup_event_done", 0),
            (eq, "$g_player_is_captive", 0),
            (map_free),
            (assign, "$g_meio1493_coup_event_done", 1),
            (jump_to_menu, "mnu_meio1493_coup_opening"),
        ],
    ),
]


def modmerge(var_set):
    try:
        orig_simple_triggers = var_set["simple_triggers"]
        orig_simple_triggers.extend(meio1493_coup_simple_triggers)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "simple_triggers".')
