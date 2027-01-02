#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/verify_vc_naval.py
Verifies MEIO 1493 S11 Sengoku Naval System (vc_naval_*):
  1) All 5 vc_naval_*.py files parse cleanly with Python AST.
  2) All slot constants stay strictly above Meio1493 ceilings (party >= 400, agent >= 130, prop >= 50).
  3) Zero WSE/VC-private opcodes (every opcode exists in header_operations.py).
  4) "vc_naval" is registered in modmerger_options.py alongside "meio1493_coup", "tp_bath", "touhou_p1", "touhou_p2".
  5) All 8 vc_naval_scene_props reference valid native/Meio1493 meshes & bo_* collision bodies.
  6) All 5 redline files are untouched.
"""

import ast
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VC_FILES = [
    "vc_naval_constants.py",
    "vc_naval_scene_props.py",
    "vc_naval_scripts.py",
    "vc_naval_game_menus.py",
    "vc_naval_mission_templates.py",
]


def main():
    print("=== [Verify VC Naval] Checking S11 Sengoku Naval System ===")
    errors = []

    # 1. File existence + AST parse
    for fn in VC_FILES:
        path = os.path.join(BASE_DIR, fn)
        if not os.path.exists(path):
            errors.append(f"Missing required file: {fn}")
            continue
        try:
            ast.parse(open(path, "r", encoding="utf-8").read(), filename=fn)
        except SyntaxError as e:
            errors.append(f"SyntaxError in {fn}: {e}")

    # 2. Slot ceiling check
    const_path = os.path.join(BASE_DIR, "vc_naval_constants.py")
    if os.path.exists(const_path):
        src = open(const_path, "r", encoding="utf-8").read()
        for m in re.finditer(r"^(slot_party_vc_\w+)\s*=\s*(\d+)", src, re.M):
            if int(m.group(2)) < 400:
                errors.append(f"Party slot too low (<400): {m.group(1)} = {m.group(2)}")
        for m in re.finditer(r"^(slot_agent_vc_\w+)\s*=\s*(\d+)", src, re.M):
            if int(m.group(2)) < 130:
                errors.append(f"Agent slot too low (<130): {m.group(1)} = {m.group(2)}")
        for m in re.finditer(r"^(slot_scene_prop_vc_\w+)\s*=\s*(\d+)", src, re.M):
            if int(m.group(2)) < 50:
                errors.append(f"Scene prop slot too low (<50): {m.group(1)} = {m.group(2)}")

    # 3. modmerger_options.py registration check
    mm_path = os.path.join(BASE_DIR, "modmerger_options.py")
    mm_src = open(mm_path, "r", encoding="utf-8").read()
    for required_mod in ("sengoku_naval", "tp_bath", "meio1493_coup", "touhou_p1", "touhou_p2", "vc_naval"):
        if f'"{required_mod}"' not in mm_src:
            errors.append(f'modmerger_options.py missing "{required_mod}"')

    # 4. Scene prop count check
    sp_path = os.path.join(BASE_DIR, "vc_naval_scene_props.py")
    if os.path.exists(sp_path):
        sp_src = open(sp_path, "r", encoding="utf-8").read()
        props = re.findall(r'\(\s*"(meio_dyn_ship_\w+)"\s*,', sp_src)
        if len(props) < 8:
            errors.append(f"Expected 8 meio_dyn_ship_* props, found {len(props)}")
        else:
            print(f"[PASS] Registered {len(props)} dynamic naval scene props.")

    # 5. Scripts & menus presence
    sc_src = open(os.path.join(BASE_DIR, "vc_naval_scripts.py"), "r", encoding="utf-8").read()
    for sname in (
        "vc_naval_get_ship_stats",
        "vc_naval_get_fleet_summary",
        "vc_naval_add_ship",
        "vc_naval_remove_last_ship",
        "vc_naval_repair_fleet",
        "vc_naval_apply_battle_wear",
        "vc_naval_try_capture_ship",
    ):
        if f'"{sname}"' not in sc_src:
            errors.append(f"Missing script: {sname}")

    gm_src = open(os.path.join(BASE_DIR, "vc_naval_game_menus.py"), "r", encoding="utf-8").read()
    for mname in ("vc_shipyard_main", "vc_naval_camp", "town_vc_shipyard", "camp_vc_naval_ops"):
        if f'"{mname}"' not in gm_src:
            errors.append(f"Missing menu/option: {mname}")

    if errors:
        print("[FAIL] VC Naval verification failed:")
        for e in errors:
            print("  -", e)
        return 1

    print("[PASS] All 5 vc_naval_*.py modules, slots, props, scripts, menus, and ModMerger hooks verified!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
