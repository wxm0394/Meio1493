# -*- coding: utf-8 -*-
# MEIO 1493 S11: Sengoku Naval System Constants (Adapted from VC 2.060 architecture)
# - Zero edits to redline files (D4)
# - 100% pure native Linux Warband opcodes (< 3000, zero WSE, D18)
# - Safe slot ranges isolated from Meio1493 ceilings:
#     party slots >= 400 (Meio1493 max = 311)
#     agent slots >= 130 (Meio1493 max = 110)
#     scene_prop slots >= 50 (Meio1493 max = 0)

# Party fleet slots (10-ship Sengoku Suigun fleet per party)
slot_party_vc_fleet_count   = 400
slot_party_vc_ship_type_0   = 401  # 401..410 (10 ships)
slot_party_vc_ship_hp_0     = 411  # 411..420 (hull durability 1..100%)
slot_party_vc_flagship_idx  = 421  # 0-based index of current flagship

# Agent naval slots
slot_agent_vc_ship_idx      = 130

# Scene prop naval slots
slot_scene_prop_vc_ship_type = 50
slot_scene_prop_vc_ship_hp   = 51

VC_MAX_FLEET_SHIPS = 10

# 6 Historical 1493 Sengoku Ship Classes (1..6)
vc_ship_type_atakebune = 1  # Large Atakebune Warship (大安宅船)
vc_ship_type_sekibune  = 2  # Medium Sekibune Warship (关船)
vc_ship_type_hayabune  = 3  # Fast Hayabune Raider (早船)
vc_ship_type_kobaya    = 4  # Scout Kobaya Skiff (小早)
vc_ship_type_kangosen  = 5  # Kangosen Trade Junk (勘合商船)
vc_ship_type_barge     = 6  # Coastal Transport Barge (沿岸驳船)

# Ship purchase prices (in Mon)
VC_SHIP_COST_ATAKEBUNE = 18000
VC_SHIP_COST_SEKIBUNE  = 10000
VC_SHIP_COST_HAYABUNE  = 6000
VC_SHIP_COST_KOBAYA    = 3200
VC_SHIP_COST_KANGOSEN  = 8500
VC_SHIP_COST_BARGE     = 2200

# Ship troop capacities
VC_SHIP_CAP_ATAKEBUNE = 90
VC_SHIP_CAP_SEKIBUNE  = 55
VC_SHIP_CAP_HAYABUNE  = 35
VC_SHIP_CAP_KOBAYA    = 20
VC_SHIP_CAP_KANGOSEN  = 65
VC_SHIP_CAP_BARGE     = 25
