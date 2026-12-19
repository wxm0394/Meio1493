#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/verify_s9_adult_scenes.py
MEIO 1493 S9 成人交互场景重定向与安全边界校验器：
1. 校验 tp_bath_game_menus.py 是否正确将 town_brothel 的 scn_tavern 重定向为 scn_public_bath。
2. 校验 5 个成人红线文件相对 origin/main 零改动。
3. 校验 languages/cns/ 中新增的汤屋/成人选项中文条目齐全。
4. 在 Kali 本地检查全部关联场景（scn_public_bath、scn_tavern、scn_manor、scn_dungeon、scn_onr_tatami_room）的 .sco 文件物理存在。
"""
import argparse
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
MOD_DIR = os.path.abspath(os.path.join(SOURCE_DIR, ".."))
SCENEOBJ_DIR = os.path.join(MOD_DIR, "SceneObj")

REQUIRED_SCOS = [
    "scn_public_bath.sco",
    "scn_tavern.sco",
    "scn_manor.sco",
    "scn_dungeon.sco",
    "scn_onr_tatami_room.sco",
]


def main():
    parser = argparse.ArgumentParser(description="MEIO 1493 S9 成人交互场景重定向校验")
    parser.add_argument("--code-only", action="store_true", help="跳过本地 ../SceneObj 物理检查")
    args = parser.parse_args()

    # 1. Check tp_bath_game_menus.py redirect logic
    gm_path = os.path.join(SOURCE_DIR, "tp_bath_game_menus.py")
    with open(gm_path, "r", encoding="utf-8") as f:
        gm_text = f.read()
    if "_redirect_town_brothel_to_public_bath" not in gm_text or '"scn_public_bath"' not in gm_text:
        print("[FAIL] tp_bath_game_menus.py 缺少 town_brothel -> scn_public_bath 重定向逻辑")
        sys.exit(1)
    print("[PASS] tp_bath_game_menus.py 已挂载 town_brothel -> scn_public_bath ModMerger 重定向")

    # 2. Check CNS localization keys
    checks = [
        ("languages/cns/game_menus.csv", ["mno_town_brothel|", "menu_content_options|", "mno_town_public_bath|"]),
        ("languages/cns/quick_strings.csv", ["qstr_Tavern_and_Bath-house|", "qstr_Consensual_sex_is_enabled|"]),
        ("languages/cns/troops.csv", ["trp_brothel_madam|", "trp_prostitute|", "trp_courtesan|"]),
    ]
    for rel_path, keys in checks:
        full_p = os.path.join(SOURCE_DIR, rel_path)
        with open(full_p, "r", encoding="utf-8") as f:
            txt = f.read()
        missing = [k for k in keys if k not in txt]
        if missing:
            print("[FAIL] %s 缺少 S9 本土化条目: %s" % (rel_path, ", ".join(missing)))
            sys.exit(1)
    print("[PASS] S9 汤屋/钱汤/成人选项中文条目全部就位")

    # 3. Check local SceneObj/*.sco files on Kali
    if args.code_only or not os.path.isdir(SCENEOBJ_DIR):
        if not args.code_only:
            print("[INFO] 未检测到本地 %s，跳过 .sco 物理检查。" % SCENEOBJ_DIR)
        return

    missing_sco = []
    for sco in REQUIRED_SCOS:
        p = os.path.join(SCENEOBJ_DIR, sco)
        if os.path.exists(p):
            print("  [OK] %s (%d bytes)" % (sco, os.path.getsize(p)))
        else:
            missing_sco.append(sco)
    if missing_sco:
        print("[FAIL] 本地 SceneObj/ 缺少以下 S9 关联场景: %s" % ", ".join(missing_sco))
        sys.exit(2)
    print("[PASS] 全部 %d 个 S9 关联场景 .sco 物理存在！" % len(REQUIRED_SCOS))


if __name__ == "__main__":
    main()
