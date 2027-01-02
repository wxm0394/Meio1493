# -*- coding: utf-8 -*-
# MEIO 1493 S11: Sengoku Naval Shipyard & Fleet Operations Menus (ModMerger module)
# - Injects "town_vc_shipyard" into all 7 coastal port towns (slot_town_port >= p_port_1):
#     Mikuni (p_town_1), Tsuruga (p_town_2), Sakai (p_town_28), Tokushima (p_town_14),
#     Okayama/Ushimado (p_town_11), Shimonoseki (p_town_15), Hakata (p_town_17).
# - Injects "camp_vc_naval_ops" into "camp" menu for fleet status, disembarkation,
#   and emergency coastal rescue if stranded at sea.
# - Zero edits to redline files (D4), zero WSE opcodes (D18).

from header_common import *
from header_game_menus import *
from header_operations import *
from module_constants import *
from vc_naval_constants import *

_town_vc_shipyard_option = (
    "town_vc_shipyard",
    [
        (party_slot_ge, "$current_town", slot_town_port, "p_port_1"),
        (eq, "$entry_to_town_forbidden", 0),
    ],
    "Visit the Sengoku Fleet Shipyard (Suigun Dock).",
    [
        (jump_to_menu, "mnu_vc_shipyard_main"),
    ],
)

_camp_vc_naval_ops_option = (
    "camp_vc_naval_ops",
    [],
    "Inspect Sengoku Fleet & Naval Operations.",
    [
        (jump_to_menu, "mnu_vc_naval_camp"),
    ],
)


def _make_buy_ship_option(opt_id, ship_type, cost, label):
    return (
        opt_id,
        [
            (party_get_slot, ":cnt", "p_main_party", slot_party_vc_fleet_count),
            (lt, ":cnt", VC_MAX_FLEET_SHIPS),
            (store_troop_gold, ":gold", "trp_player"),
            (ge, ":gold", cost),
        ],
        label,
        [
            (troop_remove_gold, "trp_player", cost),
            (call_script, "script_vc_naval_add_ship", "p_main_party", ship_type, 100),
            (call_script, "script_vc_naval_get_ship_stats", ship_type),
            (display_message, "@Commissioned a new {s10} into your Sengoku fleet!", 0x66FF99),
            (jump_to_menu, "mnu_vc_shipyard_main"),
        ],
    )


vc_naval_menus = [
    (
        "vc_shipyard_main",
        0,
        "Sengoku Suigun Shipyard at {s12}^"
        "Owned Ships: {reg1} / 10 | Total Fleet Capacity: {reg2} troops | Current Party: {reg7}^"
        "Flagship: {s11} | Average Hull Integrity: {reg3}%^"
        "Commission warships, repair battle-worn hulls, or set sail directly from this port.",
        "none",
        [
            (set_background_mesh, "mesh_pic_camp"),
            (str_store_party_name, s12, "$current_town"),
            (call_script, "script_vc_naval_get_fleet_summary", "p_main_party"),
            (party_get_num_companions, ":party_men", "p_main_party"),
            (assign, reg7, ":party_men"),
        ],
        [
            (
                "vc_shipyard_set_sail",
                [
                    (party_get_slot, ":cnt", "p_main_party", slot_party_vc_fleet_count),
                    (gt, ":cnt", 0),
                ],
                "Set sail from this port with your Sengoku fleet.",
                [
                    (call_script, "script_vc_naval_get_fleet_summary", "p_main_party"),
                    (party_get_num_companions, ":party_men", "p_main_party"),
                    (try_begin),
                        (gt, ":party_men", reg2),
                        (assign, reg11, ":party_men"),
                        (assign, reg12, reg2),
                        (display_message, "@Fleet overloaded ({reg11} men vs {reg12} capacity). Buy more ships first!", 0xFF6666),
                    (else_try),
                        (party_get_slot, ":port_party", "$current_town", slot_town_port),
                        (assign, "$g_player_icon_state", pis_ship),
                        (party_set_flags, "p_main_party", pf_is_ship, 1),
                        (party_set_icon, "p_main_party", reg6),
                        (try_begin),
                            (ge, ":port_party", "p_port_1"),
                            (party_get_position, pos1, ":port_party"),
                            (map_get_water_position_around_position, pos2, pos1, 4),
                            (party_set_position, "p_main_party", pos2),
                        (try_end),
                        (display_message, "@Sengoku fleet weighs anchor! Fair winds across the seas.", 0x66CCFF),
                        (change_screen_map),
                    (try_end),
                ],
            ),
            _make_buy_ship_option(
                "vc_buy_atakebune",
                vc_ship_type_atakebune,
                VC_SHIP_COST_ATAKEBUNE,
                "Commission Atakebune Warship (Cap 90, 18000 Mon).",
            ),
            _make_buy_ship_option(
                "vc_buy_sekibune",
                vc_ship_type_sekibune,
                VC_SHIP_COST_SEKIBUNE,
                "Commission Sekibune Warship (Cap 55, 10000 Mon).",
            ),
            _make_buy_ship_option(
                "vc_buy_kangosen",
                vc_ship_type_kangosen,
                VC_SHIP_COST_KANGOSEN,
                "Commission Kangosen Trade Junk (Cap 65, 8500 Mon).",
            ),
            _make_buy_ship_option(
                "vc_buy_hayabune",
                vc_ship_type_hayabune,
                VC_SHIP_COST_HAYABUNE,
                "Commission Hayabune Raider (Cap 35, 6000 Mon).",
            ),
            _make_buy_ship_option(
                "vc_buy_kobaya",
                vc_ship_type_kobaya,
                VC_SHIP_COST_KOBAYA,
                "Commission Kobaya Skiff (Cap 20, 3200 Mon).",
            ),
            _make_buy_ship_option(
                "vc_buy_barge",
                vc_ship_type_barge,
                VC_SHIP_COST_BARGE,
                "Commission Coastal Barge (Cap 25, 2200 Mon).",
            ),
            (
                "vc_shipyard_repair_all",
                [
                    (call_script, "script_vc_naval_get_fleet_summary", "p_main_party"),
                    (gt, reg4, 0),
                    (store_troop_gold, ":gold", "trp_player"),
                    (ge, ":gold", reg4),
                ],
                "Repair all damaged fleet hulls ({reg4} Mon).",
                [
                    (call_script, "script_vc_naval_get_fleet_summary", "p_main_party"),
                    (troop_remove_gold, "trp_player", reg4),
                    (call_script, "script_vc_naval_repair_fleet", "p_main_party"),
                    (display_message, "@Shipwrights have restored every hull in your fleet to 100%.", 0x66FF99),
                    (jump_to_menu, "mnu_vc_shipyard_main"),
                ],
            ),
            (
                "vc_shipyard_sell_ship",
                [
                    (party_get_slot, ":cnt", "p_main_party", slot_party_vc_fleet_count),
                    (gt, ":cnt", 0),
                ],
                "Decommission and sell your newest ship (50% Mon refund).",
                [
                    (call_script, "script_vc_naval_remove_last_ship", "p_main_party"),
                    (try_begin),
                        (gt, reg0, 0),
                        (call_script, "script_vc_naval_get_ship_stats", reg0),
                        (store_div, ":refund", reg0, 2),
                        (troop_add_gold, "trp_player", ":refund"),
                        (assign, reg13, ":refund"),
                        (display_message, "@Sold {s10} for {reg13} Mon.", 0xFFD700),
                    (try_end),
                    (jump_to_menu, "mnu_vc_shipyard_main"),
                ],
            ),
            (
                "vc_shipyard_leave",
                [],
                "Return to the town square.",
                [
                    (jump_to_menu, "mnu_town"),
                ],
            ),
        ],
    ),
    (
        "vc_naval_camp",
        0,
        "Sengoku Fleet Ledger^"
        "Owned Ships: {reg1} / 10 | Total Fleet Capacity: {reg2} troops | Current Party: {reg7}^"
        "Flagship: {s11} | Average Hull Integrity: {reg3}%^"
        "Coastal Shipyards: Mikuni, Tsuruga, Sakai, Tokushima, Okayama, Shimonoseki, Hakata.",
        "none",
        [
            (set_background_mesh, "mesh_pic_camp"),
            (call_script, "script_vc_naval_get_fleet_summary", "p_main_party"),
            (party_get_num_companions, ":party_men", "p_main_party"),
            (assign, reg7, ":party_men"),
        ],
        [
            (
                "vc_camp_disembark_coast",
                [
                    (eq, "$g_player_icon_state", pis_ship),
                ],
                "Disembark onto the nearest coastline.",
                [
                    (party_get_position, pos1, "p_main_party"),
                    (map_get_land_position_around_position, pos0, pos1, 5),
                    (assign, "$g_player_icon_state", pis_normal),
                    (party_set_flags, "p_main_party", pf_is_ship, 0),
                    (party_set_icon, "p_main_party", "icon_player"),
                    (party_set_position, "p_main_party", pos0),
                    (display_message, "@Disembarked safely onto the coast.", 0x66CCFF),
                    (change_screen_map),
                ],
            ),
            (
                "vc_camp_rescue_sakai",
                [
                    (eq, "$g_player_icon_state", pis_ship),
                ],
                "Emergency Sail Back to Sakai Port (if stuck at sea).",
                [
                    (assign, "$g_player_icon_state", pis_normal),
                    (party_set_flags, "p_main_party", pf_is_ship, 0),
                    (party_set_icon, "p_main_party", "icon_player"),
                    (party_relocate_near_party, "p_main_party", "p_town_28", 2),
                    (display_message, "@Fleet safely returned to Sakai Harbor.", 0x66CCFF),
                    (change_screen_map),
                ],
            ),
            (
                "vc_camp_naval_back",
                [],
                "Back to camp menu.",
                [
                    (jump_to_menu, "mnu_camp"),
                ],
            ),
        ],
    ),
]


def _insert_option(menus, menu_id, new_opt, after_opt_id=None, before_opt_id=None):
    for idx, m in enumerate(menus):
        if m[0] != menu_id:
            continue
        opts = list(m[5])
        if any(o[0] == new_opt[0] for o in opts):
            return
        insert_pos = len(opts)
        if after_opt_id is not None:
            for j, o in enumerate(opts):
                if o[0] == after_opt_id:
                    insert_pos = j + 1
                    break
        elif before_opt_id is not None:
            for j, o in enumerate(opts):
                if o[0] == before_opt_id:
                    insert_pos = j
                    break
        opts.insert(insert_pos, new_opt)
        menus[idx] = (m[0], m[1], m[2], m[3], m[4], opts)
        return


def modmerge_game_menus(orig_game_menus):
    existing = set([m[0] for m in orig_game_menus])
    for m in vc_naval_menus:
        if m[0] not in existing:
            orig_game_menus.append(m)
            existing.add(m[0])
    _insert_option(orig_game_menus, "town", _town_vc_shipyard_option, after_opt_id="sail_from_port")
    _insert_option(orig_game_menus, "camp", _camp_vc_naval_ops_option, before_opt_id="resume_travelling")


def modmerge(var_set):
    try:
        orig_game_menus = var_set["game_menus"]
        modmerge_game_menus(orig_game_menus)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "game_menus".')
