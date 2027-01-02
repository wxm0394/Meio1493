#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify Meio1493 Priority 2 (Japanese architecture & scene props) ModMerger & BRF integrity."""
import ast
import os
import re
import struct
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
TARGET_MOD = os.path.dirname(SOURCE_DIR)
P2_MODULE = os.path.join(SOURCE_DIR, "touhou_p2_scene_props.py")
P2_BRFS = [
    "50_tianzhao_building", "fort", "sencea", "senceb",
    "sencec", "senced", "sencee", "sencelife",
]
BAN_PROP_KW = ("loco", "rail", "train", "diyu", "miko", "modern", "ufo", "scarlet", "hakurei")


def main():
    errors = []
    print("=== Priority 2 Verification (1493 Safe ModMerger) ===")
    if not os.path.isfile(P2_MODULE):
        print(f"[FAIL] 缺少 {P2_MODULE}")
        sys.exit(1)
    txt = open(P2_MODULE, encoding="utf-8").read()
    ast.parse(txt, filename=P2_MODULE)

    ids = re.findall(r'^\s*\("([^"]+)",', txt, re.M)
    print(f"  touhou_p2_scene_props.py 条目数: {len(ids)}")
    if len(ids) < 200:
        errors.append(f"P2 道具数异常偏少: {len(ids)}")

    seen = set()
    for pid in ids:
        low = pid.lower()
        if any(k in low for k in BAN_PROP_KW):
            errors.append(f"存在非 1493 穿帮道具: {pid}")
        if pid in seen:
            errors.append(f"重复道具 ID: {pid}")
        seen.add(pid)

    res_dir = os.path.join(TARGET_MOD, "Resource")
    ini_path = os.path.join(TARGET_MOD, "module.ini")
    if os.path.isdir(res_dir) and os.path.isfile(ini_path):
        ini_txt = open(ini_path, encoding="utf-8", errors="ignore").read()
        for brf in P2_BRFS:
            p = os.path.join(res_dir, f"{brf}.brf")
            if not os.path.isfile(p) or os.path.getsize(p) == 0:
                errors.append(f"缺少或为空 BRF: {brf}.brf")
            if not re.search(rf"load_(?:mod|module)_resource\s*=\s*{re.escape(brf)}\b", ini_txt, re.I):
                errors.append(f"module.ini 未注册: {brf}")
        print(f"  [OK] 本地 8 个 P2 BRF 与 module.ini 注册校验完成")
    else:
        print("  [INFO] 非本地运行目录，跳过 ../Resource 与 ../module.ini 物理检查")

    if errors:
        for e in errors:
            print(f"  [FAIL] {e}")
        sys.exit(1)
    print("[PASS] Priority 2 全部校验通过！")


if __name__ == "__main__":
    main()
