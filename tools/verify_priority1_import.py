#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify Meio1493 Priority 1 (Gekokujo historical weapons & footwear) ModMerger & BRF integrity."""
import ast
import os
import re
import struct
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
TARGET_MOD = os.path.dirname(SOURCE_DIR)
P1_MODULE = os.path.join(SOURCE_DIR, "touhou_p1_items.py")
P1_BRFS = ["gekokujo_weapons", "gekokujo_boots"]
BAN_KW = ("arquebus", "teppo", "shotgun", "pistol", "musket", "rifle", "bullet", "cartridge", "cannon", "_new_new")


def main():
    errors = []
    print("=== Priority 1 Verification (1493 Safe ModMerger) ===")
    if not os.path.isfile(P1_MODULE):
        print(f"[FAIL] 缺少 {P1_MODULE}")
        sys.exit(1)
    txt = open(P1_MODULE, encoding="utf-8").read()
    ast.parse(txt, filename=P1_MODULE)

    ids = re.findall(r'^\s*\["([^"]+)",\s*"([^"]+)",', txt, re.M)
    print(f"  touhou_p1_items.py 条目数: {len(ids)}")
    if len(ids) < 90:
        errors.append(f"P1 物品数异常偏少: {len(ids)}")

    seen = set()
    for iid, iname in ids:
        low = (iid + " " + iname).lower()
        if any(k in low for k in BAN_KW):
            errors.append(f"违反 1493 红线的火器/作弊物品混入: {iid} ({iname})")
        if iid in seen:
            errors.append(f"重复物品 ID: {iid}")
        seen.add(iid)

    bad_hp = re.findall(r'hit_points\(([1-9]\d*)\)', txt)
    if bad_hp:
        errors.append(f"存在非零武器 hit_points 位域污染: {bad_hp[:5]}")
    if "fac_kingdom_9" not in txt:
        errors.append("all_kingdoms 缺少 fac_kingdom_7..9 势力")

    # Local BRF sanity check (if running on Kali)
    res_dir = os.path.join(TARGET_MOD, "Resource")
    if os.path.isdir(res_dir):
        mat_hdr = struct.pack("<I", 8) + b"material"
        for brf in P1_BRFS:
            p = os.path.join(res_dir, f"{brf}.brf")
            if not os.path.isfile(p):
                errors.append(f"缺少 BRF: {p}")
            else:
                raw = open(p, "rb").read()
                if b"diffuse_shader" in raw and mat_hdr not in raw and b"mesh" in raw:
                    errors.append(f"{brf}.brf 疑似 material 块头被破坏，请重新运行 deploy_priority1_2_3_migration.py")
                else:
                    print(f"  [OK] {brf}.brf ({os.path.getsize(p):,} bytes)")
    else:
        print("  [INFO] 非本地运行目录，跳过 ../Resource/*.brf 物理检查")

    if errors:
        for e in errors:
            print(f"  [FAIL] {e}")
        sys.exit(1)
    print("[PASS] Priority 1 全部校验通过！")


if __name__ == "__main__":
    main()
