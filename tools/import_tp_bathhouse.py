#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/import_tp_bathhouse.py
MEIO 1493 S7 自动化移植脚本：从本地 Tainted Paths 模组提取公共浴场 (scn_public_bath.sco)
及所有缺失自定义道具、BRF 网格/碰撞体/材质、DDS 贴图，执行 Linux 原生着色器降级，
并自动回填 tp_bath_scenes.py、tp_bath_scene_props.py 与 ../module.ini。

用法（在 Kali 的 Meio1493_source 目录下运行）：
    python3 tools/import_tp_bathhouse.py
    python3 tools/import_tp_bathhouse.py --tp-dir "/path/to/Tainted Paths"
"""
import argparse
import os
import re
import shutil
import struct
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
MOD_DIR = os.path.abspath(os.path.join(SOURCE_DIR, ".."))
MODULES_DIR = os.path.dirname(MOD_DIR)
GAME_DIR = os.path.dirname(MODULES_DIR)
COMMON_RES_DIR = os.path.join(GAME_DIR, "CommonRes")

SAFE_NATIVE_SHADERS = {
    "diffuse_shader",
    "agent_shader",
    "iron_shader",
    "simple_shader",
    "simple_shader_no_fog",
    "flora_shader",
    "flora_shader_no_shadow",
    "water_shader",
    "water_shader_high",
    "specular_shader_skin_bump_high",
    "standart_noskin_nobump_nospec",
    "standart_noskin_bump_nospec",
    "standart_noskin_nobump_spec",
    "standart_noskin_bump_spec",
    "dot3",
    "dot3_alpha",
    "bumpmap_interior",
    "bumpmap_interior_new",
    "bumpmap_interior_new_spec",
    "envmap_shader",
    "specular_shader_noskin_bump_high",
    "specular_shader_noskin_bump_high_Instanced",
    "font_uniform_shader",
    "faceshader",
}


def find_tp_dir(explicit_dir=None):
    if explicit_dir:
        if os.path.isdir(explicit_dir):
            return explicit_dir
        raise FileNotFoundError("指定的 Tainted Paths 目录不存在: %s" % explicit_dir)

    candidates = [
        MODULES_DIR,
        "/agent_data/GOG Games/Mount Blade Warband/game/Modules",
        "/home/wxm/GOG Games/Mount Blade Warband/game/Modules",
    ]
    for base in candidates:
        if not os.path.isdir(base):
            continue
        for entry in sorted(os.listdir(base)):
            full = os.path.join(base, entry)
            if os.path.isdir(full) and "tainted" in entry.lower():
                if os.path.exists(os.path.join(full, "SceneObj", "scn_public_bath.sco")):
                    return full
    return None


def parse_tp_scenes_txt(tp_dir, target_scene="scn_public_bath"):
    path = os.path.join(tp_dir, "scenes.txt")
    if not os.path.exists(path):
        raise FileNotFoundError("缺少 %s" % path)
    with open(path, "r", encoding="latin1") as f:
        lines = [line.strip() for line in f if line.strip()]

    for i, line in enumerate(lines):
        if line.startswith(target_scene + " "):
            parts = line.split()
            # scn_id name flags mesh body min_x min_y max_x max_y water_level terrain_code
            scn_id = parts[0]
            name = parts[1]
            flags = int(parts[2])
            mesh_name = parts[3]
            body_name = parts[4]
            min_x, min_y = float(parts[5]), float(parts[6])
            max_x, max_y = float(parts[7]), float(parts[8])
            water_level = float(parts[9])
            terrain_code = parts[10]
            # Next 3 non-empty lines: passages, chest_troops, outer_terrain
            outer_terrain = "0"
            if i + 3 < len(lines):
                outer_terrain = lines[i + 3].strip()
            return {
                "scn_id": scn_id,
                "name": name,
                "flags": flags,
                "mesh_name": mesh_name,
                "body_name": body_name,
                "min_pos": (min_x, min_y),
                "max_pos": (max_x, max_y),
                "water_level": water_level,
                "terrain_code": terrain_code,
                "outer_terrain": outer_terrain,
            }
    raise ValueError("在 %s 中未找到 %s" % (path, target_scene))


def parse_tp_scene_props_txt(tp_dir):
    path = os.path.join(tp_dir, "scene_props.txt")
    if not os.path.exists(path):
        raise FileNotFoundError("缺少 %s" % path)
    props = {}
    with open(path, "r", encoding="latin1") as f:
        for line in f:
            s = line.strip()
            if s.startswith("spr_"):
                parts = s.split()
                if len(parts) >= 5:
                    # spr_<name> <flags> <hit_points> <mesh> <body_name> <num_triggers>
                    spr_id = parts[0]
                    raw_name = spr_id[4:]
                    flags = int(parts[1])
                    mesh_name = parts[3]
                    body_name = parts[4]
                    props[raw_name] = {
                        "id": raw_name,
                        "flags": flags,
                        "mesh": mesh_name,
                        "body": body_name,
                    }
    return props


def _try_parse_sco_objects(data, start_pos, version, num_objects, header_ints):
    pos = start_pos
    props_found = {}
    entry_points = []
    parsed = 0
    hdr_bytes = 4 * header_ints

    for _ in range(num_objects):
        if pos + hdr_bytes + 48 + 4 > len(data):
            return None
        hdr = struct.unpack_from("<%di" % header_ints, data, pos)
        pos += hdr_bytes
        obj_type = hdr[0]
        sub_kind = hdr[1]
        if obj_type < 0 or obj_type > 10:
            return None

        mat = struct.unpack_from("<12f", data, pos)
        pos += 48
        ox, oy, oz = mat[9], mat[10], mat[11]

        name_len, = struct.unpack_from("<i", data, pos)
        pos += 4
        if name_len < 0 or name_len > 256 or pos + name_len + 8 > len(data):
            return None
        raw_name = data[pos : pos + name_len]
        if name_len > 0 and not all(32 <= b < 127 for b in raw_name):
            return None
        name = raw_name.decode("ascii", errors="ignore")
        pos += name_len

        pos += 8  # var1, var2
        if version >= 2:
            if pos + 12 > len(data):
                return None
            pos += 12  # scale (3 floats)

        parsed += 1
        if obj_type == 0 and name:
            props_found[name] = props_found.get(name, 0) + 1
        elif obj_type == 1:
            entry_points.append((sub_kind, round(ox, 2), round(oy, 2), round(oz, 2)))

    if parsed != num_objects:
        return None
    entry_points.sort(key=lambda x: x[0])
    return props_found, entry_points


def parse_sco_file(sco_path, known_tp_props=None):
    """Parse Warband binary .sco file (v1-v4) with automatic header detection and string fallback."""
    with open(sco_path, "rb") as f:
        data = f.read()

    if len(data) < 16:
        return {}, []

    magic, = struct.unpack_from("<i", data, 0)
    if magic == -4:
        version, num_objects = struct.unpack_from("<ii", data, 4)
        start_pos = 12
    else:
        version = 0
        num_objects = magic
        start_pos = 4

    # Try standard Warband layouts: 3-int (meta_type, sub_kind, unused) then 2-int
    for header_ints in (3, 2):
        res = _try_parse_sco_objects(data, start_pos, version, num_objects, header_ints)
        if res is not None:
            return res

    # Fallback: scan length-prefixed ASCII strings against Tainted Paths scene_props.txt
    props_found = {}
    if known_tp_props:
        i = 0
        n = len(data)
        while i + 6 < n:
            slen, = struct.unpack_from("<I", data, i)
            if 2 <= slen <= 80 and i + 4 + slen <= n:
                raw = data[i + 4 : i + 4 + slen]
                if all(32 <= b < 127 for b in raw):
                    s = raw.decode("ascii")
                    if s in known_tp_props:
                        props_found[s] = props_found.get(s, 0) + 1
                        i += 4 + slen
                        continue
            i += 1
    return props_found, []

def collect_existing_meio_prop_ids():
    existing = set()
    prop_files = [
        "module_scene_props.py",
        "onr_scene_props.py",
        "douran_scene_props.py",
        "osp_scene_props.py",
        "opensource_scene_props.py",
        "module_scene_props_shogunrp.py",
    ]
    pat = re.compile(r'^\s*\(\s*"([^"]+)"\s*,', re.MULTILINE)
    for fn in prop_files:
        p = os.path.join(SOURCE_DIR, fn)
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8", errors="ignore") as f:
                for m in pat.finditer(f.read()):
                    existing.add(m.group(1))
    return existing


def scan_brf_names(brf_dir):
    """Fast scan of BRF files for length-prefixed ASCII resource names."""
    name_to_brfs = {}
    if not os.path.isdir(brf_dir):
        return name_to_brfs
    for fn in sorted(os.listdir(brf_dir)):
        if not fn.lower().endswith(".brf"):
            continue
        p = os.path.join(brf_dir, fn)
        try:
            with open(p, "rb") as f:
                buf = f.read()
        except OSError:
            continue
        # Extract all length-prefixed ASCII tokens (3..80 chars)
        # Warband BRF stores strings as <uint32 len><ascii bytes>
        i = 0
        n = len(buf)
        seen_in_file = set()
        while i + 7 < n:
            slen, = struct.unpack_from("<I", buf, i)
            if 2 <= slen <= 80 and i + 4 + slen <= n:
                raw = buf[i + 4 : i + 4 + slen]
                if all(32 <= b < 127 for b in raw):
                    s = raw.decode("ascii")
                    if s not in seen_in_file:
                        seen_in_file.add(s)
                        name_to_brfs.setdefault(s, []).append(fn)
                    i += 4 + slen
                    continue
            i += 1
    return name_to_brfs


def sanitize_brf_shaders_inplace(brf_path):
    """Replace Windows-only shaders (cwe_*, custom non-native shaders) with Linux-safe diffuse_shader."""
    with open(brf_path, "rb") as f:
        buf = bytearray(f.read())

    # Replace known Windows-only shader names with equal-or-shorter length-prefixed strings
    # Note: Warband BRF strings are length-prefixed, so we rebuild only if we find cwe_ shaders.
    replacements = 0
    bad_patterns = [
        b"cwe_shaders",
        b"cwe_shader",
        b"cwe_bump",
        b"cwe_env",
        b"cwe_",
    ]
    pos = 0
    out = bytearray()
    n = len(buf)
    while pos < n:
        if pos + 4 <= n:
            slen, = struct.unpack_from("<I", buf, pos)
            if 4 <= slen <= 64 and pos + 4 + slen <= n:
                raw = bytes(buf[pos + 4 : pos + 4 + slen])
                low = raw.lower()
                if any(low.startswith(bp) for bp in bad_patterns) and all(32 <= b < 127 for b in raw):
                    new_shader = b"diffuse_shader"
                    out.extend(struct.pack("<I", len(new_shader)))
                    out.extend(new_shader)
                    pos += 4 + slen
                    replacements += 1
                    continue
        out.append(buf[pos])
        pos += 1

    if replacements > 0:
        with open(brf_path, "wb") as f:
            f.write(out)
    return replacements


def update_marked_block(file_path, start_marker, end_marker, new_block):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        re.DOTALL,
    )
    if not pattern.search(text):
        raise ValueError("在 %s 中未找到标记 %s .. %s" % (file_path, start_marker, end_marker))
    replacement = start_marker + "\n" + new_block.rstrip() + "\n" + end_marker
    updated = pattern.sub(lambda _m: replacement, text, count=1)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(updated)


def ensure_module_ini_resource(mod_dir, brf_stem):
    ini_path = os.path.join(mod_dir, "module.ini")
    if not os.path.exists(ini_path):
        return False
    with open(ini_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    line = "load_mod_resource = %s" % brf_stem
    if re.search(r"^\s*load_mod_resource\s*=\s*" + re.escape(brf_stem) + r"\s*$", text, re.MULTILINE):
        return False
    with open(ini_path, "a", encoding="utf-8") as f:
        if not text.endswith("\n"):
            f.write("\n")
        f.write("# MEIO 1493 S7 Public Bathhouse (Tainted Paths)\n")
        f.write(line + "\n")
    return True


def main():
    parser = argparse.ArgumentParser(description="MEIO 1493 S7: 自动从 Tainted Paths 提取浴场场景与道具资产")
    parser.add_argument("--tp-dir", default=None, help="Tainted Paths 模组目录路径（留空则自动扫描 Modules/）")
    parser.add_argument("--dry-run", action="store_true", help="仅解析与报告，不写入任何文件")
    args = parser.parse_args()

    tp_dir = find_tp_dir(args.tp_dir)
    if not tp_dir:
        print("[ERROR] 未在 Modules 目录下自动找到 Tainted Paths 模组。请使用 --tp-dir 指定路径。")
        sys.exit(1)

    print("=== [S7 Bathhouse Importer] 检测到 Tainted Paths: %s ===" % tp_dir)

    # 1. Parse scenes.txt
    scn_info = parse_tp_scenes_txt(tp_dir, "scn_public_bath")
    print("[1/5] scenes.txt -> scn_public_bath: flags=%d, mesh=%s, body=%s, water=%.2f, terrain=%s" % (
        scn_info["flags"], scn_info["mesh_name"], scn_info["body_name"],
        scn_info["water_level"], scn_info["terrain_code"]
    ))

    # 2. Parse scene_props.txt & scn_public_bath.sco
    tp_props_map = parse_tp_scene_props_txt(tp_dir)
    sco_src = os.path.join(tp_dir, "SceneObj", "scn_public_bath.sco")
    props_in_sco, entry_points = parse_sco_file(sco_src, known_tp_props=tp_props_map)
    print("[2/5] scn_public_bath.sco -> 共 %d 种道具 (%d 个实例), %d 个入口点:" % (
        len(props_in_sco), sum(props_in_sco.values()), len(entry_points)
    ))
    for ep_id, ox, oy, oz in entry_points:
        print("      EP %2d: (%.2f, %.2f, %.2f)" % (ep_id, ox, oy, oz))

    # 3. Compare props against Meio1493 existing scene_props (always keep 4 known S7 props as floor)
    existing_meio_props = collect_existing_meio_prop_ids()
    required_floor = {"0_3_h_2", "5_stand_cloth", "5_grate", "5_mill_flour_sack_desk_a"}
    candidate_props = set(props_in_sco.keys()) | required_floor
    missing_prop_names = sorted([p for p in candidate_props if p not in existing_meio_props])
    print("[3/5] 缺失需补齐的自定义道具 (%d 个): %s" % (len(missing_prop_names), ", ".join(missing_prop_names)))

    needed_meshes = set()
    if scn_info["mesh_name"] not in ("0", "none"):
        needed_meshes.add(scn_info["mesh_name"])
    if scn_info["body_name"] not in ("0", "none"):
        needed_meshes.add(scn_info["body_name"])

    prop_entries = []
    for pname in missing_prop_names:
        info = tp_props_map.get(pname)
        if info:
            prop_entries.append((pname, info["flags"], info["mesh"], info["body"]))
            if info["mesh"] not in ("0", "none"):
                needed_meshes.add(info["mesh"])
            if info["body"] not in ("0", "none"):
                needed_meshes.add(info["body"])
        else:
            print("      [WARN] scene_props.txt 中未找到 spr_%s，保留原生占位" % pname)
            prop_entries.append((pname, 0, "village_house_a", "bo_village_house_a"))

    # 4. Locate non-Native BRFs in Tainted Paths
    meio_res_names = scan_brf_names(os.path.join(MOD_DIR, "Resource"))
    common_res_names = scan_brf_names(COMMON_RES_DIR)
    tp_res_names = scan_brf_names(os.path.join(tp_dir, "Resource"))

    brfs_to_copy = set()
    for mname in sorted(needed_meshes):
        if mname in meio_res_names or mname in common_res_names:
            print("      [OK] 网格/碰撞体已存在于 Meio1493/CommonRes: %s" % mname)
        elif mname in tp_res_names:
            brf_list = tp_res_names[mname]
            print("      [IMPORT] %s <- Tainted Paths/Resource/%s" % (mname, ", ".join(brf_list)))
            brfs_to_copy.update(brf_list)
        else:
            print("      [WARN] 未在 BRF 中定位到 %s（可能为内建引擎资源或需手工核查）" % mname)

    if args.dry_run:
        print("[DRY-RUN] 仅检查完毕，未修改任何文件。")
        return

    # 5. Copy .sco, BRFs (with Linux shader sanitization), and update Python modules
    os.makedirs(os.path.join(MOD_DIR, "SceneObj"), exist_ok=True)
    sco_dst = os.path.join(MOD_DIR, "SceneObj", "scn_public_bath.sco")
    shutil.copy2(sco_src, sco_dst)
    print("[4/5] 已复制场景文件 -> %s" % sco_dst)

    os.makedirs(os.path.join(MOD_DIR, "Resource"), exist_ok=True)
    os.makedirs(os.path.join(MOD_DIR, "Textures"), exist_ok=True)
    tp_tex_dir = os.path.join(tp_dir, "Textures")
    copied_tex = 0
    for brf_fn in sorted(brfs_to_copy):
        src_brf = os.path.join(tp_dir, "Resource", brf_fn)
        dst_stem = "tp_bath_" + os.path.splitext(brf_fn)[0]
        dst_brf = os.path.join(MOD_DIR, "Resource", dst_stem + ".brf")
        shutil.copy2(src_brf, dst_brf)
        downgraded = sanitize_brf_shaders_inplace(dst_brf)
        added_ini = ensure_module_ini_resource(MOD_DIR, dst_stem)
        print("      BRF: %s -> %s (降级 %d 处 Windows 着色器, module.ini %s)" % (
            brf_fn, dst_stem + ".brf", downgraded, "已追加" if added_ini else "已存在"
        ))
        # Copy any referenced .dds textures found in this BRF
        if os.path.isdir(tp_tex_dir):
            with open(dst_brf, "rb") as f:
                raw_brf = f.read()
            for tex_match in re.findall(rb"[A-Za-z0-9_.\-]+\.dds", raw_brf, re.IGNORECASE):
                tex_name = tex_match.decode("ascii", errors="ignore")
                src_tex = os.path.join(tp_tex_dir, tex_name)
                if not os.path.exists(src_tex):
                    # Case-insensitive fallback on Linux
                    for cand in os.listdir(tp_tex_dir):
                        if cand.lower() == tex_name.lower():
                            src_tex = os.path.join(tp_tex_dir, cand)
                            tex_name = cand
                            break
                if os.path.exists(src_tex):
                    dst_tex = os.path.join(MOD_DIR, "Textures", tex_name)
                    if not os.path.exists(dst_tex):
                        shutil.copy2(src_tex, dst_tex)
                        copied_tex += 1
    if copied_tex:
        print("      已同步 %d 张配套 DDS 贴图到 Textures/" % copied_tex)

    # Update tp_bath_scenes.py
    scene_block = (
        "tp_bath_scenes = [\n"
        "    (\n"
        '        "public_bath",\n'
        "        %d,\n"
        '        "%s",\n'
        '        "%s",\n'
        "        (%r, %r),\n"
        "        (%r, %r),\n"
        "        %r,\n"
        '        "%s",\n'
        "        [],\n"
        "        [],\n"
        '        "%s",\n'
        "    ),\n"
        "]"
    ) % (
        scn_info["flags"],
        scn_info["mesh_name"],
        scn_info["body_name"],
        scn_info["min_pos"][0],
        scn_info["min_pos"][1],
        scn_info["max_pos"][0],
        scn_info["max_pos"][1],
        scn_info["water_level"],
        scn_info["terrain_code"],
        scn_info["outer_terrain"],
    )
    update_marked_block(
        os.path.join(SOURCE_DIR, "tp_bath_scenes.py"),
        "# TP_BATH_SCENE_START",
        "# TP_BATH_SCENE_END",
        scene_block,
    )

    # Update tp_bath_scene_props.py
    prop_lines = ["tp_bath_scene_props = ["]
    for pname, pflags, pmesh, pbody in prop_entries:
        prop_lines.append('    ("%s", %d, "%s", "%s", []),' % (pname, pflags, pmesh, pbody))
    prop_lines.append("]")
    update_marked_block(
        os.path.join(SOURCE_DIR, "tp_bath_scene_props.py"),
        "# TP_BATH_PROP_START",
        "# TP_BATH_PROP_END",
        "\n".join(prop_lines),
    )

    print("[5/5] 已自动回填 tp_bath_scenes.py 与 tp_bath_scene_props.py！")
    print("=== 完成！请接着执行编译与红线校验 ===")
    print("python2 compile.py && cp languages/cns/*.csv ../languages/cns/ && python3 tools/guard_adult_system.py")


if __name__ == "__main__":
    main()
