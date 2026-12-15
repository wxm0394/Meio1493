#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/fix_all_three_issues.py
一次性修复 Meio1493 Linux 原生客户端 (mb_warband_linux) 三大问题：
1. 作弊找装备 782..877 与 View all items -> Body Armour 段错误 (module_items.py / module_scripts.py)
2. 女性头模 female_head_diaochan 中央垂直分界线与右半脸斑驳色块 (Resource/meshes_face_gen2.brf)
3. 男性 NPC 半张脸纯白 NaN 过曝与 module.ini 末尾 materials_face_gen 覆盖 (Resource/*.brf + module.ini)
"""
import os
import re
import sys
import ast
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


def fix_module_items(items_path):
    with open(items_path, "r", encoding="utf-8", errors="surrogateescape") as f:
        content = f.read()

    if "trp_find_item_cheat" in content and '":saved_reg1"' in content:
        print("[SKIP] module_items.py 已包含修复补丁")
        return

    lines = content.splitlines(True)
    invalid_replaced = 0
    custom3_replaced = 0
    ca1_ass_fixed = 0

    for i, line in enumerate(lines):
        if '"no_item"' in line:
            continue
        if '[("invalid_item",0)]' in line or '[("invalid_item", 0)]' in line:
            lines[i] = line.replace('[("invalid_item",0)]', '[("chest_b",0)]').replace(
                '[("invalid_item", 0)]', '[("chest_b", 0)]'
            )
            invalid_replaced += 1
        if '"custom_armor3"' in line and '[("custom_armor3",0)]' in line:
            lines[i] = line.replace('[("custom_armor3",0)]', '[("custom_armor1",0)]')
            custom3_replaced += 1
        if (
            '"script_custom_item_prepare_component", ":agent_no", ":troop_no", ":use_agent_slots", ":item_script_no", 4, 0,5, 1'
            in line
        ):
            ctx = "".join(lines[max(0, i - 50) : i])
            if '"script_init_custom_armor1"' in ctx:
                lines[i] = line.replace("4, 0,5, 1", "4, 0,4, 1")
                ca1_ass_fixed += 1

    content = "".join(lines)

    tattoo_pattern = re.compile(
        r'(\t#(TATTOO(?: CHANGE)?)\r?\n)'
        r'(\s*\(troop_get_slot, ":color", ":troop_no", slot_troop_tattoo\),\r?\n)'
        r'(\s*\(gt, ":color", 0\),\r?\n)'
        r'(\s*\(str_clear, s1\),\r?\n)'
        r'(\s*\(val_add, ":color", "str_ca_skin"\),\r?\n)'
        r'(\s*\(str_store_string, s1, ":color"\),\r?\n)'
        r'(\s*#\(cur_item_set_material, s1, 0\),  #Base mesh\r?\n)'
        r'(\s*\(cur_item_set_material, s1, 1\),  #Body - Tatoo\? - freez in invetory if no second mesh\r?\n)'
    )

    def tattoo_repl(m):
        hdr = m.group(1)
        nl = "\r\n" if hdr.endswith("\r\n") else "\n"
        return (
            f"{hdr}"
            f"\t  (try_begin),{nl}"
            f'\t\t(ge, ":troop_no", 0),{nl}'
            f'\t\t(neq, ":troop_no", "trp_find_item_cheat"),{nl}'
            f'\t\t(ge, ":agent_no", 0),{nl}'
            f'\t\t(troop_get_slot, ":color", ":troop_no", slot_troop_tattoo),{nl}'
            f'\t\t(gt, ":color", 0),{nl}'
            f"\t\t(str_clear, s1),{nl}"
            f'\t\t(val_add, ":color", "str_ca_skin"),{nl}'
            f'\t\t(str_store_string, s1, ":color"),{nl}'
            f"\t\t#(cur_item_set_material, s1, 0),  #Base mesh{nl}"
            f"\t\t(cur_item_set_material, s1, 1),  #Body - Tatoo? - freez in invetory if no second mesh{nl}"
            f"\t  (try_end),{nl}"
        )

    content, tattoo_count = tattoo_pattern.subn(tattoo_repl, content)

    start_idx = content.index('["body_fem"')
    end_idx = content.index('["future_helm02"')
    dthun_section = content[start_idx:end_idx]

    init_pattern = re.compile(
        r"(\[\(ti_on_init_item,\r?\n"
        r"\s*\[\r?\n)"
        r"([\s\S]*?)"
        r"(\s*\]\)\r?\n  \])"
    )

    def wrap_init_repl(m):
        head = m.group(1)
        body = m.group(2)
        tail = m.group(3)
        nl = "\r\n" if head.endswith("\r\n") else "\n"
        body_clean = body.replace(
            '#(store_trigger_param_1, ":agent_no"),',
            '(store_trigger_param_1, ":agent_no"),',
        )
        return (
            f"{head}"
            f'      (store_trigger_param_1, ":agent_no"),{nl}'
            f'      (store_trigger_param_2, ":troop_no"),{nl}'
            f'      (assign, ":saved_reg0", reg0),{nl}'
            f'      (assign, ":saved_reg1", reg1),{nl}'
            f'      (assign, ":saved_reg2", reg2),{nl}'
            f"      (try_begin),{nl}"
            f'        (this_or_next|ge, ":agent_no", 0),{nl}'
            f'        (ge, ":troop_no", 0),{nl}'
            f'        (neq, ":troop_no", "trp_find_item_cheat"),{nl}'
            f"{body_clean}"
            f"      (try_end),{nl}"
            f'      (assign, reg0, ":saved_reg0"),{nl}'
            f'      (assign, reg1, ":saved_reg1"),{nl}'
            f'      (assign, reg2, ":saved_reg2"),{nl}'
            f"{tail}"
        )

    dthun_section_patched, init_wrapped = init_pattern.subn(wrap_init_repl, dthun_section)
    content = content[:start_idx] + dthun_section_patched + content[end_idx:]

    ast.parse(content)
    shutil.copy2(items_path, items_path + ".bak_fix")
    with open(items_path, "w", encoding="utf-8", errors="surrogateescape") as f:
        f.write(content)
    print(
        f"[OK] module_items.py   : 替换 invalid_item {invalid_replaced} 处, 修复 custom_armor3 {custom3_replaced} 处, "
        f"ca1_ass_0 越界 {ca1_ass_fixed} 处, 纹身保护 {tattoo_count} 处, 触发器保护 {init_wrapped} 处"
    )


def fix_module_scripts(scripts_path):
    with open(scripts_path, "r", encoding="utf-8", errors="surrogateescape") as f:
        content = f.read()

    if '(gt, ":sub_comp", 0),' in content and '(neq, ":npc", "trp_find_item_cheat"),' in content:
        print("[SKIP] module_scripts.py 已包含修复补丁")
        return

    nl = "\r\n" if "\r\n" in content else "\n"

    old_ca1_part4 = (
        f"    (else_try), #BUTT none, assassin*, angela?, sonja, loin{nl}"
        f'      (eq, ":sub_part", 4),{nl}'
        f'      (is_between, ":sub_comp", 0, 5), #4 + none{nl}'
        f'      (store_add, ":value", ":sub_comp", "itm_ca1_ass_0"),{nl}'
    )
    new_ca1_part4 = (
        f"    (else_try), #BUTT none, assassin*, angela?, sonja, loin{nl}"
        f'      (eq, ":sub_part", 4),{nl}'
        f'      (is_between, ":sub_comp", 0, 4), #3 + none{nl}'
        f'      (store_add, ":value", ":sub_comp", "itm_ca1_ass_0"),{nl}'
    )
    content = content.replace(old_ca1_part4, new_ca1_part4, 1)

    old_s1_store = (
        f"    (try_begin),{nl}"
        f'      (neq, ":value", -1),{nl}'
        f'      (str_store_item_name, s1, ":value"), \t#<- item name (string){nl}'
        f"    (try_end),{nl}"
    )
    new_s1_store = (
        f"    (try_begin),{nl}"
        f'      (gt, ":sub_comp", 0),{nl}'
        f'      (gt, ":value", 0),{nl}'
        f'      (str_store_item_name, s1, ":value"), \t#<- item name (string){nl}'
        f"    (try_end),{nl}"
    )
    s1_cnt = content.count(old_s1_store)
    content = content.replace(old_s1_store, new_s1_store)

    old_set_slots = (
        f'\t\t(try_for_range, ":npc", 0, "trp_coop_companion_equipment_ui_0"),{nl}'
        f'\t\t\t(try_for_range, ":slot_no", slot_troop_armor_slots_begin, slot_troop_helm_slots_end),{nl}'
        f'\t\t\t\t(troop_set_slot, ":npc", ":slot_no", -1), # random = -1{nl}'
        f"\t\t\t(try_end),{nl}"
        f"\t\t(try_end),{nl}"
    )
    new_set_slots = (
        f'\t\t(try_for_range, ":npc", 0, "trp_coop_companion_equipment_ui_0"),{nl}'
        f"\t\t\t(try_begin),{nl}"
        f'\t\t\t\t(neq, ":npc", "trp_find_item_cheat"),{nl}'
        f'\t\t\t\t(try_for_range, ":slot_no", slot_troop_armor_slots_begin, slot_troop_helm_slots_end),{nl}'
        f'\t\t\t\t\t(troop_set_slot, ":npc", ":slot_no", -1), # random = -1{nl}'
        f"\t\t\t\t(try_end),{nl}"
        f"\t\t\t(try_end),{nl}"
        f"\t\t(try_end),{nl}"
    )
    content = content.replace(old_set_slots, new_set_slots, 1)

    old_prep_pattern = re.compile(
        r'  \("custom_item_prepare_component",\r?\n'
        r"\t\[\r?\n"
        r"[\s\S]*?"
        r"\t  \(try_begin\),\r?\n"
        r'\t\t\(neq, ":value", 0\),\r?\n'
        r'\t\t\(call_script, ":item_script_no", ":agent_no", ":troop_no", ":mesh_num", ":value"\),#\r?\n'
        r"\t\t\(neg\|str_is_empty, s1\),\r?\n"
        r"\t\t\(cur_item_add_mesh, s1\),\r?\n"
        r"\t  \(try_end\),\r?\n"
        r"\t\]\r?\n  \),"
    )

    new_prep_block = (
        f'  ("custom_item_prepare_component",{nl}'
        f"\t[{nl}"
        f'\t  (store_script_param, ":agent_no", 1),{nl}'
        f'\t  (store_script_param, ":troop_no", 2),{nl}'
        f'      (store_script_param, ":use_agent_slots", 3),{nl}'
        f'\t  (store_script_param, ":item_script_no", 4),{nl}'
        f'      (store_script_param, ":mesh_num", 5),{nl}'
        f'\t  (store_script_param, ":random_begin", 6),{nl}'
        f'\t  (store_script_param, ":random_end", 7),{nl}'
        f'\t  (store_script_param, ":special_part", 8),\t#(has requirements) 0: nothing, 1: assa. cover, 2:symm. with prev, 3: angela cover{nl}'
        f"\t  (try_begin),{nl}"
        f'\t\t(this_or_next|ge, ":agent_no", 0),{nl}'
        f'\t\t(ge, ":troop_no", 0),{nl}'
        f'\t\t(neq, ":troop_no", "trp_find_item_cheat"),{nl}'
        f"\t#GET{nl}"
        f'\t\t(store_add, ":troop_item_slot_no", reg1 , ":mesh_num"),{nl}'
        f'\t\t(store_add, ":agent_item_slot_no", reg2 , ":mesh_num"),\t#<- only body{nl}'
        f'\t\t(assign, ":value", 0),{nl}'
        f"{nl}"
        f"\t\t(try_begin),{nl}"
        f"\t\t\t(try_begin),{nl}"
        f'\t\t\t\t(eq, ":use_agent_slots", 0),{nl}'
        f'\t\t\t\t(ge, ":troop_no", 0),{nl}'
        f'\t\t\t\t(troop_get_slot, ":value", ":troop_no", ":troop_item_slot_no"), # slot_troop_armor_slots_begin + :mesh_num (0-13){nl}'
        f"\t\t\t(else_try),{nl}"
        f'\t\t\t\t(ge, ":agent_no", 0),{nl}'
        f'\t\t\t\t(agent_get_slot, ":value", ":agent_no", ":agent_item_slot_no"), #{nl}'
        f"\t\t\t(try_end),{nl}"
        f"      #RANDOMIZE{nl}"
        f'\t\t\t(eq, ":value", -1),{nl}'
        f"\t\t\t(try_begin),{nl}"
        f'\t\t\t\t(eq, "$g_dthehun_sync_random", 1),{nl}'
        f'\t\t\t\t(troop_get_slot, ":value", "trp_temp_array_a", ":troop_item_slot_no"), # get prev random for tableau mask be sync.{nl}'
        f"\t\t\t(else_try),{nl}"
        f'\t\t\t\t(store_random_in_range, ":value", ":random_begin", ":random_end"),{nl}'
        f"\t\t\t\t(try_begin), #special_part{nl}"
        f"\t\t\t\t  #ass cover{nl}"
        f'\t\t\t\t\t(eq, ":special_part", 1),{nl}'
        f"\t\t\t\t\t(try_begin),{nl}"
        f'\t\t\t\t\t\t(this_or_next|eq, ":value", 1),\t# assassin{nl}'
        f'\t\t\t\t\t\t\t\t\t (eq, ":value", 2),\t# Angela{nl}'
        f"\t\t\t\t\t\t(try_begin),{nl}"
        f'\t\t\t\t\t\t\t(this_or_next|troop_slot_eq, "trp_temp_array_a", slot_troop_armor_slots_begin + 0, 1), \t#has assa skin{nl}'
        f'\t\t\t\t\t\t\t(this_or_next|troop_slot_eq, "trp_temp_array_a", slot_troop_armor_slots_begin + 2, 1), \t#has assa panty{nl}'
        f'\t\t\t\t\t\t\t(this_or_next|troop_slot_eq, "trp_temp_array_a", slot_troop_armor_slots_begin + 2, 2), \t#has Angela panty{nl}'
        f'\t\t\t\t\t\t\t(troop_slot_eq, "trp_temp_array_a", slot_troop_armor_slots_begin + 3, 1), \t\t\t\t#has assa belt{nl}'
        f"\t\t\t\t\t\t(else_try),\t#<- there is nothing to hanging on it{nl}"
        f'\t\t\t\t\t\t\t(store_random_in_range, ":value", 1, ":random_end"), #<- new shuffle{nl}'
        f'\t\t\t\t\t\t\t(eq, ":value", 1),{nl}'
        f'\t\t\t\t\t\t\t(assign, ":value", 0),{nl}'
        f"\t\t\t\t\t\t(try_end),{nl}"
        f"\t\t\t\t\t(try_end),{nl}"
        f"\t\t\t\t(else_try),{nl}"
        f"\t\t\t\t  # symm. with previous component{nl}"
        f'\t\t\t\t\t(eq, ":special_part", 2),{nl}'
        f'\t\t\t\t\t(store_random_in_range, ":rand", 0, 6),\t#(less than 16.66% could be asymmetric){nl}'
        f'\t\t\t\t\t(ge, ":rand", 1),{nl}'
        f'\t\t\t\t\t(store_sub, ":prev_troop_item_slot_no", ":troop_item_slot_no", 1),{nl}'
        f'\t\t\t\t\t(troop_get_slot, ":prev_value", "trp_temp_array_a", ":prev_troop_item_slot_no"),{nl}'
        f'\t\t\t\t\t(assign, ":value", ":prev_value"),{nl}'
        f"\t\t\t\t(try_end),{nl}"
        f"\t\t\t(try_end),{nl}"
        f"\t\t(try_end),{nl}"
        f'\t\t(troop_set_slot, "trp_temp_array_a", ":troop_item_slot_no", ":value"), # remember randomization for tableau alpha{nl}'
        f"\t\t(try_begin),{nl}"
        f'\t\t\t(gt, ":value", 0),{nl}'
        f'\t\t\t(call_script, ":item_script_no", ":agent_no", ":troop_no", ":mesh_num", ":value"),#{nl}'
        f"\t\t\t(neg|str_is_empty, s1),{nl}"
        f"\t\t\t(cur_item_add_mesh, s1),{nl}"
        f"\t\t(try_end),{nl}"
        f"\t  (try_end),{nl}"
        f"\t]{nl}"
        f"  ),"
    )

    content, prep_cnt = old_prep_pattern.subn(new_prep_block, content)
    ast.parse(content)
    shutil.copy2(scripts_path, scripts_path + ".bak_fix")
    with open(scripts_path, "w", encoding="utf-8", errors="surrogateescape") as f:
        f.write(content)
    print(
        f"[OK] module_scripts.py : 修复 init_custom_armor1 越界 1 处, s1 保护 {s1_cnt} 处, "
        f"prepare_component 保护 {prep_cnt} 处"
    )


def _pack_str(s):
    b = s.encode("latin1")
    return struct.pack("<I", len(b)) + b


def _read_str(buf, pos):
    if pos + 4 > len(buf):
        return None, pos
    slen, = struct.unpack_from("<I", buf, pos)
    if slen > 256 or pos + 4 + slen > len(buf):
        return None, pos
    s = bytes(buf[pos + 4 : pos + 4 + slen]).decode("latin1")
    return s, pos + 4 + slen


def _is_face_material(mat_name, shader_name):
    ml = mat_name.lower()
    sl = shader_name.lower()
    if sl.startswith("faceshader"):
        return True
    if ml == "female_b" or ml.startswith(FACE_MAT_PREFIXES):
        return True
    return False


def _repair_diaochan_mesh(mname, flags, mat, gv, positions, rigs, morphs, verts, faces):
    if mname == "female_head_diaochan" and any(p[0] < -0.001 for p in positions):
        keep_faces = []
        for a, b, c in faces:
            pa, pb, pc = positions[verts[a][0]], positions[verts[b][0]], positions[verts[c][0]]
            if (pa[0] + pb[0] + pc[0]) / 3.0 >= -0.0005:
                keep_faces.append((a, b, c))
        faces = keep_faces

    def compute_smooth_pos_normals(pos_list):
        accum = [[0.0, 0.0, 0.0] for _ in range(len(pos_list))]
        for a, b, c in faces:
            ia, ib, ic = verts[a][0], verts[b][0], verts[c][0]
            if ia == ib or ib == ic or ic == ia:
                continue
            pa, pb, pc = pos_list[ia], pos_list[ib], pos_list[ic]
            ux, uz, uy = pb[0] - pa[0], pb[1] - pa[1], pb[2] - pa[2]
            vx, vz, vy = pc[0] - pa[0], pc[1] - pa[1], pc[2] - pa[2]
            fnx = uz * vy - uy * vz
            fnz = uy * vx - ux * vy
            fny = ux * vz - uz * vx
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
        new_verts.append((pidx, col, nx, nz, ny, u, tv))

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


def patch_brf_file(brf_path):
    bak = brf_path + ".bak_linux_face2"
    with open(bak if os.path.exists(bak) else brf_path, "rb") as f:
        raw = f.read()

    out = bytearray()
    pos = 0
    n = len(raw)
    glob_version = 1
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
                out.extend(_pack_str(tname))
                out.extend(raw[pos : pos + 4])
                pos += 4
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
                    shader_name = "simple_shader"
                    flags = flags & ~0x00000740
                    if mat_name == "face_01o" or diff1 == "face_01o":
                        diff1 = "face_01"
                    diff2 = diff1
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

    if patched_mats > 0 or patched_meshes > 0:
        if not os.path.exists(bak):
            shutil.copy2(brf_path, bak)
        with open(brf_path, "wb") as f:
            f.write(out)

    return patched_mats, patched_meshes


def deduplicate_module_ini(ini_path):
    if not os.path.isfile(ini_path):
        return 0
    with open(ini_path, "r", encoding="utf-8", errors="surrogateescape") as f:
        lines = f.readlines()
    seen = set()
    deduped = 0
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("load_mod_resource") and "=" in s:
            rname = s.split("=", 1)[1].strip()
            if rname in seen:
                nl = "\r\n" if line.endswith("\r\n") else "\n"
                lines[i] = f"# {s} # deduplicated by fix_all_three_issues.py{nl}"
                deduped += 1
            else:
                seen.add(rname)
    if deduped > 0:
        bak = ini_path + ".bak_linux_face2"
        if not os.path.exists(bak):
            shutil.copy2(ini_path, bak)
        with open(ini_path, "w", encoding="utf-8", errors="surrogateescape") as f:
            f.writelines(lines)
    return deduped


def main():
    fix_module_items(os.path.join(SOURCE_DIR, "module_items.py"))
    fix_module_scripts(os.path.join(SOURCE_DIR, "module_scripts.py"))

    if os.path.isdir(RES_DIR):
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
                pm, pmesh = patch_brf_file(fpath)
                if pm > 0 or pmesh > 0:
                    print(f"[OK] {fname:24s}: 修复脸部材质 {pm:3d} 处, 修复头模网格 {pmesh:2d} 处")

    ini_path = os.path.join(MOD_DIR, "module.ini")
    dedup = deduplicate_module_ini(ini_path)
    if dedup > 0:
        print(f"[OK] module.ini              : 注释末尾重复加载的 BRF {dedup:2d} 处 (含末尾 materials_face_gen)")


if __name__ == "__main__":
    main()
