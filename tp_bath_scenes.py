# -*- coding: utf-8 -*-
# MEIO 1493 S7: Tainted Paths Public Bathhouse (Sento) Scene Definition (ModMerger module)
# - Registers scn_public_bath cleanly without shifting any existing scene IDs.
# - Running tools/import_tp_bathhouse.py on Kali automatically syncs the exact flags, mesh, body,
#   bounds, water_level, terrain_code, and outer_terrain from Tainted Paths/scenes.txt.

from header_common import *
from header_scenes import *
from module_constants import *

# TP_BATH_SCENE_START
tp_bath_scenes = [
    (
        "public_bath",
        256,
        "none",
        "none",
        (0.0, 0.0),
        (200.0, 200.0),
        -0.5,
        "0x000000003a07b232000258960000013c00001fe100006dff",
        [],
        [],
        "outer_terrain_steppe",
    ),
]
# TP_BATH_SCENE_END


def modmerge_scenes(orig_scenes):
    existing = set([s[0] for s in orig_scenes])
    for scn in tp_bath_scenes:
        if scn[0] not in existing:
            orig_scenes.append(scn)
            existing.add(scn[0])


def modmerge(var_set):
    try:
        orig_scenes = var_set["scenes"]
        modmerge_scenes(orig_scenes)
    except KeyError:
        raise ValueError('Variable set does not contain expected variable: "scenes".')
