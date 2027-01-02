# -*- coding: utf-8 -*-
# MEIO 1493 S11: Sengoku Naval Scene Props (ModMerger module)
# - Maps 6 dynamic Sengoku ship hulls onto Meio1493's existing verified ship meshes
#   and bo_* collision bodies (plus boarding ramp and deck perimeter barrier).
# - Running tools/build_naval_collision_brf.py on Kali can optionally upgrade the
#   bo_* collision bodies in meio_naval_collision.brf without breaking prop IDs.

from header_common import *
from header_scene_props import *
from header_operations import *
from header_triggers import *
from module_constants import *

# VC_NAVAL_PROP_START
vc_naval_scene_props = [
    ("meio_dyn_ship_main_atakebune", sokf_moveable, "ship_c", "bo_ship_c", []),
    ("meio_dyn_ship_main_sekibune",  sokf_moveable, "gekokujo_s_ship_medium_1", "bo_gekokujo_s_ship_medium_1", []),
    ("meio_dyn_ship_main_hayabune",  sokf_moveable, "ship_b", "bo_ship_b", []),
    ("meio_dyn_ship_main_kobaya",    sokf_moveable, "gekokujo_s_boat_1", "bo_gekokujo_s_boat_1", []),
    ("meio_dyn_ship_main_kangosen",  sokf_moveable, "ship", "bo_ship", []),
    ("meio_dyn_ship_main_barge",     sokf_moveable, "gekokujo_s_boat_2", "bo_gekokujo_s_boat_2", []),
    ("meio_dyn_ship_ramp",           sokf_moveable, "bridge_wooden", "bo_bridge_wooden", []),
    ("meio_dyn_ship_cage",           sokf_invisible | sokf_type_barrier | sokf_moveable, "barrier_16m", "bo_barrier_16m", []),
]
# VC_NAVAL_PROP_END


def modmerge_scene_props(orig_scene_props):
    existing = set([p[0] for p in orig_scene_props])
    for prop in vc_naval_scene_props:
        if prop[0] not in existing:
            orig_scene_props.append(prop)
            existing.add(prop[0])


def modmerge(var_set):
    try:
        orig_scene_props = var_set["scene_props"]
        modmerge_scene_props(orig_scene_props)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "scene_props".')
