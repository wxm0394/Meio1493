#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/verify_s8_scenes.py
MEIO 1493 S8 场景绑定与本地 .sco 物理存在校验器：
1. 解析 d2026_scripts.py 中 S8 区域文化场景绑定块（含京都 town_6 专属场景），提取全部绑定的 scn_*。
2. 核对每个 scn_* 是否已在 module_scenes.py / onr_scenes.py / douran_scenes.py / bushi_scenes.py / d2026_scenes.py 注册。
3. 在 Kali 本地存在 ../SceneObj/ 目录时，逐一检查 ../SceneObj/<scn_id>.sco 是否 100% 物理存在。

用法：
    python3 tools/verify_s8_scenes.py
    python3 tools/verify_s8_scenes.py --code-only   # 仅校验源码注册与去重（无本地 SceneObj 时用）
"""
import argparse
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
MOD_DIR = os.path.abspath(os.path.join(SOURCE_DIR, ".."))
SCENEOBJ_DIR = os.path.join(MOD_DIR, "SceneObj")


def collect_registered_scenes():
    registered = {}
    scene_files = [
        "module_scenes.py",
        "onr_scenes.py",
        "douran_scenes.py",
        "bushi_scenes.py",
        "d2026_scenes.py",
        "tp_bath_scenes.py",
    ]
    pat = re.compile(r'\(\s*"([^"]+)"\s*,\s*([^,]+)\s*,\s*"([^"]*)"\s*,')
    for fn in scene_files:
        p = os.path.join(SOURCE_DIR, fn)
        if not os.path.exists(p):
            continue
        with open(p, "r", encoding="utf-8", errors="ignore") as f:
            for m in pat.finditer(f.read()):
                sid = "scn_" + m.group(1)
                if sid not in registered:
                    registered[sid] = (fn, m.group(2).strip(), m.group(3).strip())
    return registered


def parse_s8_bindings():
    ds_path = os.path.join(SOURCE_DIR, "d2026_scripts.py")
    with open(ds_path, "r", encoding="utf-8") as f:
        text = f.read()

    m = re.search(
        r"# === S8 REGIONAL JAPANESE SCENES START ===(.*?)# === S8 REGIONAL JAPANESE SCENES END ===",
        text,
        re.DOTALL,
    )
    if not m:
        raise ValueError("在 d2026_scripts.py 中未找到 S8 场景绑定标记块")
    block = m.group(1)

    bindings = re.findall(
        r'\(\s*party_set_slot\s*,\s*"(p_[^"]+)"\s*,\s*(slot_\w+)\s*,\s*"(scn_[^"]+)"\s*\)',
        block,
    )
    return bindings


def main():
    parser = argparse.ArgumentParser(description="MEIO 1493 S8 场景绑定与本地 .sco 物理存在校验")
    parser.add_argument("--code-only", action="store_true", help="仅校验源码注册与覆盖率，跳过 ../SceneObj 检查")
    args = parser.parse_args()

    registered = collect_registered_scenes()
    bindings = parse_s8_bindings()

    towns = set()
    castles = set()
    unique_scenes = set()
    by_slot = {}
    missing_code = []

    for party_id, slot_name, scn_id in bindings:
        if party_id.startswith("p_town_"):
            towns.add(party_id)
        elif party_id.startswith("p_castle_"):
            castles.add(party_id)
        unique_scenes.add(scn_id)
        by_slot.setdefault(slot_name, set()).add(scn_id)
        if scn_id not in registered:
            missing_code.append((party_id, slot_name, scn_id))

    print("=== [S8 Scene Verifier] 源码绑定统计 ===")
    print("  绑定总条数: %d | 覆盖城町: %d | 覆盖山城: %d | 去重场景数: %d" % (
        len(bindings), len(towns), len(castles), len(unique_scenes)
    ))
    for sl, scs in sorted(by_slot.items()):
        print("  %-18s: %2d 个不重复场景" % (sl, len(scs)))

    if missing_code:
        print("\n[FAIL] 以下 %d 处绑定引用了未注册的场景 ID:" % len(missing_code))
        for p, sl, sc in missing_code:
            print("  - %s %s -> %s" % (p, sl, sc))
        sys.exit(1)
    else:
        print("[PASS] 全部 %d 个绑定场景均已在模块源码中正式注册 (0 未定义 ID)。" % len(unique_scenes))

    if args.code_only or not os.path.isdir(SCENEOBJ_DIR):
        if not args.code_only:
            print("[INFO] 未检测到本地 %s，跳过 .sco 物理文件检查（请在 Kali 本地运行本脚本）。" % SCENEOBJ_DIR)
        return

    print("\n=== [S8 Scene Verifier] 本地 SceneObj/.sco 物理存在校验 ===")
    sco_files = set(os.listdir(SCENEOBJ_DIR))
    sco_lower = {f.lower(): f for f in sco_files}
    missing_sco = []
    case_mismatch = []

    for scn_id in sorted(unique_scenes):
        expected = scn_id + ".sco"
        if expected in sco_files:
            continue
        elif expected.lower() in sco_lower:
            case_mismatch.append((expected, sco_lower[expected.lower()]))
        else:
            src_file, flags, mesh = registered[scn_id]
            missing_sco.append((scn_id, src_file, flags, mesh))

    if case_mismatch:
        print("[WARN] 以下 %d 个 .sco 文件存在 Linux 大小写失配:" % len(case_mismatch))
        for exp, actual in case_mismatch:
            print("  - 期望 %s，实际 %s" % (exp, actual))

    if missing_sco:
        print("[FAIL] 本地 SceneObj/ 缺少以下 %d 个 .sco 文件:" % len(missing_sco))
        for sc, sf, fl, ms in missing_sco:
            print("  - %s.sco (定义于 %s, flags=%s, mesh=%s)" % (sc, sf, fl, ms))
        sys.exit(2)

    if case_mismatch:
        sys.exit(3)

    print("[PASS] 全部 %d 个 S8 绑定场景的 .sco 在 %s 中 100%% 物理存在且大小写一致！" % (
        len(unique_scenes), SCENEOBJ_DIR
    ))


if __name__ == "__main__":
    main()
