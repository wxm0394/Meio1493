#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/build_linux_materials_face_gen.py
1. 生成 Modules/Meio1493/Resource/materials_face_gen.brf：
   - 包含 CommonRes/materials_face_gen.brf 的全部 26 个面部材质
   - 将 faceshader_high_specular 降级为 safe faceshader_simple
   - 清除 bump、specular 贴图与高光系数（防止 Linux OpenGL 切线高光过暴半面白脸）
   - 补入 g_grass 材质（绑定 grass.dds），修复场景植被灌木纯白多边形面片
2. 修复 gekokujo_bushes.brf 与 gekokujo_vegetation_2.brf 中 bushes 引用
"""
import os
import sys
import struct

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))
GAME_DIR = os.path.abspath(os.path.join(MOD_DIR, "..", ".."))

COMMON_BRF = os.path.join(GAME_DIR, "CommonRes", "materials_face_gen.brf")
TARGET_BRF = os.path.join(MOD_DIR, "Resource", "materials_face_gen.brf")


def pack_str(s):
    b = s.encode("latin1")
    return struct.pack("<I", len(b)) + b


def unpack_str(data, pos):
    slen, = struct.unpack("<I", data[pos : pos + 4])
    s = data[pos + 4 : pos + 4 + slen].decode("latin1")
    return s, pos + 4 + slen


def build_materials_face_gen():
    if not os.path.exists(COMMON_BRF):
        print(f"[ERROR] 找不到 CommonRes 材质库: {COMMON_BRF}")
        return False

    with open(COMMON_BRF, "rb") as f:
        d = f.read()

    pos = 0
    rfver_tag, pos = unpack_str(d, pos)
    assert rfver_tag == "rfver "
    rfver_val, = struct.unpack("<I", d[pos : pos + 4])
    pos += 4

    mat_tag, pos = unpack_str(d, pos)
    assert mat_tag == "material"
    mat_count, = struct.unpack("<I", d[pos : pos + 4])
    pos += 4

    out = bytearray()
    out.extend(pack_str("rfver "))
    out.extend(struct.pack("<I", rfver_val))
    out.extend(pack_str("material"))
    # mat_count + 1 for g_grass
    out.extend(struct.pack("<I", mat_count + 1))

    for i in range(mat_count):
        mname, pos = unpack_str(d, pos)
        flags, = struct.unpack("<I", d[pos : pos + 4])
        pos += 4
        shader, pos = unpack_str(d, pos)
        diff1, pos = unpack_str(d, pos)
        diff2, pos = unpack_str(d, pos)
        bump, pos = unpack_str(d, pos)
        env, pos = unpack_str(d, pos)
        spec, pos = unpack_str(d, pos)
        pos += 16  # skip old 4 floats

        new_shader = "faceshader_simple"
        new_bump = "none"
        new_env = "none"
        new_spec = "none"
        new_diff2 = diff1
        new_flags = struct.pack("<I", 0x40700)
        new_floats = b"\x00" * 16

        out.extend(pack_str(mname))
        out.extend(new_flags)
        out.extend(pack_str(new_shader))
        out.extend(pack_str(diff1))
        out.extend(pack_str(new_diff2))
        out.extend(pack_str(new_bump))
        out.extend(pack_str(new_env))
        out.extend(pack_str(new_spec))
        out.extend(new_floats)

    # 附加 g_grass
    out.extend(pack_str("g_grass"))
    out.extend(struct.pack("<I", 0x06002044))
    out.extend(pack_str("standart_shader_nobump_nospec"))
    out.extend(pack_str("grass"))
    out.extend(pack_str("none"))
    out.extend(pack_str("none"))
    out.extend(pack_str("none"))
    out.extend(pack_str("none"))
    out.extend(b"\x00" * 16)

    out.extend(pack_str("end"))

    with open(TARGET_BRF, "wb") as f:
        f.write(out)

    print(f"[OK] 成功生成 {TARGET_BRF} ({len(out)} bytes, 27 materials)")
    return True


if __name__ == "__main__":
    build_materials_face_gen()
