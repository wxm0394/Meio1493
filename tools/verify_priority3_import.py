#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deprecated Priority 3 guard: ensures zero Touhou/firearm/Windows-shader P3 pollution remains."""
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
TARGET_MOD = os.path.dirname(SOURCE_DIR)
BANNED_P3_BRFS = [
    "th_shaders", "mm_shaders", "mm_british_firearms", "mm_french_firearms",
    "mm_german_firearms", "mm_russian_firearms", "touhou_particles", "th_Koakuma",
]


def main():
    print("=== Priority 3 Guard (Deprecated — 零污染守卫) ===")
    res_dir = os.path.join(TARGET_MOD, "Resource")
    ini_path = os.path.join(TARGET_MOD, "module.ini")
    errors = []
    if os.path.isdir(res_dir):
        for b in BANNED_P3_BRFS:
            if os.path.isfile(os.path.join(res_dir, f"{b}.brf")):
                errors.append(f"检测到残留 P3 污染包: Resource/{b}.brf（请运行 deploy_priority1_2_3_migration.py 清理）")
    if os.path.isfile(ini_path):
        ini_txt = open(ini_path, encoding="utf-8", errors="ignore").read()
        for b in BANNED_P3_BRFS:
            if re.search(rf"load_(?:mod|module)_resource\s*=\s*{re.escape(b)}\b", ini_txt, re.I):
                errors.append(f"module.ini 仍残留 P3 注册: {b}")
    if errors:
        for e in errors:
            print(f"  [FAIL] {e}")
        sys.exit(1)
    print("[PASS] Priority 3 已彻底清退，零东方/火枪/Windows着色器残留。")


if __name__ == "__main__":
    main()
