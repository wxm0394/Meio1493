#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/fix_linux_faces_brf.py
修复 Linux 原生客户端 (mb_warband_linux) OpenGL 下：
1. 男性半张脸纯白高光过暴色块：将 Resource/*.brf 中的 faceshader / faceshader_high_specular
   统一降级为原生无高光溢出的 faceshader_simple（保留肤色顶点染色，剥离切线法线高光溢出）。
2. 女性半张脸/随年龄变黑块：将 Resource/meshes_face_gen2.brf 中 face_01 ~ face_09 材质的
   Slot 2 (老年过渡贴图 face_01o) 替换为各自的年轻贴图 (face_01 ~ face_09)。

用法：
  python3 tools/fix_linux_faces_brf.py          # 执行修复（自动备份 *.brf.bak_linux_face）
  python3 tools/fix_linux_faces_brf.py --revert # 还原备份
"""
import os
import sys
import struct
import shutil

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)
RES_DIR = os.path.abspath(os.path.join(SOURCE_DIR, "..", "Resource"))

TARGET_BRFS = [
    "meshes_face_gen2.brf",
    "early_load.brf",
    "gk_gekokujo_faces.brf",
    "gk_new_faces_n_things.brf",
    "woman.brf",
    "man.brf",
    "armours.brf",
]


def _pack_str(s):
    b = s.encode("ascii")
    return struct.pack("<I", len(b)) + b


def _read_str(buf, pos):
    if pos + 4 > len(buf):
        return None, pos
    slen, = struct.unpack_from("<I", buf, pos)
    if slen > 256 or pos + 4 + slen > len(buf):
        return None, pos
    try:
        s = bytes(buf[pos + 4 : pos + 4 + slen]).decode("ascii")
    except UnicodeDecodeError:
        return None, pos
    return s, pos + 4 + slen


def patch_brf_materials(brf_path):
    with open(brf_path, "rb") as f:
        raw = f.read()

    out = bytearray()
    pos = 0
    n = len(raw)
    mat_tag = _pack_str("material")
    patched_shaders = 0
    patched_slot2 = 0

    while pos < n:
        idx = raw.find(mat_tag, pos)
        if idx == -1:
            out.extend(raw[pos:])
            break

        # Copy up to 'material' + count (4 bytes)
        out.extend(raw[pos : idx + len(mat_tag)])
        cur = idx + len(mat_tag)
        if cur + 4 > n:
            out.extend(raw[cur:])
            break

        mat_count, = struct.unpack_from("<I", raw, cur)
        out.extend(raw[cur : cur + 4])
        cur += 4

        # Sanity check material count
        if mat_count == 0 or mat_count > 5000:
            pos = cur
            continue

        # Parse each material in this chunk
        temp_cur = cur
        temp_out = bytearray()
        valid_chunk = True
        for _ in range(mat_count):
            mat_name, temp_cur = _read_str(raw, temp_cur)
            if mat_name is None or temp_cur + 4 > n:
                valid_chunk = False
                break
            flags_bytes = raw[temp_cur : temp_cur + 4]
            temp_cur += 4

            shader_name, temp_cur = _read_str(raw, temp_cur)
            diff1, temp_cur = _read_str(raw, temp_cur)
            diff2, temp_cur = _read_str(raw, temp_cur)
            bump, temp_cur = _read_str(raw, temp_cur)
            env, temp_cur = _read_str(raw, temp_cur)
            spec_tex, temp_cur = _read_str(raw, temp_cur)
            if None in (shader_name, diff1, diff2, bump, env, spec_tex) or temp_cur + 16 > n:
                valid_chunk = False
                break

            floats_bytes = bytearray(raw[temp_cur : temp_cur + 16])
            temp_cur += 16

            # 1) Downgrade faceshader / faceshader_high_specular -> faceshader_simple
            if shader_name in ("faceshader", "faceshader_high_specular"):
                shader_name = "faceshader_simple"
                bump = "none"
                spec_tex = "none"
                floats_bytes = bytearray(16)  # zero specular coeff & RGB
                patched_shaders += 1

            # 2) Fix female face_01..face_09 dark aging texture (face_01o -> diff1)
            if diff2 == "face_01o" or (mat_name.startswith("face_0") and diff2 != diff1 and diff2 != "none"):
                diff2 = diff1
                patched_slot2 += 1

            temp_out.extend(_pack_str(mat_name))
            temp_out.extend(flags_bytes)
            temp_out.extend(_pack_str(shader_name))
            temp_out.extend(_pack_str(diff1))
            temp_out.extend(_pack_str(diff2))
            temp_out.extend(_pack_str(bump))
            temp_out.extend(_pack_str(env))
            temp_out.extend(_pack_str(spec_tex))
            temp_out.extend(floats_bytes)

        if valid_chunk:
            out.extend(temp_out)
            pos = temp_cur
        else:
            pos = cur

    if patched_shaders > 0 or patched_slot2 > 0:
        bak = brf_path + ".bak_linux_face"
        if not os.path.exists(bak):
            shutil.copy2(brf_path, bak)
        with open(brf_path, "wb") as f:
            f.write(out)

    return patched_shaders, patched_slot2


def main():
    revert = "--revert" in sys.argv
    if not os.path.isdir(RES_DIR):
        print(f"[WARN] 未找到 Resource 目录: {RES_DIR}")
        return 0

    total_s = 0
    total_f = 0
    for fname in TARGET_BRFS:
        fpath = os.path.join(RES_DIR, fname)
        bak = fpath + ".bak_linux_face"
        if revert:
            if os.path.exists(bak):
                shutil.copy2(bak, fpath)
                print(f"[REVERT] 已还原 {fname}")
            continue
        if not os.path.isfile(fpath):
            continue
        ps, pf = patch_brf_materials(fpath)
        total_s += ps
        total_f += pf
        print(f"[OK] {fname:26s}: 降级着色器 {ps:3d} 处, 修复女脸黑皮槽位 {pf:2d} 处")

    if not revert:
        print(f"=== 完成：共修复 {total_s} 处面部着色器，{total_f} 处女脸 Slot 2 贴图 ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
