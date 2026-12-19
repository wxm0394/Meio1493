# -*- coding: utf-8 -*-
# MEIO 1493 S7: Tainted Paths Public Bathhouse (Sento) Scene Props (ModMerger module)
# - Registers the 4 custom props referenced by scn_public_bath.sco that are not already in module_scene_props.py.
#   (The other 5 props from GAP_REPORT.md §3 — carpet_with_pillows_a/b, light_red, city_fly_day,
#    city_fire_fly_night — are already defined in module_scene_props.py.)
# - Defaults use safe native Warband meshes so python2 compile.py succeeds with 0 errors even before
#   running tools/import_tp_bathhouse.py on Kali. Running tools/import_tp_bathhouse.py automatically
#   replaces the block between TP_BATH_PROP_START / TP_BATH_PROP_END with the exact Tainted Paths
#   meshes & collision bodies after Linux shader sanitization.

from header_common import *
from header_scene_props import *
from header_operations import *
from header_triggers import *
from module_constants import *

# TP_BATH_PROP_START
tp_bath_scene_props = [
    ("5_stand_cloth", 0, "stand_cloth", "bo_stand_cloth", []),
    ("5_grate", 0, "grate", "bograte", []),
    ("5_mill_flour_sack_desk_a", 0, "mill_flour_sack_desk_a", "bo_mill_flour_sack_desk_a", []),
    ("0_3_h_2", 0, "village_house_a", "bo_village_house_a", []),
]
# TP_BATH_PROP_END


def modmerge_scene_props(orig_scene_props):
    existing = set([p[0] for p in orig_scene_props])
    for prop in tp_bath_scene_props:
        if prop[0] not in existing:
            orig_scene_props.append(prop)
            existing.add(prop[0])


def modmerge(var_set):
    try:
        orig_scene_props = var_set["scene_props"]
        modmerge_scene_props(orig_scene_props)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "scene_props".')
