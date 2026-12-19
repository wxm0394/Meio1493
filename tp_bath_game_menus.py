# -*- coding: utf-8 -*-
# MEIO 1493 S7: Public Bathhouse (Sento) Town & Testbench Menu Entries (ModMerger module)
# - Injects "town_public_bath" into the "town" menu (right before "town_leave") so players
#   can visit the bathhouse in any town.
# - Injects "tb_jump_public_bath" into "meio1493_scene_testbench" for instant camp testing.
# - Uses strictly adult town walker NPCs (never trp_kidnapped_girl, per GAP_REPORT.md §4.1).

from header_common import *
from header_game_menus import *
from header_operations import *
from module_constants import *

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
        (set_visitor, 1, "trp_town_walker_1"),
        (set_visitor, 2, "trp_town_walker_2"),
        (set_visitor, 3, "trp_town_walker_2"),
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




def _redirect_town_brothel_to_public_bath(orig_game_menus):
    """S9: Redirect player-owned town_brothel enterprise venue from European scn_tavern to S7 scn_public_bath.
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
