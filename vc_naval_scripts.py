# -*- coding: utf-8 -*-
# MEIO 1493 S11: Sengoku Naval Fleet Scripts (ModMerger module)
# - Adapted from Viking Conquest 2.060 multi-ship fleet architecture
# - Zero edits to redline module_scripts.py (D4)
# - 100% pure native Linux Warband opcodes (< 3000, zero WSE, D18)

from header_common import *
from header_operations import *
from module_constants import *
from vc_naval_constants import *

vc_naval_scripts = [
    # script_vc_naval_get_ship_stats
    # Input: arg1 = ship_type (1..6)
    # Output: reg0 = cost, reg1 = capacity, reg2 = map_icon, s10 = ship class name
    ("vc_naval_get_ship_stats",
     [
         (store_script_param, ":ship_type", 1),
         (assign, reg0, VC_SHIP_COST_BARGE),
         (assign, reg1, VC_SHIP_CAP_BARGE),
         (assign, reg2, "icon_longboat"),
         (str_store_string, s10, "@Coastal Barge"),
         (try_begin),
             (eq, ":ship_type", vc_ship_type_atakebune),
             (assign, reg0, VC_SHIP_COST_ATAKEBUNE),
             (assign, reg1, VC_SHIP_CAP_ATAKEBUNE),
             (assign, reg2, "icon_carrack"),
             (str_store_string, s10, "@Atakebune Warship"),
         (else_try),
             (eq, ":ship_type", vc_ship_type_sekibune),
             (assign, reg0, VC_SHIP_COST_SEKIBUNE),
             (assign, reg1, VC_SHIP_CAP_SEKIBUNE),
             (assign, reg2, "icon_galley"),
             (str_store_string, s10, "@Sekibune Warship"),
         (else_try),
             (eq, ":ship_type", vc_ship_type_hayabune),
             (assign, reg0, VC_SHIP_COST_HAYABUNE),
             (assign, reg1, VC_SHIP_CAP_HAYABUNE),
             (assign, reg2, "icon_longboat"),
             (str_store_string, s10, "@Hayabune Raider"),
         (else_try),
             (eq, ":ship_type", vc_ship_type_kobaya),
             (assign, reg0, VC_SHIP_COST_KOBAYA),
             (assign, reg1, VC_SHIP_CAP_KOBAYA),
             (assign, reg2, "icon_dhow"),
             (str_store_string, s10, "@Kobaya Skiff"),
         (else_try),
             (eq, ":ship_type", vc_ship_type_kangosen),
             (assign, reg0, VC_SHIP_COST_KANGOSEN),
             (assign, reg1, VC_SHIP_CAP_KANGOSEN),
             (assign, reg2, "icon_ship"),
             (str_store_string, s10, "@Kangosen Trade Junk"),
         (try_end),
     ]),

    # script_vc_naval_get_fleet_summary
    # Input: arg1 = party_id
    # Output:
    #   reg1 = ship count (0..10)
    #   reg2 = total troop capacity
    #   reg3 = average hull HP (0..100)
    #   reg4 = repair cost (in Mon)
    #   reg5 = flagship ship_type (0 if none)
    #   reg6 = flagship map_icon
    #   s11  = flagship class name
    ("vc_naval_get_fleet_summary",
     [
         (store_script_param, ":party_id", 1),
         (party_get_slot, ":count", ":party_id", slot_party_vc_fleet_count),
         (val_clamp, ":count", 0, VC_MAX_FLEET_SHIPS + 1),
         (assign, ":total_cap", 0),
         (assign, ":total_hp", 0),
         (assign, ":total_missing_hp", 0),
         (assign, ":flagship_type", 0),
         (assign, ":flagship_icon", "icon_ship"),
         (str_store_string, s11, "@None"),
         (try_for_range, ":i", 0, ":count"),
             (store_add, ":type_slot", slot_party_vc_ship_type_0, ":i"),
             (store_add, ":hp_slot", slot_party_vc_ship_hp_0, ":i"),
             (party_get_slot, ":stype", ":party_id", ":type_slot"),
             (party_get_slot, ":shp", ":party_id", ":hp_slot"),
             (val_clamp, ":shp", 1, 101),
             (call_script, "script_vc_naval_get_ship_stats", ":stype"),
             (val_add, ":total_cap", reg1),
             (val_add, ":total_hp", ":shp"),
             (store_sub, ":missing", 100, ":shp"),
             (val_add, ":total_missing_hp", ":missing"),
             (try_begin),
                 (eq, ":i", 0),
                 (assign, ":flagship_type", ":stype"),
                 (assign, ":flagship_icon", reg2),
                 (str_store_string, s11, s10),
             (try_end),
         (try_end),
         (assign, ":avg_hp", 0),
         (try_begin),
             (gt, ":count", 0),
             (store_div, ":avg_hp", ":total_hp", ":count"),
         (try_end),
         (store_mul, ":repair_cost", ":total_missing_hp", 15),
         (assign, reg1, ":count"),
         (assign, reg2, ":total_cap"),
         (assign, reg3, ":avg_hp"),
         (assign, reg4, ":repair_cost"),
         (assign, reg5, ":flagship_type"),
         (assign, reg6, ":flagship_icon"),
     ]),

    # script_vc_naval_add_ship
    # Input: arg1 = party_id, arg2 = ship_type (1..6), arg3 = initial_hp (1..100)
    # Output: reg0 = 1 if added, 0 if fleet full
    ("vc_naval_add_ship",
     [
         (store_script_param, ":party_id", 1),
         (store_script_param, ":ship_type", 2),
         (store_script_param, ":init_hp", 3),
         (party_get_slot, ":count", ":party_id", slot_party_vc_fleet_count),
         (val_clamp, ":count", 0, VC_MAX_FLEET_SHIPS + 1),
         (try_begin),
             (lt, ":count", VC_MAX_FLEET_SHIPS),
             (val_clamp, ":init_hp", 10, 101),
             (store_add, ":type_slot", slot_party_vc_ship_type_0, ":count"),
             (store_add, ":hp_slot", slot_party_vc_ship_hp_0, ":count"),
             (party_set_slot, ":party_id", ":type_slot", ":ship_type"),
             (party_set_slot, ":party_id", ":hp_slot", ":init_hp"),
             (val_add, ":count", 1),
             (party_set_slot, ":party_id", slot_party_vc_fleet_count, ":count"),
             # Keep legacy slot_party_ship_type synced with flagship
             (try_begin),
                 (eq, ":count", 1),
                 (party_set_slot, ":party_id", slot_party_ship_type, ":ship_type"),
             (try_end),
             (assign, reg0, 1),
         (else_try),
             (assign, reg0, 0),
         (try_end),
     ]),

    # script_vc_naval_remove_last_ship
    # Input: arg1 = party_id
    # Output: reg0 = removed ship_type (0 if fleet empty)
    ("vc_naval_remove_last_ship",
     [
         (store_script_param, ":party_id", 1),
         (party_get_slot, ":count", ":party_id", slot_party_vc_fleet_count),
         (try_begin),
             (gt, ":count", 0),
             (val_sub, ":count", 1),
             (store_add, ":type_slot", slot_party_vc_ship_type_0, ":count"),
             (store_add, ":hp_slot", slot_party_vc_ship_hp_0, ":count"),
             (party_get_slot, ":removed_type", ":party_id", ":type_slot"),
             (party_set_slot, ":party_id", ":type_slot", 0),
             (party_set_slot, ":party_id", ":hp_slot", 0),
             (party_set_slot, ":party_id", slot_party_vc_fleet_count, ":count"),
             (try_begin),
                 (eq, ":count", 0),
                 (party_set_slot, ":party_id", slot_party_ship_type, 0),
             (try_end),
             (assign, reg0, ":removed_type"),
         (else_try),
             (assign, reg0, 0),
         (try_end),
     ]),

    # script_vc_naval_repair_fleet
    # Input: arg1 = party_id
    # Output: reg0 = repaired ship count
    ("vc_naval_repair_fleet",
     [
         (store_script_param, ":party_id", 1),
         (party_get_slot, ":count", ":party_id", slot_party_vc_fleet_count),
         (val_clamp, ":count", 0, VC_MAX_FLEET_SHIPS + 1),
         (assign, ":repaired", 0),
         (try_for_range, ":i", 0, ":count"),
             (store_add, ":hp_slot", slot_party_vc_ship_hp_0, ":i"),
             (party_get_slot, ":shp", ":party_id", ":hp_slot"),
             (try_begin),
                 (lt, ":shp", 100),
                 (party_set_slot, ":party_id", ":hp_slot", 100),
                 (val_add, ":repaired", 1),
             (try_end),
         (try_end),
         (assign, reg0, ":repaired"),
     ]),

    # script_vc_naval_apply_battle_wear
    # Input: arg1 = party_id, arg2 = max_damage (e.g. 15)
    # Applies realistic sea-battle hull wear to all ships in the fleet (clamped >= 15% HP).
    ("vc_naval_apply_battle_wear",
     [
         (store_script_param, ":party_id", 1),
         (store_script_param, ":max_dmg", 2),
         (party_get_slot, ":count", ":party_id", slot_party_vc_fleet_count),
         (val_clamp, ":count", 0, VC_MAX_FLEET_SHIPS + 1),
         (try_for_range, ":i", 0, ":count"),
             (store_add, ":hp_slot", slot_party_vc_ship_hp_0, ":i"),
             (party_get_slot, ":shp", ":party_id", ":hp_slot"),
             (store_random_in_range, ":dmg", 4, ":max_dmg"),
             (val_sub, ":shp", ":dmg"),
             (val_max, ":shp", 15),
             (party_set_slot, ":party_id", ":hp_slot", ":shp"),
         (try_end),
     ]),

    # script_vc_naval_try_capture_ship
    # Called after a player naval victory; 45% chance to capture a damaged enemy vessel.
    ("vc_naval_try_capture_ship",
     [
         (party_get_slot, ":count", "p_main_party", slot_party_vc_fleet_count),
         (try_begin),
             (lt, ":count", VC_MAX_FLEET_SHIPS),
             (store_random_in_range, ":roll", 0, 100),
             (lt, ":roll", 45),
             (store_random_in_range, ":prize_type", vc_ship_type_sekibune, vc_ship_type_barge + 1),
             (store_random_in_range, ":prize_hp", 45, 81),
             (call_script, "script_vc_naval_add_ship", "p_main_party", ":prize_type", ":prize_hp"),
             (eq, reg0, 1),
             (call_script, "script_vc_naval_get_ship_stats", ":prize_type"),
             (assign, reg10, ":prize_hp"),
             (display_message, "@Naval Victory! Captured an enemy {s10} (Hull {reg10}%).", 0x66FF99),
         (try_end),
     ]),
]


def modmerge_scripts(orig_scripts):
    existing = set([s[0] for s in orig_scripts])
    for sc in vc_naval_scripts:
        if sc[0] not in existing:
            orig_scripts.append(sc)
            existing.add(sc[0])


def modmerge(var_set):
    try:
        orig_scripts = var_set["scripts"]
        modmerge_scripts(orig_scripts)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "scripts".')
