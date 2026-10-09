#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/patch_onr_horse_brf.py
为 Resource/onr_items1.brf 补全缺失的 samurai_horse 独立网格与材质，
建立对齐关系：
- 网格 samurai_horse -> 材质 samurai_horse -> 贴图 samurai_horse.dds
- 网格 deer_horse    -> 材质 deer_horse    -> 贴图 deer_horse.dds
- 网格 dragon_horse  -> 材质 dragon_horse2 -> 贴图 dragon_horse.dds
彻底修复 rgl_log.txt 中 "Unable to find mesh samurai_horse" 报错。
"""

import os
import struct
import shutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRF_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "Resource", "onr_items1.brf"))
BACKUP_PATH = BRF_PATH + ".bak"

def build_string(s):
    b = s.encode('ascii')
    return struct.pack('<I', len(b)) + b

def build_material(mat_name, tex_name):
    flags = b'\x00\x07\x01\x01'
    data = bytearray()
    data.extend(build_string(mat_name))
    data.extend(flags)
    data.extend(build_string("skeleton_shader"))
    data.extend(build_string(tex_name))
    data.extend(build_string("none")) # diff2
    data.extend(build_string("none")) # bump
    data.extend(build_string("none")) # env
    data.extend(build_string("none")) # unk
    data.extend(b'\x00' * 16)         # 4 floats
    return bytes(data)

def patch_brf():
    if not os.path.exists(BACKUP_PATH):
        shutil.copy2(BRF_PATH, BACKUP_PATH)
        print(f"[BACKUP] 已备份原始文件至 {BACKUP_PATH}")

    with open(BACKUP_PATH, 'rb') as f:
        data = bytearray(f.read())

    # 1. 材质区块 (token 'material' at offset 921)
    # len('material')=8, token at 921
    mat_token_idx = data.find(build_string("material"))
    mat_count_offset = mat_token_idx + len(build_string("material"))
    mat_count, = struct.unpack('<I', data[mat_count_offset:mat_count_offset+4])
    print(f"[INFO] 原始材质数: {mat_count} at offset {mat_count_offset}")

    # 定位原始 samurai_horse 材质位置
    samurai_mat_idx = data.find(build_string("samurai_horse"), mat_token_idx)
    # 查找 samurai_horse 材质块结束位置 (下一个材质是 dragon_horse)
    dragon_mat_idx = data.find(build_string("dragon_horse"), samurai_mat_idx)
    
    # 构造两个新材质：samurai_horse (绑定 samurai_horse 贴图) 和 deer_horse (绑定 deer_horse 贴图)
    new_samurai_mat = build_material("samurai_horse", "samurai_horse")
    new_deer_mat = build_material("deer_horse", "deer_horse")
    replacement_mats = new_samurai_mat + new_deer_mat

    # 替换材质区块内容
    data[samurai_mat_idx:dragon_mat_idx] = replacement_mats
    # 材质数量递增 1 (由 34 变为 35)
    struct.pack_into('<I', data, mat_count_offset, mat_count + 1)
    print(f"[PASS] 材质数更新为: {mat_count + 1}")

    # 2. 网格区块 (token 'mesh')
    mesh_token_idx = data.find(build_string("mesh"))
    mesh_count_offset = mesh_token_idx + len(build_string("mesh"))
    mesh_count, = struct.unpack('<I', data[mesh_count_offset:mesh_count_offset+4])
    print(f"[INFO] 原始网格数: {mesh_count} at offset {mesh_count_offset}")

    # 定位 deer_horse 网格
    deer_mesh_idx = data.find(build_string("deer_horse"), mesh_token_idx)
    dragon_mesh_idx = data.find(build_string("dragon_horse"), deer_mesh_idx)
    deer_mesh_bytes = data[deer_mesh_idx:dragon_mesh_idx]
    print(f"[INFO] deer_horse 网格字节数: {len(deer_mesh_bytes)}")

    # 构造 deer_horse 网格 (让它引用 deer_horse 材质)
    # 头部结构：name_str, flags(4), mat_str, ...
    offset = len(build_string("deer_horse")) + 4 # 跳过 name 和 flags
    mat_slen, = struct.unpack('<I', deer_mesh_bytes[offset:offset+4])
    old_mat_len = 4 + mat_slen
    mesh_body = deer_mesh_bytes[offset + old_mat_len:]

    deer_mesh_fixed = build_string("deer_horse") + b'\x00\x00\x00\x00' + build_string("deer_horse") + mesh_body
    samurai_mesh_new = build_string("samurai_horse") + b'\x00\x00\x00\x00' + build_string("samurai_horse") + mesh_body

    # 替换并插入：deer_mesh_fixed + samurai_mesh_new
    data[deer_mesh_idx:dragon_mesh_idx] = deer_mesh_fixed + samurai_mesh_new
    # 网格数量递增 1 (由 267 变为 268)
    struct.pack_into('<I', data, mesh_count_offset, mesh_count + 1)
    print(f"[PASS] 网格数更新为: {mesh_count + 1}")

    with open(BRF_PATH, 'wb') as f:
        f.write(data)
    print(f"[SUCCESS] 补全后的 BRF 已写入 {BRF_PATH} (大小: {len(data)} 字节)")

if __name__ == "__main__":
    patch_brf()
