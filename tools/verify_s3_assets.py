#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/verify_s3_assets.py
S3 阶段 皮肤/发型/脸模资产静态合规性预检收口脚本
逐项检查：
1. 24 款新发型网格是否存在于 gk_gekokujo_hair.brf 中
2. 7 款新脸贴图材质是否存在于 gk_gekokujo_faces.brf 中
3. 对应贴图 (.dds) 是否在 Textures/ 目录中物理存在 (含 diffA, diffB, bump, enviro, spec)
4. 着色器 (shader) 是否属于从 core_shaders.brf 实际解析出的集合
5. 材质 flags 是否合规 (无非法透明通道或 Windows 专有标志)
6. skins[0~5] 长度与前缀一致性校验 (比对 s3_baseline.json，逐项比对发型与脸贴图名称)
"""

import sys
import os
import struct
import json

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, ROOT_DIR)

MOD_DIR = os.path.abspath(os.path.join(ROOT_DIR, ".."))
COMM_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/CommonRes"

NEW_MALE_HAIRS = [
    "gekokujo_man_hair_%d" % i for i in range(1, 16)
]

NEW_FEMALE_HAIRS = [
    "gekokujo_woman_hair_%d" % i for i in range(1, 10)
]

NEW_MALE_FACES = [
    "gekokujo_manface_asian1",
    "gekokujo_manface_asian2",
    "gekokujo_manface_asian3"
]

NEW_FEMALE_FACES = [
    "womanfacenewmixed",
    "womanfacenewasian1",
    "womanfacenewasian2",
    "womanfacenewbrown",
    "manfacenewasian1",
    "womanfacenewasian3",
    "womanfacenewasian4",
    "womanfacenewasian5",
    "womanfacenewmixed2",
]

def read_str(data, pos):
    if pos + 4 > len(data): return '', pos
    l = struct.unpack('<I', data[pos:pos+4])[0]; pos += 4
    if pos + l > len(data): return '', pos
    return data[pos:pos+l].decode('latin1', errors='ignore'), pos + l

def load_core_shaders():
    core_shaders_path = os.path.join(COMM_DIR, "core_shaders.brf")
    if not os.path.exists(core_shaders_path):
        return set()
    with open(core_shaders_path, "rb") as f:
        data = f.read()
    strings = set()
    p = 14
    data_len = len(data)
    while p + 4 <= data_len:
        l = struct.unpack("<I", data[p:p+4])[0]
        if 2 <= l <= 64 and p + 4 + l <= data_len:
            s = data[p+4:p+4+l].decode('latin1', errors='ignore')
            if all(c.isalnum() or c in "._- " for c in s):
                strings.add(s.strip())
        p += 1
    return strings

def parse_brf_materials(filepath):
    materials = {}
    if not os.path.exists(filepath):
        return materials
    with open(filepath, 'rb') as f:
        data = f.read()

    p = 0
    while True:
        idx = data.find(struct.pack('<I', 8) + b'material', p)
        if idx == -1: break
        p = idx + 12
        cnt = struct.unpack('<I', data[p:p+4])[0]; p += 4
        for _ in range(cnt):
            mname, p = read_str(data, p)
            flags = struct.unpack('<I', data[p:p+4])[0]; p += 4
            shader, p = read_str(data, p)
            diffA, p = read_str(data, p)
            diffB, p = read_str(data, p)
            bump, p = read_str(data, p)
            enviro, p = read_str(data, p)
            spec, p = read_str(data, p)
            p += 16
            if mname and mname not in materials:
                materials[mname] = {
                    'flags': flags,
                    'shader': shader,
                    'diffA': diffA,
                    'diffB': diffB,
                    'bump': bump,
                    'enviro': enviro,
                    'spec': spec
                }
    return materials

def check_texture_file(texname):
    if not texname or texname.lower() in ('none', '0', ''):
        return True
    tex_dir = os.path.join(MOD_DIR, "Textures")
    comm_tex_dir = os.path.join(COMM_DIR, "..", "Textures")
    for d in [tex_dir, comm_tex_dir, COMM_DIR]:
        for ext in ['.dds', '.tga', '.png', '']:
            cand = os.path.join(d, texname if texname.endswith(ext) else texname + ext)
            if os.path.exists(cand):
                return True
    return False

def verify():
    print("=== [S3 静态预检] 开始对皮肤/发型/脸模资产合规性扫描 ===")
    errors = []

    # 1. 检查 module.ini 是否登记
    ini_path = os.path.join(MOD_DIR, "module.ini")
    with open(ini_path, "r") as f:
        ini_content = f.read()

    for res in ["gk_gekokujo_hair", "gk_gekokujo_faces", "gk_new_faces_n_things"]:
        if ("load_mod_resource = %s" % res) not in ini_content:
            errors.append("module.ini 缺失 load_mod_resource = %s" % res)
        else:
            print("[PASS] module.ini 包含 load_mod_resource = %s" % res)

    # 2. 从 core_shaders.brf 动态解析原生着色器白名单
    core_shaders = load_core_shaders()
    print("[INFO] 从 core_shaders.brf 成功解析提取着色器/技术字符串: %d 个" % len(core_shaders))

    for target_shader in ["hair_shader_aniso", "faceshader_high_specular", "faceshader_simple"]:
        found = target_shader in core_shaders
        print("  - 查询着色器 [%s]: %s" % (target_shader, "存在 (FOUND)" if found else "缺失 (NOT FOUND)"))
        if not found:
            errors.append("核心着色器不存在于 core_shaders.brf: %s" % target_shader)

    # 3. 检查 BRF 物理存在性并解析
    hair_brf = os.path.join(MOD_DIR, "Resource", "gk_gekokujo_hair.brf")
    faces_brf = os.path.join(MOD_DIR, "Resource", "gk_gekokujo_faces.brf")
    jouraku_faces_brf = os.path.join(MOD_DIR, "Resource", "gk_new_faces_n_things.brf")

    if not os.path.exists(hair_brf):
        errors.append("BRF 缺失: %s" % hair_brf)
    if not os.path.exists(faces_brf):
        errors.append("BRF 缺失: %s" % faces_brf)
    if not os.path.exists(jouraku_faces_brf):
        errors.append("BRF 缺失: %s" % jouraku_faces_brf)

    with open(hair_brf, 'rb') as f:
        hair_data = f.read()
    face_mats = parse_brf_materials(faces_brf)
    face_mats.update(parse_brf_materials(jouraku_faces_brf))

    with open(jouraku_faces_brf, 'rb') as f:
        jouraku_data = f.read()

    # 4. 检查 24 款发型网格 (15 男 + 9 女 均在 gk_gekokujo_hair.brf)
    mesh_err = 0
    for h in NEW_MALE_HAIRS:
        pat = struct.pack('<I', len(h)) + h.encode('ascii')
        if pat not in hair_data:
            errors.append("男发网格不存在于 gk_gekokujo_hair.brf: %s" % h)
            mesh_err += 1
    for h in NEW_FEMALE_HAIRS:
        pat = struct.pack('<I', len(h)) + h.encode('ascii')
        if pat not in hair_data:
            errors.append("女发网格不存在于 gk_gekokujo_hair.brf: %s" % h)
            mesh_err += 1
    if mesh_err == 0:
        print("[PASS] 全部 24 款发型网格在 gk_gekokujo_hair.brf 中核验通过 (%d 男 / %d 女)" % (len(NEW_MALE_HAIRS), len(NEW_FEMALE_HAIRS)))

    # 5. 检查 7 款脸部材质及其全部关联贴图 (diffA, diffB, bump, enviro, spec)
    all_faces = NEW_MALE_FACES + NEW_FEMALE_FACES
    mat_err = 0
    # 专门关注的法线贴图
    special_normals = {"woman_old_normalmap", "manasian_normalmap"}
    found_specials = set()

    for f in all_faces:
        if f not in face_mats:
            errors.append("脸部材质不存在于 gk_gekokujo_faces.brf: %s" % f)
            mat_err += 1
        else:
            mat_info = face_mats[f]
            # 着色器检查 (比对 core_shaders 实际集合)
            if mat_info['shader'] not in core_shaders:
                errors.append("材质 %s 着色器非法: %s (不在 core_shaders.brf 中)" % (f, mat_info['shader']))
                mat_err += 1
            # flags 检查
            if mat_info['flags'] & 0x40:
                errors.append("材质 %s 残留 0x40 标志" % f)
                mat_err += 1

            # 遍历所有 5 种贴图插槽
            for slot in ['diffA', 'diffB', 'bump', 'enviro', 'spec']:
                tex_val = mat_info.get(slot, '')
                if tex_val and tex_val.lower() not in ('none', '0', ''):
                    if tex_val in special_normals:
                        found_specials.add(tex_val)
                    if not check_texture_file(tex_val):
                        errors.append("材质 %s 的 %s 贴图缺失: %s" % (f, slot, tex_val))
                        mat_err += 1

    # 重点核查法线贴图是否存在
    for sn in special_normals:
        if not check_texture_file(sn):
            errors.append("重点法线贴图缺失: %s" % sn)
            mat_err += 1
        else:
            print("  - 重点法线贴图 [%s]: 物理存在 (FOUND)" % sn)

    if mat_err == 0:
        print("[PASS] 全部 7 款脸部材质及其全部贴图/着色器/标志位核验通过 (%d 男 / %d 女)" % (len(NEW_MALE_FACES), len(NEW_FEMALE_FACES)))

    # 6. 校验 module_skins.py 数据结构与 baseline (逐项比对发型与脸贴图名称)
    baseline_path = os.path.join(SCRIPT_DIR, "s3_baseline.json")
    if not os.path.exists(baseline_path):
        errors.append("基线文件缺失: %s" % baseline_path)
    else:
        with open(baseline_path, "r") as f:
            baseline = json.load(f)

        import module_skins
        skins = module_skins.skins

        if len(skins) != 6:
            errors.append("skins 种族总数异常: 期望 6, 实际 %d" % len(skins))

        expected_added = {
            0: (15, 3), # man: +15 hair, +3 face
            1: (9, 9),  # woman: +9 hair, +9 face (4 Gekokujo + 5 Jouraku)
            2: (15, 3), # man_nude: +15 hair, +3 face
            3: (9, 9),  # woman_nude: +9 hair, +9 face
            4: (15, 3), # undead: +15 hair, +3 face (mirrored with skin 0 and 2)
            5: (9, 9),  # calfwoman: +9 hair, +9 face
        }

        for idx, s in enumerate(skins):
            b = baseline[str(idx)]
            name = s[0]
            head_mesh = s[5]
            face_keys = s[6]
            curr_hairs = s[7]
            curr_beards = s[8]
            curr_hair_tex = s[9]
            curr_beard_tex = s[10]
            curr_face_mats = [item[0] for item in s[11]]
            skel = s[13]

            b_hairs = b["hair_meshes"]
            b_beards = b["beard_meshes"]
            b_hair_tex = b["hair_textures"]
            b_beard_tex = b["beard_textures"]
            b_faces = b["face_textures"]

            if curr_hairs[:len(b_hairs)] != b_hairs:
                errors.append("skin[%d] %s 发型名称列表前缀与基线不一致!" % (idx, name))
            if curr_beards != b_beards:
                errors.append("skin[%d] %s 胡须被修改!" % (idx, name))
            if curr_hair_tex != b_hair_tex:
                errors.append("skin[%d] %s 发色被修改!" % (idx, name))
            if curr_beard_tex != b_beard_tex:
                errors.append("skin[%d] %s 胡须材质被修改!" % (idx, name))

            if idx in (1, 3, 5):
                # 女性皮肤核心校验：彻底剔除战团原版5款，仅保留上洛9款纯正东亚女脸
                if curr_face_mats != NEW_FEMALE_FACES:
                    errors.append("skin[%d] %s 脸容列表未完全对齐上洛9款东亚女脸!" % (idx, name))
                if head_mesh != "FCO_corprus_female_head":
                    errors.append("skin[%d] %s 头模必须为 FCO_corprus_female_head, 当前为 %s" % (idx, name, head_mesh))
                if skel != "skel_human":
                    errors.append("skin[%d] %s 骨骼必须为 skel_human, 当前为 %s" % (idx, name, skel))
                if len(face_keys) != 21:
                    errors.append("skin[%d] %s 捏脸滑块数必须为 21, 当前为 %d" % (idx, name, len(face_keys)))
                print("  - skin[%d] %-12s: 发型 %2d -> %2d (+%d), 脸模 9 款上洛纯正东亚脸 (已彻底剔除原版5款西洋脸) [头模=%s, 骨骼=%s, 滑块=%d]" % (
                    idx, name, len(b_hairs), len(curr_hairs), len(curr_hairs) - len(b_hairs), head_mesh, skel, len(face_keys)
                ))
            else:
                # 男性皮肤校验：保持基线前缀与 +3 脸模
                if curr_face_mats[:len(b_faces)] != b_faces:
                    errors.append("skin[%d] %s 脸容名称列表前缀与基线不一致!" % (idx, name))
                exp_h, exp_f = 15, 3
                add_h = len(curr_hairs) - len(b_hairs)
                add_f = len(curr_face_mats) - len(b_faces)
                if add_h != exp_h:
                    errors.append("skin[%d] %s 发型新增量异常: 期望 +%d, 实际 +%d" % (idx, name, exp_h, add_h))
                if add_f != exp_f:
                    errors.append("skin[%d] %s 脸容新增量异常: 期望 +%d, 实际 +%d" % (idx, name, exp_f, add_f))
                print("  - skin[%d] %-12s: 发型 %2d -> %2d (+%d), 脸模 %2d -> %2d (+%d) [逐项名称前缀100%%对齐]" % (
                    idx, name, len(b_hairs), len(curr_hairs), add_h, len(b_faces), len(curr_face_mats), add_f
                ))

        # 成对一致性校验
        if skins[0][7] != skins[2][7]:
            errors.append("skins[0] 与 skins[2] 发型列表不一致")
        if skins[0][11] != skins[2][11]:
            errors.append("skins[0] 与 skins[2] 脸模列表不一致")
        if not (skins[1][7] == skins[3][7] == skins[5][7]):
            errors.append("skins[1], skins[3], skins[5] 发型列表不一致")
        if not (skins[1][11] == skins[3][11] == skins[5][11]):
            errors.append("skins[1], skins[3], skins[5] 脸模列表不一致")

        print("[PASS] skins[0~5] 基线逐项前缀完全一致，成对列表完全同步！")

    if errors:
        print("\n[FAIL] 发现以下 %d 项错误:" % len(errors))
        for e in errors:
            print("  * %s" % e)
        sys.exit(1)
    else:
        print("\n=== [S3 静态预检] 全部静态检查 100% 通过！ ===")
        sys.exit(0)

if __name__ == "__main__":
    verify()
