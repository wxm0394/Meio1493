# -*- coding: utf-8 -*-
# MEIO 1493: Sengoku Land Battle AI (ModMerger module)
# - Zero edits to redline module_mission_templates.py / module_scripts.py (D4)
# - 100% pure native Linux Warband opcodes (< 3000, zero WSE, D18)
# Features:
#   1) Yari/Polearm anti-cavalry weapon switching + frontal spear-bracing damage
#   2) Two-handed heavy weapon (nodachi / kanabo) engagement switching
#   3) Light archer skirmish kiting when enemies close in (5m..16m)

from header_common import *
from header_operations import *
from header_mission_templates import *
from header_items import *
from module_constants import *
from util_wrappers import *
from util_scripts import *

# Unused high agent slots (module_constants.py max is 110)
slot_agent_sengoku_bracing  = 210
slot_agent_sengoku_brace_cd = 211
slot_agent_sengoku_kiting   = 212

# ---------------------------------------------------------------------------
# 1A. Anti-Cavalry Polearm Switch + Heavy Two-Handed Weapon Switch (every 1.0s)
# ---------------------------------------------------------------------------
sengoku_ai_weapon_switch = (
    1.0, 0, 0, [],
    [
        (try_for_agents, ":agent"),
            (agent_is_alive, ":agent"),
            (agent_is_human, ":agent"),
            (agent_is_non_player, ":agent"),
            (neg|agent_is_routed, ":agent"),
            (agent_get_horse, ":my_horse", ":agent"),
            (lt, ":my_horse", 0),  # foot soldiers only

            # Scan weapon slots 0..3 for polearm / two-handed / one-handed sidearm
            (assign, ":polearm_item", -1),
            (assign, ":twohand_item", -1),
            (assign, ":onehand_item", -1),
            (try_for_range, ":slot", 0, 4),
                (agent_get_item_slot, ":item", ":agent", ":slot"),
                (gt, ":item", 0),
                (item_get_type, ":itype", ":item"),
                (try_begin),
                    (eq, ":itype", itp_type_polearm),
                    (eq, ":polearm_item", -1),
                    (assign, ":polearm_item", ":item"),
                (else_try),
                    (eq, ":itype", itp_type_two_handed_wpn),
                    (eq, ":twohand_item", -1),
                    (assign, ":twohand_item", ":item"),
                (else_try),
                    (eq, ":itype", itp_type_one_handed_wpn),
                    (eq, ":onehand_item", -1),
                    (assign, ":onehand_item", ":item"),
                (try_end),
            (try_end),

            # Skip agents that carry neither polearm nor two-handed weapon
            (this_or_next|gt, ":polearm_item", 0),
            (gt, ":twohand_item", 0),

            (agent_get_team, ":my_team", ":agent"),
            (agent_get_position, pos40, ":agent"),
            (assign, ":near_enemy_cav", 0),
            (assign, ":nearest_enemy_dist", 999),

            (try_for_agents, ":other"),
                (agent_is_alive, ":other"),
                (agent_is_human, ":other"),
                (agent_get_team, ":other_team", ":other"),
                (teams_are_enemies, ":my_team", ":other_team"),
                (agent_get_position, pos41, ":other"),
                (get_distance_between_positions_in_meters, ":dist", pos40, pos41),
                (try_begin),
                    (lt, ":dist", ":nearest_enemy_dist"),
                    (assign, ":nearest_enemy_dist", ":dist"),
                (try_end),
                (try_begin),
                    (le, ":dist", 18),
                    (agent_get_horse, ":other_horse", ":other"),
                    (ge, ":other_horse", 0),
                    (assign, ":near_enemy_cav", 1),
                (try_end),
            (try_end),

            (agent_get_wielded_item, ":wielded", ":agent", 0),
            (agent_set_slot, ":agent", slot_agent_sengoku_bracing, 0),

            (try_begin),
                # Priority 1: Enemy cavalry within 18m -> force polearm & mark anti-cav bracing
                (gt, ":polearm_item", 0),
                (eq, ":near_enemy_cav", 1),
                (try_begin),
                    (neq, ":wielded", ":polearm_item"),
                    (agent_set_wielded_item, ":agent", ":polearm_item"),
                (try_end),
                (agent_set_slot, ":agent", slot_agent_sengoku_bracing, 1),
            (else_try),
                # Priority 2: Pure infantry brawl (< 3m) -> switch to sidearm katana if carrying one
                (gt, ":polearm_item", 0),
                (eq, ":near_enemy_cav", 0),
                (le, ":nearest_enemy_dist", 3),
                (gt, ":onehand_item", 0),
                (eq, ":wielded", ":polearm_item"),
                (agent_set_wielded_item, ":agent", ":onehand_item"),
            (else_try),
                # Priority 3: Heavy 2H infantry (nodachi / kanabo) within 12m -> force main 2H weapon
                (gt, ":twohand_item", 0),
                (le, ":nearest_enemy_dist", 12),
                (neq, ":wielded", ":twohand_item"),
                (agent_set_wielded_item, ":agent", ":twohand_item"),
            (try_end),
        (try_end),
    ]
)

# ---------------------------------------------------------------------------
# 1B. Frontal Spear-Bracing Impact vs Charging Cavalry (every 0.25s)
# ---------------------------------------------------------------------------
sengoku_ai_spear_bracing = (
    0.25, 0, 0, [],
    [
        (set_fixed_point_multiplier, 100),
        (store_mission_timer_a_msec, ":now_ms"),
        (try_for_agents, ":pikeman"),
            (agent_is_alive, ":pikeman"),
            (agent_is_human, ":pikeman"),
            (agent_slot_eq, ":pikeman", slot_agent_sengoku_bracing, 1),
            (agent_get_horse, ":p_horse", ":pikeman"),
            (lt, ":p_horse", 0),

            # Cooldown check (1.5s)
            (agent_get_slot, ":cd_until", ":pikeman", slot_agent_sengoku_brace_cd),
            (ge, ":now_ms", ":cd_until"),

            # Must currently wield a polearm
            (agent_get_wielded_item, ":wielded", ":pikeman", 0),
            (gt, ":wielded", 0),
            (item_get_type, ":wtype", ":wielded"),
            (eq, ":wtype", itp_type_polearm),

            # Pikeman must be braced/steady (speed < 2.5 m/s -> speed_sq < 62500)
            (agent_get_speed, pos42, ":pikeman"),
            (position_get_x, ":pvx", pos42),
            (position_get_y, ":pvy", pos42),
            (store_mul, ":pvx2", ":pvx", ":pvx"),
            (store_mul, ":pvy2", ":pvy", ":pvy"),
            (store_add, ":pspd2", ":pvx2", ":pvy2"),
            (lt, ":pspd2", 62500),

            (agent_get_team, ":my_team", ":pikeman"),
            (agent_get_position, pos43, ":pikeman"),

            (try_for_agents, ":rider"),
                (agent_is_alive, ":rider"),
                (agent_is_human, ":rider"),
                (agent_get_horse, ":r_horse", ":rider"),
                (ge, ":r_horse", 0),
                (agent_is_alive, ":r_horse"),
                (agent_get_team, ":r_team", ":rider"),
                (teams_are_enemies, ":my_team", ":r_team"),

                (agent_get_position, pos44, ":rider"),
                (get_distance_between_positions_in_meters, ":dist", pos43, pos44),
                (le, ":dist", 3),

                # Frontal cone only: rider must NOT be behind the pikeman
                (neg|position_is_behind_position, pos44, pos43),

                # Rider must be charging fast (speed >= 5.5 m/s -> speed_sq >= 302500)
                (agent_get_speed, pos45, ":r_horse"),
                (position_get_x, ":rvx", pos45),
                (position_get_y, ":rvy", pos45),
                (store_mul, ":rvx2", ":rvx", ":rvx"),
                (store_mul, ":rvy2", ":rvy", ":rvy"),
                (store_add, ":rspd2", ":rvx2", ":rvy2"),
                (ge, ":rspd2", 302500),

                # Deliver spear-bracing damage to charging horse (40..65) & glancing hit to rider (12..22)
                (store_random_in_range, ":horse_dmg", 40, 66),
                (store_random_in_range, ":rider_dmg", 12, 23),
                (agent_deliver_damage_to_agent, ":pikeman", ":r_horse", ":horse_dmg", ":wielded"),
                (agent_deliver_damage_to_agent, ":pikeman", ":rider", ":rider_dmg", ":wielded"),

                (store_add, ":next_cd", ":now_ms", 1500),
                (agent_set_slot, ":pikeman", slot_agent_sengoku_brace_cd, ":next_cd"),
            (try_end),
        (try_end),
    ]
)

# ---------------------------------------------------------------------------
# 2. Archer Skirmish Kiting (every 1.5s) - Rokkaku / Ouchi light archers
# ---------------------------------------------------------------------------
sengoku_ai_archer_skirmish = (
    1.5, 0, 0, [],
    [
        (set_fixed_point_multiplier, 100),
        (try_for_agents, ":archer"),
            (agent_is_alive, ":archer"),
            (agent_is_human, ":archer"),
            (agent_is_non_player, ":archer"),
            (neg|agent_is_routed, ":archer"),
            (agent_get_horse, ":a_horse", ":archer"),
            (lt, ":a_horse", 0),

            (agent_get_wielded_item, ":wielded", ":archer", 0),
            (assign, ":is_bow_ready", 0),
            (try_begin),
                (gt, ":wielded", 0),
                (item_get_type, ":wtype", ":wielded"),
                (eq, ":wtype", itp_type_bow),
                (agent_get_ammo, ":ammo", ":archer", 1),
                (gt, ":ammo", 0),
                (assign, ":is_bow_ready", 1),
            (try_end),

            (try_begin),
                (eq, ":is_bow_ready", 0),
                # Release scripted mode if out of arrows or switched to melee
                (try_begin),
                    (agent_slot_eq, ":archer", slot_agent_sengoku_kiting, 1),
                    (agent_clear_scripted_mode, ":archer"),
                    (agent_set_slot, ":archer", slot_agent_sengoku_kiting, 0),
                (try_end),
            (else_try),
                (agent_get_team, ":my_team", ":archer"),
                (agent_get_position, pos46, ":archer"),
                (assign, ":nearest_dist", 999),
                (assign, ":nearest_enemy", -1),
                (try_for_agents, ":enemy"),
                    (agent_is_alive, ":enemy"),
                    (agent_is_human, ":enemy"),
                    (agent_get_team, ":e_team", ":enemy"),
                    (teams_are_enemies, ":my_team", ":e_team"),
                    (agent_get_position, pos47, ":enemy"),
                    (get_distance_between_positions_in_meters, ":dist", pos46, pos47),
                    (lt, ":dist", ":nearest_dist"),
                    (assign, ":nearest_dist", ":dist"),
                    (assign, ":nearest_enemy", ":enemy"),
                (try_end),

                (try_begin),
                    # Enemy closing in (5m..16m): step back ~8m away from enemy while still able to fire
                    (ge, ":nearest_enemy", 0),
                    (is_between, ":nearest_dist", 5, 17),
                    (agent_get_position, pos47, ":nearest_enemy"),
                    (position_get_x, ":ax", pos46),
                    (position_get_y, ":ay", pos46),
                    (position_get_x, ":ex", pos47),
                    (position_get_y, ":ey", pos47),
                    (store_sub, ":dx", ":ax", ":ex"),
                    (store_sub, ":dy", ":ay", ":ey"),
                    # Normalize roughly by nearest_dist (meters) -> * 8m step back
                    (val_mul, ":dx", 8),
                    (val_div, ":dx", ":nearest_dist"),
                    (val_mul, ":dy", 8),
                    (val_div, ":dy", ":nearest_dist"),
                    (store_add, ":tx", ":ax", ":dx"),
                    (store_add, ":ty", ":ay", ":dy"),
                    (copy_position, pos48, pos46),
                    (position_set_x, pos48, ":tx"),
                    (position_set_y, pos48, ":ty"),
                    (position_set_z_to_ground_level, pos48),
                    (agent_set_scripted_destination, ":archer", pos48, 0),
                    (agent_set_slot, ":archer", slot_agent_sengoku_kiting, 1),
                (else_try),
                    # Safe (>16m) or engaged in melee (<5m): hand back to native AI
                    (agent_slot_eq, ":archer", slot_agent_sengoku_kiting, 1),
                    (agent_clear_scripted_mode, ":archer"),
                    (agent_set_slot, ":archer", slot_agent_sengoku_kiting, 0),
                (try_end),
            (try_end),
        (try_end),
    ]
)

sengoku_land_ai_triggers = [
    sengoku_ai_weapon_switch,
    sengoku_ai_spear_bracing,
    sengoku_ai_archer_skirmish,
]

TARGET_FIELD_TEMPLATES = [
    "lead_charge",
    "village_attack_bandits",
    "village_raid",
]

def modmerge_mission_templates(orig_mission_templates):
    for tmpl_name in TARGET_FIELD_TEMPLATES:
        find_i = find_object(orig_mission_templates, tmpl_name)
        if find_i >= 0:
            orig_mission_templates[find_i][5].extend(sengoku_land_ai_triggers)

def modmerge(var_set):
    try:
        orig_mission_templates = var_set["mission_templates"]
        modmerge_mission_templates(orig_mission_templates)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "mission_templates".')
