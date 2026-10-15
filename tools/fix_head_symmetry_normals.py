#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/fix_head_symmetry_normals.py

解决骑砍 Linux/OpenGL 下男女脸部中缝阴阳线与细微裂纹的几何层根因：
1. 物理机理：
   骑砍引擎半头模型 (如 male_head, female_head_diaochan) 仅存储右半边，
   运行时通过 x -> -x, nx -> -nx 镜像渲染左半边。
   3D 建模导出半头时，中缝 (x ~ 0) 顶点法线被单侧面拉扯，nx 偏离高达 0.3~0.5。
   镜像后在中缝处形成夹角达 40° 的 V 形法线断层，导致光照一刀切阴阳脸。
   同时顶点位置 x 未严格焊在 0.0 (x = 0.0004 或 0.000084)，镜像后产生 0.8mm 发丝级中缝裂纹。
2. 几何根治：
   - 中缝顶点位置 x 归零 (0.0)，彻底焊死左右镜像裂纹。
   - 中缝顶点法线 nx 强制置 0.0，并在 YZ 平面重新归一化 (0, ny', nz')，实现真正的镜面对称法线平滑。
   - 对具有切线 (flags 包含 0x10000 / gv=1) 的模型同步执行 Gram-Schmidt 正交化更新切线。
   - 遍历所有 28 帧 morph 变形帧，同步将中缝顶点位置 x 归零并重算单位法线 (0, ny', nz')。
   - 原地修改 4 字节 float，不改变 BRF 字节长度与数据偏移，100% 保持文件结构完整性。

用法：
  python3 tools/fix_head_symmetry_normals.py          # 执行几何修复 (自动备份 *.brf.bak_nx)
  python3 tools/fix_head_symmetry_normals.py --dry-run # 仅分析输出，不修改文件
  python3 tools/fix_head_symmetry_normals.py --revert  # 从 *.brf.bak_nx 还原
"""

import os
import sys
import struct
import math
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
RES_DIR = os.path.abspath(os.path.join(SOURCE_DIR, "..", "Resource"))

TARGET_SPECS = [
    {
        "file": "man.brf",
        "meshes": ["male_head", "male_head.lod1", "male_head.lod2", "male_head.lod3"],
        "is_midline_pos": lambda x, y, z: abs(x) < 0.002,
    },
    {
        "file": "meshes_face_gen2.brf",
        "meshes": ["female_head_diaochan"],
        # 包含 vert 0 (-0.004393) 及 59 个 seam 顶点 (1.6e-5, 8.4e-5)
        "is_midline_pos": lambda x, y, z: abs(x) < 0.0002 or abs(x - (-0.00439313)) < 1e-4,
    },
]


def normalize_yz(f1, f2):
    length = math.sqrt(f1 * f1 + f2 * f2)
    if length > 1e-7:
        return f1 / length, f2 / length
    return 0.0, 1.0


def orthogonalize_tangent(nx, nz, ny, tx, tz, ty):
    # Gram-Schmidt projection of T onto plane perpendicular to N
    dot = nx * tx + nz * tz + ny * ty
    tx_new = tx - dot * nx
    tz_new = tz - dot * nz
    ty_new = ty - dot * ny
    t_len = math.sqrt(tx_new * tx_new + tz_new * tz_new + ty_new * ty_new)
    if t_len > 1e-7:
        tx_new /= t_len
        tz_new /= t_len
        ty_new /= t_len
    return tx_new, tz_new, ty_new


def process_brf(brf_path, mesh_specs, dry_run=False):
    print(f"\n==================================================")
    print(f"正在处理: {os.path.basename(brf_path)}")
    print(f"==================================================")
    with open(brf_path, "rb") as f:
        data = bytearray(f.read())

    offset = 0
    glob_version = 0
    total_verts_fixed = 0
    total_morph_norms_fixed = 0

    def read_str():
        nonlocal offset
        if offset + 4 > len(data):
            return None
        slen, = struct.unpack_from("<I", data, offset)
        offset += 4
        if slen >= 256 or offset + slen > len(data):
            return None
        sbytes = data[offset : offset + slen]
        offset += slen
        try:
            return sbytes.decode("latin1")
        except:
            return sbytes.decode("utf-8", errors="ignore")

    def read_str_maybe(default="none"):
        nonlocal offset
        if offset + 4 > len(data):
            return default
        slen, = struct.unpack_from("<I", data, offset)
        if 0 < slen < 99 and offset + 4 + slen <= len(data):
            offset += 4
            sbytes = data[offset : offset + slen]
            offset += slen
            try:
                return sbytes.decode("latin1")
            except:
                return sbytes.decode("utf-8", errors="ignore")
        return default

    target_mesh_names = set()
    for spec in mesh_specs:
        target_mesh_names.update(spec["meshes"])

    while offset < len(data):
        tok = read_str()
        if not tok or tok in ("end", "skeleton", "skeleton_anim", "body"):
            break
        elif tok == "rfver ":
            glob_version, = struct.unpack_from("<i", data, offset)
            offset += 4
        elif tok == "texture":
            cnt, = struct.unpack_from("<I", data, offset)
            offset += 4
            for _ in range(cnt):
                read_str()
                offset += 4
        elif tok == "shader":
            cnt, = struct.unpack_from("<I", data, offset)
            offset += 4
            for _ in range(cnt):
                read_str()
                offset += 8
                read_str()
                k, = struct.unpack_from("<I", data, offset)
                offset += 4
                if k:
                    read_str()
                opt_cnt, = struct.unpack_from("<I", data, offset)
                offset += 4 + opt_cnt * 16
        elif tok == "material":
            cnt, = struct.unpack_from("<I", data, offset)
            offset += 4
            for _ in range(cnt):
                read_str()
                offset += 4
                for _ in range(5):
                    read_str()
                read_str_maybe()
                offset += 16
        elif tok == "mesh":
            cnt, = struct.unpack_from("<I", data, offset)
            offset += 4
            for _ in range(cnt):
                mname = read_str()
                flags, = struct.unpack_from("<I", data, offset)
                offset += 4
                mat = read_str()

                gv = glob_version
                if gv != 0:
                    gv = 1 if (flags & (1 << 16)) else 2

                num_verts_offset = offset
                num_verts, = struct.unpack_from("<I", data, offset)
                offset += 4
                pos_bytes_offset = offset
                positions = []
                for vi in range(num_verts):
                    x, z, y = struct.unpack_from("<3f", data, offset + vi * 12)
                    positions.append((x, y, z))
                offset += num_verts * 12

                # tmpRig
                rig_cnt, = struct.unpack_from("<I", data, offset)
                offset += 4
                for _ in range(rig_cnt):
                    offset += 4
                    pc, = struct.unpack_from("<I", data, offset)
                    offset += 4 + pc * 8

                morph_start_offset = offset
                morph_cnt, = struct.unpack_from("<i", data, offset)
                offset += 4
                morph_frames_info = []
                for mi in range(morph_cnt):
                    m_time, = struct.unpack_from("<i", data, offset)
                    offset += 4
                    mpc, = struct.unpack_from("<I", data, offset)
                    offset += 4
                    mpos_off = offset
                    offset += mpc * 12
                    mnc, = struct.unpack_from("<I", data, offset)
                    offset += 4
                    mnorm_off = offset
                    offset += mnc * 12
                    morph_frames_info.append({
                        "time": m_time,
                        "pos_cnt": mpc,
                        "pos_off": mpos_off,
                        "norm_cnt": mnc,
                        "norm_off": mnorm_off,
                    })

                vert_cnt_offset = offset
                vert_cnt, = struct.unpack_from("<I", data, offset)
                offset += 4
                vstride = 41 if gv == 1 else (28 if gv == 2 else 36)
                vert_bytes_offset = offset

                vert_pos_indices = []
                for vi in range(vert_cnt):
                    pidx, = struct.unpack_from("<i", data, vert_bytes_offset + vi * vstride)
                    vert_pos_indices.append(pidx)
                offset += vert_cnt * vstride

                face_cnt_offset = offset
                face_cnt, = struct.unpack_from("<I", data, offset)
                offset += 4
                offset += face_cnt * 12

                if mname in target_mesh_names:
                    spec = next(s for s in mesh_specs if mname in s["meshes"])
                    midline_indices = set(
                        vi for vi, (px, py, pz) in enumerate(positions)
                        if spec["is_midline_pos"](px, py, pz)
                    )
                    print(f"\n[Mesh: {mname}]")
                    print(f"  顶点总数: {num_verts}, Vert条目数: {vert_cnt}, 变形帧数: {morph_cnt}")
                    print(f"  识别中缝对称顶点数: {len(midline_indices)}")

                    # 1. 位置 x 坐标归零 (Base Mesh)
                    orig_xs = [positions[i][0] for i in midline_indices]
                    print(f"  Base Mesh 中缝 X 范围 (前): min={min(orig_xs):.6f}, max={max(orig_xs):.6f}")
                    if not dry_run:
                        for vi in midline_indices:
                            struct.pack_into("<f", data, pos_bytes_offset + vi * 12, 0.0)

                    # 2. Vert chunk 法线平滑与切线正交化
                    max_nx_before = 0.0
                    for vi in range(vert_cnt):
                        pidx = vert_pos_indices[vi]
                        if pidx in midline_indices:
                            v_off = vert_bytes_offset + vi * vstride
                            nx, nz, ny = struct.unpack_from("<3f", data, v_off + 8)
                            if abs(nx) > max_nx_before:
                                max_nx_before = abs(nx)
                            nz_new, ny_new = normalize_yz(nz, ny)
                            if not dry_run:
                                struct.pack_into("<3f", data, v_off + 8, 0.0, nz_new, ny_new)
                            if gv == 1:
                                tx, tz, ty = struct.unpack_from("<3f", data, v_off + 20)
                                tx_new, tz_new, ty_new = orthogonalize_tangent(
                                    0.0, nz_new, ny_new, tx, tz, ty
                                )
                                if not dry_run:
                                    struct.pack_into("<3f", data, v_off + 20, tx_new, tz_new, ty_new)
                            total_verts_fixed += 1

                    print(f"  Vert 条目最大偏转 |nx| (前): {max_nx_before:.4f} -> 归零平滑后: 0.0000")

                    # 3. Morph 变形帧位置 x 归零与法线归零
                    for mi, minfo in enumerate(morph_frames_info):
                        # 位置归零
                        if not dry_run:
                            for pidx in midline_indices:
                                struct.pack_into("<f", data, minfo["pos_off"] + pidx * 12, 0.0)
                        # 法线归零
                        for vi in range(minfo["norm_cnt"]):
                            pidx = vert_pos_indices[vi]
                            if pidx in midline_indices:
                                n_off = minfo["norm_off"] + vi * 12
                                nx, nz, ny = struct.unpack_from("<3f", data, n_off)
                                nz_new, ny_new = normalize_yz(nz, ny)
                                if not dry_run:
                                    struct.pack_into("<3f", data, n_off, 0.0, nz_new, ny_new)
                                total_morph_norms_fixed += 1

                    print(f"  已平滑 {morph_cnt} 个 Morph 帧中缝顶点坐标与法线")

    if not dry_run:
        bak_path = brf_path + ".bak_nx"
        if not os.path.exists(bak_path):
            shutil.copy2(brf_path, bak_path)
            print(f"  已备份原始文件至: {bak_path}")
        with open(brf_path, "wb") as f:
            f.write(data)
        print(f"  修改写回完成: {brf_path}")

    return total_verts_fixed, total_morph_norms_fixed


def main():
    dry_run = "--dry-run" in sys.argv
    revert = "--revert" in sys.argv

    if revert:
        print("正在从 *.bak_nx 还原 BRF 文件...")
        for spec in TARGET_SPECS:
            brf_path = os.path.join(RES_DIR, spec["file"])
            bak_path = brf_path + ".bak_nx"
            if os.path.exists(bak_path):
                shutil.copy2(bak_path, brf_path)
                print(f"已还原: {brf_path}")
            else:
                print(f"未找到备份: {bak_path}")
        return 0

    print("=== 开始执行脸部对称法线平滑与中缝焊接 ===")
    if dry_run:
        print("[DRY-RUN 模式: 仅分析输出，不修改文件]")

    for spec in TARGET_SPECS:
        brf_path = os.path.join(RES_DIR, spec["file"])
        if not os.path.exists(brf_path):
            print(f"错误: 文件不存在 {brf_path}")
            return 1
        process_brf(brf_path, [spec], dry_run=dry_run)

    print("\n==================================================")
    print("全部头模中缝对称法线平滑与中缝焊接完成！")
    print("==================================================")
    return 0


if __name__ == "__main__":
    sys.exit(main())
