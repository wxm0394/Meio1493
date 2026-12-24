# -*- coding: utf-8 -*-
# MEIO 1493 S7/S9/S11: Public Bathhouse (Sento) & Japanese Tavern NPC Fixes (ModMerger module)
# - Injects "town_public_bath" into the "town" menu (right before "town_leave") with unclothed bathers.
# - Injects "tb_jump_public_bath" into "meio1493_scene_testbench" for instant camp testing.
# - Disables Dickplomacy Dedal European chair-sitting NPCs (EPs 1..8, 10) in Japanese taverns (town_tavern)
#   and bathhouse (town_brothel), and applies af_override_everything to all mt_brothel EPs in scn_public_bath.
# - Uses strictly adult town walker NPCs (never trp_kidnapped_girl, per GAP_REPORT.md §4.1).

from header_common import *
from header_game_menus import *
from header_mission_templates import *
from header_operations import *
from module_constants import *

_tp_bath_swap_nude_skins = [
    (troop_get_type, "$g_tp_bath_player_orig_type", "trp_player"),
    (assign, "$g_tp_bath_male_troop", ":male_walker"),
    (troop_get_type, "$g_tp_bath_male_orig_type", ":male_walker"),
    (assign, "$g_tp_bath_female_troop", ":female_walker"),
    (troop_get_type, "$g_tp_bath_female_orig_type", ":female_walker"),
    (assign, "$g_tp_bath_skin_swapped", 1),
    (try_begin),
        (eq, "$g_cenzura", 0),
        (try_begin),
            (eq, "$g_tp_bath_player_orig_type", 0),
            (troop_set_type, "trp_player", 2),
        (else_try),
            (eq, "$g_tp_bath_player_orig_type", 1),
            (troop_set_type, "trp_player", 3),
        (try_end),
        (troop_set_type, ":male_walker", 2),
        (troop_set_type, ":female_walker", 3),
    (try_end),
]

_town_public_bath_option = (
    "town_public_bath",
    [
        (party_slot_eq, "$current_town", slot_party_type, spt_town),
        (eq, "$entry_to_town_forbidden", 0),
    ],
    "Visit the public bathhouse (Sento).",
    [
        (assign, "$talk_context", tc_tavern_talk),
        (modify_visitors_at_site, "scn_public_bath"),
        (reset_visitors),
        (set_visitor, 0, "trp_player"),
        (party_get_slot, ":center_faction", "$current_town", slot_center_original_faction),
        (try_begin),
            (le, ":center_faction", 0),
            (store_faction_of_party, ":center_faction", "$current_town"),
        (try_end),
        (faction_get_slot, ":center_culture", ":center_faction", slot_faction_culture),
        (try_begin),
            (le, ":center_culture", 0),
            (assign, ":center_culture", "fac_culture_1"),
        (try_end),
        (faction_get_slot, ":male_walker", ":center_culture", slot_faction_town_walker_male_troop),
        (try_begin),
            (le, ":male_walker", 0),
            (assign, ":male_walker", "trp_town_walker_1"),
        (try_end),
        (faction_get_slot, ":female_walker", ":center_culture", slot_faction_town_walker_female_troop),
        (try_begin),
            (le, ":female_walker", 0),
            (assign, ":female_walker", "trp_town_walker_2"),
        (try_end),
    ] + _tp_bath_swap_nude_skins + [
        (set_visitor, 1, ":male_walker"),
        (set_visitor, 2, ":female_walker"),
        (set_visitor, 3, ":male_walker"),
        (set_visitor, 4, ":female_walker"),
        (set_visitor, 5, ":female_walker"),
        (set_jump_mission, "mt_tp_public_bath_visit"),
        (jump_to_scene, "scn_public_bath"),
        (change_screen_mission),
    ],
    "Door to the public bathhouse.",
)

_testbench_public_bath_option = (
    "tb_jump_public_bath",
    [],
    "【S7 钱汤浴场直传】进入 Tainted Paths 移植公共浴场 (scn_public_bath)",
    [
        (modify_visitors_at_site, "scn_public_bath"),
        (reset_visitors),
        (set_visitor, 0, "trp_player"),
        (assign, ":male_walker", "trp_town_walker_1"),
        (assign, ":female_walker", "trp_town_walker_2"),
    ] + _tp_bath_swap_nude_skins + [
        (set_visitor, 1, ":male_walker"),
        (set_visitor, 2, ":female_walker"),
        (set_visitor, 3, ":female_walker"),
        (set_jump_mission, "mt_tp_public_bath_visit"),
        (jump_to_scene, "scn_public_bath"),
        (change_screen_mission),
    ],
)


def _insert_option_into_menu(menus, menu_id, new_opt, before_opt_id=None, after_opt_id=None):
    for idx, m in enumerate(menus):
        if m[0] != menu_id:
            continue
        opts = list(m[5])
        if any(o[0] == new_opt[0] for o in opts):
            return
        insert_pos = len(opts)
        if before_opt_id is not None:
            for j, o in enumerate(opts):
                if o[0] == before_opt_id:
                    insert_pos = j
                    break
        elif after_opt_id is not None:
            for j, o in enumerate(opts):
                if o[0] == after_opt_id:
                    insert_pos = j + 1
                    break
        opts.insert(insert_pos, new_opt)
        menus[idx] = (m[0], m[1], m[2], m[3], m[4], opts)
        return


def _disable_dedal_tavern_sitters(orig_game_menus):
    """Disable Dickplomacy Dedal European chair-sitting NPCs (spawn indices 32..40 -> EPs 1..8, 10)
    in town_tavern, because Japanese tavern .sco scenes do not place chairs at European Dedal EPs.
    """
    for idx, m in enumerate(orig_game_menus):
        if m[0] != "town":
            continue
        opts = list(m[5])
        changed = False
        for j, opt in enumerate(opts):
            if opt[0] != "town_tavern":
                continue
            conseq = list(opt[3])
            new_conseq = []
            for op in conseq:
                if (
                    isinstance(op, tuple)
                    and len(op) == 4
                    and op[0] == try_for_range
                    and op[1] == ":entry"
                    and op[2] == 32
                    and op[3] == 41
                ):
                    new_conseq.append((try_for_range, ":entry", 32, 32))
                    changed = True
                else:
                    new_conseq.append(op)
            if changed:
                if len(opt) >= 5:
                    opts[j] = (opt[0], opt[1], opt[2], new_conseq, opt[4])
                else:
                    opts[j] = (opt[0], opt[1], opt[2], new_conseq)
            break
        if changed:
            orig_game_menus[idx] = (m[0], m[1], m[2], m[3], m[4], opts)
        return


def _redirect_town_brothel_to_public_bath(orig_game_menus):
    """S9/S11: Redirect player-owned town_brothel enterprise venue from European scn_tavern to S7 scn_public_bath,
    disable European Dedal chair-sitters (1..11), and strip all clothing (af_override_everything) for bathers.
    Leaves mt_fucking / script_start_fucking bed scenes intact so calibrated EP 1..5 Z-heights never break.
    """
    for idx, m in enumerate(orig_game_menus):
        if m[0] != "town":
            continue
        opts = list(m[5])
        changed = False
        for j, opt in enumerate(opts):
            if opt[0] != "town_brothel":
                continue
            conseq = list(opt[3])
            new_conseq = []
            for op in conseq:
                if (
                    isinstance(op, tuple)
                    and len(op) == 2
                    and op[0] in (modify_visitors_at_site, jump_to_scene)
                    and op[1] == "scn_tavern"
                ):
                    new_conseq.append((op[0], "scn_public_bath"))
                    changed = True
                elif (
                    isinstance(op, tuple)
                    and len(op) == 4
                    and op[0] == try_for_range
                    and op[1] == ":entry"
                    and op[2] == 1
                    and op[3] == 11
                ):
                    new_conseq.append((try_for_range, ":entry", 1, 1))
                    changed = True
                elif (
                    isinstance(op, tuple)
                    and len(op) == 1
                    and op[0] == change_screen_mission
                ):
                    new_conseq.extend([
                        (try_for_range, ":bath_ep", 0, 48),
                            (mission_tpl_entry_set_override_flags, "mt_brothel", ":bath_ep", af_override_everything),
                        (try_end),
                        op,
                    ])
                    changed = True
                else:
                    new_conseq.append(op)
            if changed:
                if len(opt) >= 5:
                    opts[j] = (opt[0], opt[1], opt[2], new_conseq, opt[4])
                else:
                    opts[j] = (opt[0], opt[1], opt[2], new_conseq)
            break
        if changed:
            orig_game_menus[idx] = (m[0], m[1], m[2], m[3], m[4], opts)
        return


def modmerge_game_menus(orig_game_menus):
    _disable_dedal_tavern_sitters(orig_game_menus)
    _redirect_town_brothel_to_public_bath(orig_game_menus)
    _insert_option_into_menu(
        orig_game_menus,
        "town",
        _town_public_bath_option,
        before_opt_id="town_leave",
    )
    _insert_option_into_menu(
        orig_game_menus,
        "meio1493_scene_testbench",
        _testbench_public_bath_option,
        after_opt_id="tb_jump_props_museum",
    )


def modmerge(var_set):
    try:
        orig_game_menus = var_set["game_menus"]
        modmerge_game_menus(orig_game_menus)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "game_menus".')
