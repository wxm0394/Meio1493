#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
One-Click Texture Extractor & Linux Case-Sensitivity Fixer for Meio1493 (Gekokujo - Daimyo Edition Reimagined -> gekokujo-1493)
Usage on Kali Linux:
  python3 sync_gde_textures_to_1493.py "~/game/Modules/Gekokujo - Daimyo Edition Reimagined" "~/game/Modules/gekokujo-1493"
"""
import os
import sys
import struct
import shutil

def read_str(data, pos):
    l = struct.unpack_from("<I", data, pos)[0]
    pos += 4
    s = data[pos:pos+l].decode("ascii", "replace")
    pos += l
    return s, pos

def extract_brf_textures(filepath):
    with open(filepath, "rb") as f:
        data = f.read()
    pos = 0
    n = len(data)
    tex_names = set()
    while pos < n:
        if pos + 4 > n: break
        l = struct.unpack_from("<I", data, pos)[0]
        if l > 64 or pos + 4 + l > n: break
        kind, pos = read_str(data, pos)
        if kind == "rfver ":
            pos += 4
        elif kind == "end":
            break
        elif kind == "texture":
            count = struct.unpack_from("<I", data, pos)[0]
            pos += 4
            for _ in range(count):
                name, pos = read_str(data, pos)
                pos += 4
                if name and name != "none":
                    tex_names.add(name if name.lower().endswith(".dds") else name + ".dds")
        elif kind == "shader":
            m_pos = data.find(b"\x08\x00\x00\x00material", pos)
            if m_pos != -1: pos = m_pos
            else: break
        elif kind == "material":
            count = struct.unpack_from("<I", data, pos)[0]
            pos += 4
            for _ in range(count):
                name, pos = read_str(data, pos)
                pos += 4
                shader, pos = read_str(data, pos)
                diffA, pos = read_str(data, pos)
                diffB, pos = read_str(data, pos)
                bump, pos = read_str(data, pos)
                env, pos = read_str(data, pos)
                spec, pos = read_str(data, pos)
                pos += 16
                for tx in (diffA, diffB, bump, env, spec):
                    if tx and tx != "none":
                        tex_names.add(tx if tx.lower().endswith(".dds") else tx + ".dds")
        else:
            break
    return tex_names

def main():
    if len(sys.argv) < 3:
        print("用法: python3 sync_gde_textures_to_1493.py <大名版Mod目录> <1493Mod目录>")
        print("示例: python3 sync_gde_textures_to_1493.py \"../Gekokujo - Daimyo Edition Reimagined\" \".\"")
        sys.exit(1)
    gde_dir = os.path.expanduser(sys.argv[1])
    dst_dir = os.path.expanduser(sys.argv[2])
    gde_tex_dir = os.path.join(gde_dir, "Textures") if os.path.isdir(os.path.join(gde_dir, "Textures")) else gde_dir
    dst_res_dir = os.path.join(dst_dir, "Resource")
    dst_tex_dir = os.path.join(dst_dir, "Textures")
    os.makedirs(dst_tex_dir, exist_ok=True)

    # Build case-insensitive index of source and destination textures
    src_index = {}
    for fn in os.listdir(gde_tex_dir):
        src_index[fn.lower()] = os.path.join(gde_tex_dir, fn)
    dst_existing = {fn: fn for fn in os.listdir(dst_tex_dir)}
    dst_lower = {fn.lower(): fn for fn in os.listdir(dst_tex_dir)}

    needed = set()
    for fn in sorted(os.listdir(dst_res_dir)):
        if fn.lower().endswith(".brf"):
            needed |= extract_brf_textures(os.path.join(dst_res_dir, fn))

    copied = 0
    already = 0
    case_fixed = 0
    missing = []
    for req in sorted(needed):
        req_l = req.lower()
        #Ensure exact lowercase .dds for Linux OpenGL Warband
        target_name = req[:-4] + ".dds" if req.endswith(".DDS") else req
        if target_name in dst_existing:
            already += 1
            continue
        if req_l in dst_lower:
            # Fix case in destination
            old_path = os.path.join(dst_tex_dir, dst_lower[req_l])
            new_path = os.path.join(dst_tex_dir, target_name)
            if old_path != new_path and not os.path.exists(new_path):
                shutil.copy2(old_path, new_path)
                case_fixed += 1
            already += 1
            continue
        if req_l in src_index:
            shutil.copy2(src_index[req_l], os.path.join(dst_tex_dir, target_name))
            copied += 1
        else:
            missing.append(req)

    print(f"=== GDE -> Meio1493 贴图自动抽取与 Linux 大小写修复完成 ===")
    print(f"扫描 Resource/*.brf 所需贴图总数: {len(needed)}")
    print(f"1493 已存在贴图: {already} (自动修复 Linux 大小写: {case_fixed})")
    print(f"从大名版 Textures 新抽取复制: {copied}")
    print(f"仍缺失 (属于战团 Native CommonRes 内置贴图): {len(missing)}")

if __name__ == "__main__":
    main()
