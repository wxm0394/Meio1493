# -*- coding: utf-8 -*-
# MEIO 1493 S10: 1493 Meio Coup Opening Event Menu (ModMerger module)
# - Zero edits to redline module_scripts.py / module_mission_templates.py (D4)
# - 100% pure native Linux Warband opcodes (< 3000, zero WSE, D18)
# - Presents the April 1493 Meio Coup (Hosokawa Masamoto deposing Shogun Ashikaga Yoshiki)
#   and lets the player choose an opening stance with immediate diplomatic consequences
#   and explicit guidance to Ashikaga Yoshiki (trp_kingdom_7_pretender) in Yamaguchi (p_town_5).

from header_common import *
from header_game_menus import *
from header_operations import *
from module_constants import *

meio1493_coup_menus = [
    (
        "meio1493_coup_opening",
        0,
        "Meio 2nd Year, 4th Month (April 1493) — The Meio Coup!^"
        "Kanrei Hosokawa Masamoto has seized Kyoto, deposed the 10th Shogun Ashikaga Yoshiki, "
        "and enthroned Ashikaga Yoshizumi as puppet Shogun. Together with Hatakeyama Yoshitoyo "
        "and the Akamatsu clan, Hosokawa armies have declared war on Hatakeyama Masanaga in Kawachi and Kii.^"
        "The deposed Shogun Ashikaga Yoshiki has fled Kyoto and taken refuge at Yamaguchi under "
        "Ouchi Yoshioki, calling upon loyal samurai across Western Japan to restore the rightful Bakufu.^"
        "How will you respond to this upheaval?",
        "none",
        [
            (set_background_mesh, "mesh_pic_camp"),
        ],
        [
            (
                "meio1493_coup_back_yoshiki",
                [],
                "Swear to aid the exiled Shogun Ashikaga Yoshiki (Seek him at Yamaguchi).",
                [
                    (call_script, "script_change_player_relation_with_faction", "fac_kingdom_5", 10),
                    (call_script, "script_change_player_relation_with_faction", "fac_kingdom_3", 10),
                    (call_script, "script_change_player_relation_with_faction", "fac_kingdom_7", -10),
                    (call_script, "script_change_troop_renown", "trp_player", 15),
                    (display_message, "@Exiled Shogun Ashikaga Yoshiki awaits in the hall of Yamaguchi (Ouchi domain). Speak with him to launch the restoration!", 0xFFD700),
                    (change_screen_return),
                ],
            ),
            (
                "meio1493_coup_back_hosokawa",
                [],
                "Support Kanrei Hosokawa Masamoto and the new Kyoto Bakufu.",
                [
                    (call_script, "script_change_player_relation_with_faction", "fac_kingdom_7", 10),
                    (call_script, "script_change_player_relation_with_faction", "fac_kingdom_2", 5),
                    (call_script, "script_change_player_relation_with_faction", "fac_kingdom_3", -10),
                    (call_script, "script_change_troop_renown", "trp_player", 15),
                    (display_message, "@Word of your loyalty to Kanrei Hosokawa Masamoto spreads across Kyoto and Kinai.", 0xFFD700),
                    (change_screen_return),
                ],
            ),
            (
                "meio1493_coup_stay_neutral",
                [],
                "Remain uncommitted and watch the nine clans clash (+500 Mon travel funds).",
                [
                    (troop_add_gold, "trp_player", 500),
                    (display_message, "@You keep your counsel. Rumor says deposed Shogun Ashikaga Yoshiki has taken shelter in Yamaguchi.", 0xFFD700),
                    (change_screen_return),
                ],
            ),
        ],
    ),
]


def modmerge_game_menus(orig_game_menus):
    existing = set([m[0] for m in orig_game_menus])
    for m in meio1493_coup_menus:
        if m[0] not in existing:
            orig_game_menus.append(m)
            existing.add(m[0])


def modmerge(var_set):
    try:
        orig_game_menus = var_set["game_menus"]
        modmerge_game_menus(orig_game_menus)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "game_menus".')
