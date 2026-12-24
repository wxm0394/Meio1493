#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/inspect_sco_entries.py
精确解析 Warband 二进制 .sco 场景文件（v1-v4），审计：
1. scn_public_bath.sco 的全部 Entry Points (ID 与 x,y,z 坐标) 以及核心浴池/坐垫道具坐标。
2. d2026_scripts.py 中全部绑定酒馆 .sco 的 Entry Points (核对 0, 9, 17..24 是否齐全)。
"""
import os
import re
import struct
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
SCENE_OBJ_DIR = os.path.join(os.path.dirname(SOURCE_DIR), "SceneObj")


def parse_sco(path):
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 12:
        return None
    magic, version, num_objects = struct.unpack_from("<iii", data, 0)
    if magic != -1000:
        # Older headerless sco: num_objects at offset 0
        version = 1
        num_objects = magic
        start_pos = 4
    else:
        start_pos = 12

    # Try exact Warband v4/v3/v2 layouts (meta_type, sub_kind, var1, var2, 12f, str, [3f scale])
    # In Warband .sco:
    #   meta_type (i4), sub_kind_no (i4), variation_id (i4), variation_id_2 (i4),
    #   matrix: s(3f), f(3f), u(3f), o(3f) = 48 bytes,
    #   id_str: len(i4) + bytes,
    #   if version >= 4: scale(3f) = 12 bytes
    # Note: some tools store string before matrix or omit var2; try standard first then fallback.
    layouts = [
        ("std_v4", 4, True, version >= 4),
        ("std_v3", 4, True, False),
        ("std_v2", 3, True, version >= 4),
        ("str_first_v4", 4, False, version >= 4),
    ]
    for name, n_hdr, mat_before_str, has_scale in layouts:
        pos = start_pos
        eps = []
        props = []
        ok = True
        for _ in range(num_objects):
            if pos + 4 * n_hdr > len(data):
                ok = False
                break
            hdr = struct.unpack_from("<" + "i" * n_hdr, data, pos)
            pos += 4 * n_hdr
            meta_type, sub_kind = hdr[0], hdr[1]
            if meta_type < 0 or meta_type > 10:
                ok = False
                break
            if mat_before_str:
                if pos + 52 > len(data):
                    ok = False
                    break
                mat = struct.unpack_from("<12f", data, pos)
                pos += 48
                slen = struct.unpack_from("<i", data, pos)[0]
                pos += 4
                if slen < 0 or slen > 256 or pos + slen > len(data):
                    ok = False
                    break
                raw_s = data[pos : pos + slen]
                pos += slen
            else:
                if pos + 4 > len(data):
                    ok = False
                    break
                slen = struct.unpack_from("<i", data, pos)[0]
                pos += 4
                if slen < 0 or slen > 256 or pos + slen + 48 > len(data):
                    ok = False
                    break
                raw_s = data[pos : pos + slen]
                pos += slen
                mat = struct.unpack_from("<12f", data, pos)
                pos += 48
            if has_scale:
                if pos + 12 > len(data):
                    ok = False
                    break
                pos += 12
            try:
                sid = raw_s.decode("ascii")
            except UnicodeDecodeError:
                ok = False
                break
            ox, oy, oz = mat[9], mat[10], mat[11]
            if meta_type == 1:
                eps.append((sub_kind, ox, oy, oz))
            elif meta_type == 0:
                props.append((sid, ox, oy, oz))
        if ok:
            return {"version": version, "layout": name, "num_objects": num_objects, "eps": eps, "props": props}
    return None


def main():
    if not os.path.isdir(SCENE_OBJ_DIR):
        print("[SKIP] 未找到本地 SceneObj 目录: %s（请在 Kali 本地运行）" % SCENE_OBJ_DIR)
        return

    print("=== [1] 温泉/钱汤场景 (scn_public_bath.sco) 入口点与道具坐标 ===")
    bath_path = os.path.join(SCENE_OBJ_DIR, "scn_public_bath.sco")
    if os.path.exists(bath_path):
        res = parse_sco(bath_path)
        if not res:
            print("  [WARN] 无法解析 scn_public_bath.sco")
        else:
            print("  version=%d, layout=%s, total_objects=%d, entry_points=%d" % (
                res["version"], res["layout"], res["num_objects"], len(res["eps"])
            ))
            for ep_id, x, y, z in sorted(res["eps"], key=lambda t: t[0]):
                print("    EP %2d : (x=%7.2f, y=%7.2f, z=%7.2f)" % (ep_id, x, y, z))
            key_props = ("0_3_h_2", "carpet_with_pillows", "table_round", "5_grate", "5_stand_cloth")
            print("  关键浴池/坐垫道具坐标:")
            for sid, x, y, z in res["props"]:
                if any(k in sid for k in key_props):
                    print("    prop %-28s : (x=%7.2f, y=%7.2f, z=%7.2f)" % (sid, x, y, z))
    else:
        print("  [MISS] 缺少 %s" % bath_path)

    print("\n=== [2] S8 全部绑定酒馆场景 (.sco) 入口点审计 ===")
    with open(os.path.join(SOURCE_DIR, "d2026_scripts.py"), "r", encoding="utf-8") as f:
        s_txt = f.read()
    taverns = sorted(set(re.findall(r'slot_town_tavern,\s*"(scn_[^"]+)"', s_txt)))
    for scn in taverns:
        p = os.path.join(SCENE_OBJ_DIR, scn + ".sco")
        if not os.path.exists(p):
            print("  [MISS] %s.sco" % scn)
            continue
        res = parse_sco(p)
        if not res:
            print("  [WARN] %s.sco 解析失败" % scn)
            continue
        ep_ids = sorted(set(e[0] for e in res["eps"]))
        req_core = [0, 9, 17, 18, 19, 20]
        missing = [e for e in req_core if e not in ep_ids]
        status = "OK" if not missing else ("MISSING " + str(missing))
        print("  %-32s | EPs=%s | %s" % (scn, ep_ids, status))


if __name__ == "__main__":
    main()
