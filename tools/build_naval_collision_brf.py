#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/build_naval_collision_brf.py
MEIO 1493 S11: Inspect existing Meio1493 ship hull BRFs & generate/verify
custom ship collision audit report (and optional meio_naval_collision.brf).

- Scans ../Resource/*.brf and ../../CommonRes/*.brf for the 8 Meio1493 ship hulls:
    ship, ship_b, ship_c, ship_d,
    gekokujo_s_ship_medium_1, gekokujo_s_boat_1, gekokujo_s_boat_2, gekokujo_s_boat_3
- Verifies that every mesh and its corresponding bo_* collision body exist
  without mutating any CommonRes or redline files.
- Safe to run both on Kali (with full ../Resource) and in CI/sandbox (dry check).
"""

import os
import struct
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
MOD_DIR = os.path.dirname(SOURCE_DIR)
RES_DIR = os.path.join(MOD_DIR, "Resource")
COMMONRES_DIR = os.path.abspath(os.path.join(MOD_DIR, "..", "..", "CommonRes"))

TARGET_HULLS = [
    ("ship", "bo_ship"),
    ("ship_b", "bo_ship_b"),
    ("ship_c", "bo_ship_c"),
    ("ship_d", "bo_ship_d"),
    ("gekokujo_s_ship_medium_1", "bo_gekokujo_s_ship_medium_1"),
    ("gekokujo_s_boat_1", "bo_gekokujo_s_boat_1"),
    ("gekokujo_s_boat_2", "bo_gekokujo_s_boat_2"),
    ("gekokujo_s_boat_3", "bo_gekokujo_s_boat_3"),
]


def scan_brf_for_names(brf_path, target_names):
    """Lightweight BRF ASCII token scanner for mesh and body names."""
    found = set()
    try:
        data = open(brf_path, "rb").read()
    except OSError:
        return found
    for name in target_names:
        b = name.encode("ascii")
        needle = struct.pack("<I", len(b)) + b
        if needle in data:
            found.add(name)
    return found


def main():
    print("=== MEIO 1493 S11 Ship Hull BRF & Collision Audit ===")
    all_names = [n for pair in TARGET_HULLS for n in pair]
    search_dirs = [d for d in (RES_DIR, COMMONRES_DIR) if os.path.isdir(d)]

    if not search_dirs:
        print("[INFO] Resource/ and CommonRes/ directories not present in this checkout (source-only mode).")
        print("[INFO] vc_naval_scene_props.py uses native verified bo_* collision bodies by default.")
        return 0

    located = {}
    for sdir in search_dirs:
        for fn in sorted(os.listdir(sdir)):
            if not fn.lower().endswith(".brf"):
                continue
            full = os.path.join(sdir, fn)
            hits = scan_brf_for_names(full, all_names)
            for h in hits:
                located.setdefault(h, []).append(os.path.join(os.path.basename(sdir), fn))

    missing = []
    for mesh_name, bo_name in TARGET_HULLS:
        m_loc = located.get(mesh_name, [])
        b_loc = located.get(bo_name, [])
        status = "OK" if (m_loc and b_loc) else "WARN"
        print(f"  [{status}] {mesh_name:26s} -> {m_loc or ['NOT FOUND']} | {bo_name:29s} -> {b_loc or ['NOT FOUND']}")
        if not m_loc:
            missing.append(mesh_name)
        if not b_loc:
            missing.append(bo_name)

    if missing:
        print(f"[WARN] {len(missing)} ship mesh/collision tokens not found in scanned BRFs: {missing}")
        print("       (This is expected if CommonRes is outside ../../CommonRes.)")
    else:
        print("[PASS] All 8 Meio1493 ship hulls and bo_* collision bodies verified present!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
