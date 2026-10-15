#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/fix_linux_faces_brf.py
消除男脸轻微泛光与女脸“歌舞伎式发白光”，同时保留男脸去白斑与女脸中轴线对称修复。
1. 切换脸部材质为 agent_shader (原生支持 INPUT_TEX_GAMMA 伽马线性化，不走 vs_face 切线空间，不输出泛光 Alpha)
2. 补齐 meshes_face_gen2.brf、early_load.brf、gk_gekokujo_faces.brf 等中脸部贴图缺失的 0x80 sRGB 伽马标志位 (0x00099080)
3. 在保持 female_head_diaochan 中轴线法线 nx = 0 对称修复的同时，将头模顶点色由 0xFFFFFFFF 校准为自然暖肤色 0xFFE2DAD4
"""
import os
import sys
import math
import struct
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
MOD_DIR = os.path.abspath(os.path.join(SOURCE_DIR, ".."))
RES_DIR = os.path.join(MOD_DIR, "Resource")

PRIORITY_BRFS = [
    "materials_face_gen.brf",
    "early_load.brf",
    "meshes_face_gen2.brf",
    "gk_gekokujo_faces.brf",
    "gk_new_faces_n_things.brf",
    "woman.brf",
    "man.brf",
    "armours.brf",
    "core_materials.brf",
    "misc.brf",
]

FACE_MAT_PREFIXES = (
    "face_0",
    "manface_",
    "womanface_",
    "gekokujo_manface_",
    "gekokujo_womanface_",
    "eastman_",
    "woeastman_",
    "womanfacenew",
    "manfacenew",
    "player_woman_face_",
    "woman_face_",
)

FACE_TEX_PREFIXES = FACE_MAT_PREFIXES + ("female_b",)


def _pack_str(s):
    b = s.encode("latin1")
    return struct.pack("<I", len(b)) + b


def _read_str(buf, pos):
    if pos + 4 > len(buf):
        return None, pos
    slen, = struct.unpack_from("<I", buf, pos)
    if slen > 256 or pos + 4 + slen > len(buf):
        return None, pos
    return bytes(buf[pos + 4 : pos + 4 + slen]).decode("latin1"), pos + 4 + slen


def _is_face_material(mat_name, shader_name):
    ml = mat_name.lower()
    sl = shader_name.lower()
    return sl.startswith("faceshader") or ml == "female_b" or ml.startswith(FACE_MAT_PREFIXES)


def _is_face_diffuse_texture(tex_name):
    tl = tex_name.lower()
    if "normal" in tl or "_nm" in tl or "_n." in tl or "_sp" in tl or "spec" in tl:
        return False
    return tl.startswith(FACE_TEX_PREFIXES)


def _repair_diaochan_mesh(mname, flags, mat, gv, positions, rigs, morphs, verts, faces):
    if mname == "female_head_diaochan" and any(p[0] < -0.001 for p in positions):
        faces = [
            (a, b, c)
            for a, b, c in faces
            if (positions[verts[a][0]][0] + positions[verts[b][0]][0] + positions[verts[c][0]][0]) / 3.0 >= -0.0005
        ]

    def compute_smooth_pos_normals(pos_list):
        accum = [[0.0, 0.0, 0.0] for _ in range(len(pos_list))]
        for a, b, c in faces:
            ia, ib, ic = verts[a][0], verts[b][0], verts[c][0]
            if ia == ib or ib == ic or ic == ia:
                continue
            pa, pb, pc = pos_list[ia], pos_list[ib], pos_list[ic]
            ux, uz, uy = pb[0] - pa[0], pb[1] - pa[1], pb[2] - pa[2]
            vx, vz, vy = pc[0] - pa[0], pc[1] - pa[1], pc[2] - pa[2]
            fnx, fnz, fny = uz * vy - uy * vz, uy * vx - ux * vy, ux * vz - uz * vx
            for idx in (ia, ib, ic):
                accum[idx][0] += fnx
                accum[idx][1] += fnz
                accum[idx][2] += fny
        res = []
        for pidx, (nx, nz, ny) in enumerate(accum):
            if abs(pos_list[pidx][0]) <= 0.005:
                nx = 0.0
            l = math.sqrt(nx * nx + nz * nz + ny * ny)
            res.append((nx / l, nz / l, ny / l) if l > 1e-8 else (0.0, -0.9487, -0.3162))
        return res

    positions = [(0.0 if abs(px) <= 0.001 else px, pz, py) for px, pz, py in positions]
    base_smooth = compute_smooth_pos_normals(positions)

    repair_vis = set()
    centerline_vis = set()
    for vi, v in enumerate(verts):
        pidx = v[0]
        if abs(positions[pidx][0]) <= 0.005:
            centerline_vis.add(vi)
        gn = base_smooth[pidx]
        dot = max(-1.0, min(1.0, v[2] * gn[0] + v[3] * gn[1] + v[4] * gn[2]))
        if math.degrees(math.acos(dot)) > 20.0 or pidx == 0:
            repair_vis.add(vi)

    # 自然暖肤色顶点色 (0xFFE2DAD4: R=226, G=218, B=212)，压制苍白底图过曝
    warm_col = struct.unpack("<i", struct.pack("<I", 0xFFE2DAD4))[0]

    new_verts = []
    for vi, v in enumerate(verts):
        pidx, col, nx, nz, ny = v[0], v[1], v[2], v[3], v[4]
        u, tv = v[-2], v[-1]
        if vi in repair_vis:
            nx, nz, ny = base_smooth[pidx]
        if vi in centerline_vis:
            nx = 0.0
            l = math.sqrt(nz * nz + ny * ny)
            nz, ny = (nz / l, ny / l) if l > 1e-8 else (0.0, 1.0)
        new_verts.append((pidx, warm_col, nx, nz, ny, u, tv))

    new_morphs = []
    for mtime, mpos, mnorm in morphs:
        mpos_fixed = [
            (0.0 if (abs(positions[pidx][0]) <= 0.001 or abs(px) <= 0.001) else px, pz, py)
            for pidx, (px, pz, py) in enumerate(mpos)
        ]
        msmooth = compute_smooth_pos_normals(mpos_fixed)
        mnorm_fixed = []
        for vi, (nx, nz, ny) in enumerate(mnorm):
            pidx = new_verts[vi][0]
            if vi in repair_vis and pidx < len(msmooth):
                nx, nz, ny = msmooth[pidx]
            if vi in centerline_vis or (pidx < len(mpos_fixed) and abs(mpos_fixed[pidx][0]) <= 0.005):
                nx = 0.0
                l = math.sqrt(nz * nz + ny * ny)
                nz, ny = (nz / l, ny / l) if l > 1e-8 else (0.0, 1.0)
            mnorm_fixed.append((nx, nz, ny))
        new_morphs.append((mtime, mpos_fixed, mnorm_fixed))

    return flags & ~0x00010000, mat, 2, positions, rigs, new_morphs, new_verts, faces


def patch_brf_file(brf_path, target_shader="agent_shader"):
    bak2 = brf_path + ".bak_linux_face2"
    bak1 = brf_path + ".bak_linux_face"
    src_path = bak2 if os.path.exists(bak2) else (bak1 if os.path.exists(bak1) else brf_path)
    with open(src_path, "rb") as f:
        raw = f.read()

    out = bytearray()
    pos = 0
    n = len(raw)
    glob_version = 1
    patched_tex = 0
    patched_mats = 0
    patched_meshes = 0

    is_diaochan_file = brf_path.endswith("meshes_face_gen2.brf")

    while pos < n:
        tok_start = pos
        tok, pos = _read_str(raw, pos)
        if tok is None:
            out.extend(raw[tok_start:])
            break
        if tok == "end":
            out.extend(_pack_str("end"))
            out.extend(raw[pos:])
            break
        if tok == "rfver ":
            out.extend(_pack_str("rfver "))
            glob_version, = struct.unpack_from("<I", raw, pos)
            out.extend(raw[pos : pos + 4])
            pos += 4
            continue
        if pos + 4 > n:
            out.extend(raw[tok_start:])
            break

        cnt, = struct.unpack_from("<I", raw, pos)
        pos += 4

        if tok == "texture":
            out.extend(_pack_str("texture"))
            out.extend(struct.pack("<I", cnt))
            for _ in range(cnt):
                tname, pos = _read_str(raw, pos)
                tflags, = struct.unpack_from("<I", raw, pos)
                pos += 4
                if _is_face_diffuse_texture(tname) and (tflags & 0x80) == 0:
                    tflags = 0x00099080
                    patched_tex += 1
                out.extend(_pack_str(tname))
                out.extend(struct.pack("<I", tflags))
        elif tok == "shader":
            out.extend(_pack_str("shader"))
            out.extend(struct.pack("<I", cnt))
            for _ in range(cnt):
                sname, pos = _read_str(raw, pos)
                fl_req = raw[pos : pos + 8]
                pos += 8
                tech, pos = _read_str(raw, pos)
                k, = struct.unpack_from("<I", raw, pos)
                pos += 4
                out.extend(_pack_str(sname))
                out.extend(fl_req)
                out.extend(_pack_str(tech))
                out.extend(struct.pack("<I", k))
                if k:
                    fb, pos = _read_str(raw, pos)
                    out.extend(_pack_str(fb))
                opt_cnt, = struct.unpack_from("<I", raw, pos)
                pos += 4
                out.extend(struct.pack("<I", opt_cnt))
                out.extend(raw[pos : pos + opt_cnt * 16])
                pos += opt_cnt * 16
        elif tok == "material":
            out.extend(_pack_str("material"))
            out.extend(struct.pack("<I", cnt))
            for _ in range(cnt):
                mat_name, pos = _read_str(raw, pos)
                flags, = struct.unpack_from("<I", raw, pos)
                pos += 4
                shader_name, pos = _read_str(raw, pos)
                diff1, pos = _read_str(raw, pos)
                diff2, pos = _read_str(raw, pos)
                bump, pos = _read_str(raw, pos)
                env, pos = _read_str(raw, pos)
                spec_tex, pos = _read_str(raw, pos)
                floats_bytes = raw[pos : pos + 16]
                pos += 16

                if _is_face_material(mat_name, shader_name):
                    shader_name = target_shader
                    flags = flags & 0x00040000
                    if mat_name == "face_01o" or diff1 == "face_01o":
                        diff1 = "face_01"
                    diff2 = "none"
                    bump = "none"
                    env = "none"
                    spec_tex = "none"
                    floats_bytes = struct.pack("<4f", 1.0, 0.0, 0.0, 0.0)
                    patched_mats += 1

                out.extend(_pack_str(mat_name))
                out.extend(struct.pack("<I", flags))
                out.extend(_pack_str(shader_name))
                out.extend(_pack_str(diff1))
                out.extend(_pack_str(diff2))
                out.extend(_pack_str(bump))
                out.extend(_pack_str(env))
                out.extend(_pack_str(spec_tex))
                out.extend(floats_bytes)
        elif tok == "mesh":
            if not is_diaochan_file:
                # 非 diaochan 网格文件无需解包重构几万个网格顶点，保持二进制原样安全快速复制
                out.extend(raw[tok_start:])
                break

            out.extend(_pack_str("mesh"))
            out.extend(struct.pack("<I", cnt))
            for _ in range(cnt):
                mname, pos = _read_str(raw, pos)
                flags, = struct.unpack_from("<I", raw, pos)
                pos += 4
                mat, pos = _read_str(raw, pos)
                gv = glob_version if glob_version == 0 else (1 if (flags & (1 << 16)) else 2)

                num_verts, = struct.unpack_from("<I", raw, pos)
                pos += 4
                positions = [struct.unpack_from("<3f", raw, pos + i * 12) for i in range(num_verts)]
                pos += num_verts * 12

                rig_cnt, = struct.unpack_from("<I", raw, pos)
                pos += 4
                rigs = []
                for _ in range(rig_cnt):
                    bidx, pc = struct.unpack_from("<iI", raw, pos)
                    pos += 8
                    rigs.append((bidx, pc, raw[pos : pos + pc * 8]))
                    pos += pc * 8

                morph_cnt, = struct.unpack_from("<i", raw, pos)
                pos += 4
                morphs = []
                for _ in range(morph_cnt):
                    mtime, mpc = struct.unpack_from("<iI", raw, pos)
                    pos += 8
                    mpos = [struct.unpack_from("<3f", raw, pos + i * 12) for i in range(mpc)]
                    pos += mpc * 12
                    mnc, = struct.unpack_from("<I", raw, pos)
                    pos += 4
                    mnorm = [struct.unpack_from("<3f", raw, pos + i * 12) for i in range(mnc)]
                    pos += mnc * 12
                    morphs.append((mtime, mpos, mnorm))

                vert_cnt, = struct.unpack_from("<I", raw, pos)
                pos += 4
                vstride = 36 if gv == 0 else (41 if gv == 1 else 28)
                verts = []
                for i in range(vert_cnt):
                    voff = pos + i * vstride
                    if gv == 2:
                        verts.append(struct.unpack_from("<2i5f", raw, voff))
                    elif gv == 1:
                        verts.append(struct.unpack_from("<2i6fB2f", raw, voff))
                    else:
                        verts.append(struct.unpack_from("<2i7f", raw, voff))
                pos += vert_cnt * vstride

                face_cnt, = struct.unpack_from("<I", raw, pos)
                pos += 4
                faces = [struct.unpack_from("<3i", raw, pos + i * 12) for i in range(face_cnt)]
                pos += face_cnt * 12

                if mname in ("female_head_diaochan", "whole_head_diaochan"):
                    flags, mat, gv, positions, rigs, morphs, verts, faces = _repair_diaochan_mesh(
                        mname, flags, mat, gv, positions, rigs, morphs, verts, faces
                    )
                    patched_meshes += 1

                out.extend(_pack_str(mname))
                out.extend(struct.pack("<I", flags))
                out.extend(_pack_str(mat))
                out.extend(struct.pack("<I", len(positions)))
                for px, pz, py in positions:
                    out.extend(struct.pack("<3f", px, pz, py))
                out.extend(struct.pack("<I", len(rigs)))
                for bidx, pc, raw_pairs in rigs:
                    out.extend(struct.pack("<iI", bidx, pc))
                    out.extend(raw_pairs)
                out.extend(struct.pack("<i", len(morphs)))
                for mtime, mpos, mnorm in morphs:
                    out.extend(struct.pack("<iI", mtime, len(mpos)))
                    for px, pz, py in mpos:
                        out.extend(struct.pack("<3f", px, pz, py))
                    out.extend(struct.pack("<I", len(mnorm)))
                    for nx, nz, ny in mnorm:
                        out.extend(struct.pack("<3f", nx, nz, ny))
                out.extend(struct.pack("<I", len(verts)))
                for v in verts:
                    if gv == 2:
                        out.extend(struct.pack("<2i5f", v[0], v[1], v[2], v[3], v[4], v[-2], v[-1]))
                    elif gv == 1:
                        out.extend(struct.pack("<2i6fB2f", *v))
                    else:
                        out.extend(struct.pack("<2i7f", *v))
                out.extend(struct.pack("<I", len(faces)))
                for fa, fb, fc in faces:
                    out.extend(struct.pack("<3i", fa, fb, fc))
        else:
            out.extend(raw[tok_start:])
            break

    if patched_tex > 0 or patched_mats > 0 or patched_meshes > 0:
        if not os.path.exists(bak2):
            shutil.copy2(brf_path, bak2)
        with open(brf_path, "wb") as f:
            f.write(out)

    return patched_tex, patched_mats, patched_meshes


def main():
    all_brfs = set(f for f in os.listdir(RES_DIR) if f.lower().endswith(".brf"))
    for pf in PRIORITY_BRFS:
        if os.path.isfile(os.path.join(RES_DIR, pf)):
            all_brfs.add(pf)
    ordered_brfs = [f for f in PRIORITY_BRFS if f in all_brfs] + sorted(
        f for f in all_brfs if f not in PRIORITY_BRFS
    )
    for fname in ordered_brfs:
        fpath = os.path.join(RES_DIR, fname)
        if os.path.isfile(fpath):
            pt, pm, pmesh = patch_brf_file(fpath)
            if pt > 0 or pm > 0 or pmesh > 0:
                print(
                    f"[OK] {fname:26s}: 补齐贴图 sRGB 标志 {pt:2d} 处, 切换 agent_shader {pm:3d} 处, 修复头模 {pmesh:2d} 处"
                )


if __name__ == "__main__":
    main()
