#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/deploy_priority1_2_3_migration.py
Meio1493 安全 P1/P2 战国资产部署脚本（零红线 ModMerger 管线）

修复要点（取代 fdd13bb 旧版破坏性脚本）：
1. 彻底移除 P3 东方/拿破仑火枪/核心系统覆盖 BRF，并自动清理 ../Resource/ 与 ../module.ini 中可能残留的 P3 污染。
2. 修正目录层级：SOURCE_DIR = Meio1493_source/，TARGET_MOD = ../ (Meio1493)，SOURCE_MOD = ../../Touhou Gensokyo Warfare。
3. 从源目录重新拷贝干净的 10 个 P1/P2 BRF（覆盖此前可能被盲替损坏的副本），仅使用严格 BRF Material 结构体解析器
   修改 material 记录内的 shader 字段（绝不碰顶层块头 "material"、模型名、材质名与原生蒙皮着色器），
   蒙皮自定义着色器降级为 agent_shader，非蒙皮自定义着色器降级为 diffuse_shader。
4. 保留 BRF 内原始大小写同步 DDS 贴图到 ../Textures/（适配 Linux 大小写敏感文件系统）。
5. 绝不直接拼接编译产物 item_kinds1.txt / scene_props.txt；物品与道具由 touhou_p1_items.py 与
   touhou_p2_scene_props.py 经 ModMerger + python2 ./compile.py 编译产出。
"""
import argparse
import os
import re
import shutil
import struct
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)          # Meio1493_source
TARGET_MOD = os.path.dirname(SOURCE_DIR)          # Meio1493
DEFAULT_SRC_MOD = os.path.join(os.path.dirname(TARGET_MOD), "Touhou Gensokyo Warfare")

P1_BRFS = ["gekokujo_weapons", "gekokujo_boots"]
P2_BRFS = [
    "50_tianzhao_building", "fort", "sencea", "senceb",
    "sencec", "senced", "sencee", "sencelife",
]
ALLOWED_BRFS = P1_BRFS + P2_BRFS

# 此前旧脚本可能误导入的 P3 东方/火枪/着色器污染包（绝对不删核心 CommonRes 同名包以外的原有 Meio1493 包）
P3_CLEANUP_BRFS = [
    "th_shaders", "th_face", "th_materials", "th_ani", "map_icons_th",
    "renwu", "renwub", "renwuc", "renwud", "wuqi", "cwr", "th_item",
    "th_armor", "th_weapons", "th_skin", "th_test", "renwue", "renwuf",
    "wuqib", "r_ani", "mtl", "touhou_particles", "fly", "llew",
    "mm_british_firearms", "mm_french_firearms", "mm_german_firearms",
    "mm_russian_firearms", "mm_shaders", "ani_crouch_down", "th_horse",
    "th_miko", "renwug", "th_newface_a", "th_newadd_item", "th_mesh",
    "wuqi_new", "renwu_new", "anim_spearwall", "book", "cg", "th_Koakuma",
]

VALID_BRF_CHUNKS = {
    "rfver ", "rfver", "texture", "material", "mesh", "body",
    "skeleton", "animation", "shader", "end",
}

NATIVE_SHADER_PREFIXES = (
    "standart_shader", "specular_shader", "diffuse_shader", "agent_shader",
    "iron_shader", "flora_shader", "water_shader", "simple_shader",
    "envmap_shader", "hair_shader", "face_shader", "map_", "dot3",
    "bump_static", "tex_mul_color", "font_uniform", "no_shading",
    "soft_sun", "rotten_", "ocean_shader", "skybox_shader",
)
UNSAFE_SHADER_MARKERS = (
    "_instanced", "cwe_", "th_", "mm_", "_noterraincolor", "custom_",
)


def is_safe_native_shader(name):
    low = name.lower()
    if any(m in low for m in UNSAFE_SHADER_MARKERS):
        return False
    return low.startswith(NATIVE_SHADER_PREFIXES)


def _read_str(buf, pos):
    if pos + 4 > len(buf):
        raise ValueError("EOF reading str len")
    slen = struct.unpack_from("<I", buf, pos)[0]
    pos += 4
    if slen > 512 or pos + slen > len(buf):
        raise ValueError(f"Invalid str len {slen} at {pos}")
    s = buf[pos : pos + slen].decode("latin1")
    return s, pos + slen


def _pack_str(s):
    b = s.encode("latin1")
    return struct.pack("<I", len(b)) + b


def _parse_and_downgrade_material_chunk(buf, chunk_start):
    """严格解析 Warband BRF v1 material 区块，仅替换其中非原生 shader 字段。
    验证结束位置严格对齐下一个合法 BRF 顶级块头，否则回退不改写。
    """
    hdr, pos = _read_str(buf, chunk_start)
    if hdr != "material":
        return None
    if pos + 4 > len(buf):
        return None
    count = struct.unpack_from("<I", buf, pos)[0]
    pos += 4
    if count > 5000:
        return None

    # Try standard Warband v1 material layout:
    # name(str), flags(u32), shader(str), diffA(str), diffB(str), bump(str), env(str), spec(str), 4 floats(16B), render_order(u32)
    # Also try older layout without diffB/render_order if needed.
    for str_fields, tail_bytes in [(5, 20), (5, 16), (4, 20), (4, 16)]:
        cur = pos
        out = bytearray(_pack_str("material") + struct.pack("<I", count))
        replaced = []
        ok = True
        try:
            for _ in range(count):
                mat_name, cur = _read_str(buf, cur)
                if cur + 4 > len(buf):
                    ok = False
                    break
                flags_raw = buf[cur : cur + 4]
                cur += 4
                shader_name, cur = _read_str(buf, cur)
                new_shader = shader_name
                if shader_name and not is_safe_native_shader(shader_name):
                    if "skin" in shader_name.lower() and "noskin" not in shader_name.lower():
                        new_shader = "agent_shader"
                    elif "specular" in shader_name.lower():
                        new_shader = "iron_shader"
                    elif "envmap" in shader_name.lower() or "metal" in shader_name.lower():
                        new_shader = "iron_shader"
                    else:
                        new_shader = "diffuse_shader"
                    replaced.append((mat_name, shader_name, new_shader))

                out += _pack_str(mat_name) + flags_raw + _pack_str(new_shader)
                for _sf in range(str_fields):
                    tex_s, cur = _read_str(buf, cur)
                    out += _pack_str(tex_s)
                if cur + tail_bytes > len(buf):
                    ok = False
                    break
                out += buf[cur : cur + tail_bytes]
                cur += tail_bytes
            if not ok:
                continue
            # Strictly verify we landed on a valid next top-level BRF chunk header!
            next_hdr, _ = _read_str(buf, cur)
            if next_hdr in VALID_BRF_CHUNKS:
                return cur, bytes(out), replaced
        except ValueError:
            continue
    return None


def downgrade_brf_materials_strict(brf_path):
    """仅定位合法顶级 'material' 区块并安全降级其中的 shader 字符串，绝不破坏块头或网格名。"""
    with open(brf_path, "rb") as f:
        buf = f.read()

    marker = struct.pack("<I", 8) + b"material"
    search_pos = 0
    total_replaced = []
    out_buf = bytearray()
    last_copied = 0

    while True:
        idx = buf.find(marker, search_pos)
        if idx < 0:
            break
        res = _parse_and_downgrade_material_chunk(buf, idx)
        if res is not None:
            end_pos, new_chunk, replaced = res
            out_buf += buf[last_copied:idx]
            out_buf += new_chunk
            last_copied = end_pos
            search_pos = end_pos
            total_replaced.extend(replaced)
        else:
            search_pos = idx + 1

    if total_replaced:
        out_buf += buf[last_copied:]
        with open(brf_path, "wb") as f:
            f.write(out_buf)
    return total_replaced


def extract_dds_refs_preserve_case(brf_path):
    """提取 BRF 中引用的 .dds 文件名，严格保留原始大小写（适配 Linux ext4）。"""
    data = open(brf_path, "rb").read()
    refs = set()
    for m in re.finditer(rb"[A-Za-z0-9_\-\.]{3,}\.[Dd][Dd][Ss]", data):
        refs.add(m.group().decode("ascii", errors="ignore"))
    return refs


def cleanup_p3(target_res, target_ini):
    removed_brfs = 0
    for brf in P3_CLEANUP_BRFS:
        p = os.path.join(target_res, f"{brf}.brf")
        if os.path.isfile(p):
            os.remove(p)
            removed_brfs += 1
    removed_ini = 0
    if os.path.isfile(target_ini):
        with open(target_ini, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
        new_lines = []
        ban_set = set(b.lower() for b in P3_CLEANUP_BRFS)
        for line in lines:
            m = re.match(r"^\s*load_(?:mod|module)_resource\s*=\s*([^\s#]+)", line, re.I)
            if m and m.group(1).lower() in ban_set:
                removed_ini += 1
                continue
            new_lines.append(line)
        if removed_ini:
            with open(target_ini, "w", encoding="utf-8") as f:
                f.writelines(new_lines)
    print(f"[Step 0] 清理残留 P3 污染: 删除 {removed_brfs} 个 BRF, 移除 {removed_ini} 条 module.ini 注册")


def copy_and_downgrade_brfs(src_res, target_res):
    if not os.path.isdir(src_res):
        print(f"[ERROR] 源 Resource 目录不存在: {src_res}")
        sys.exit(1)
    src_map = {f.lower(): f for f in os.listdir(src_res) if f.lower().endswith(".brf")}
    copied = 0
    for brf in ALLOWED_BRFS:
        fname = src_map.get(f"{brf}.brf".lower())
        if not fname:
            print(f"  [SKIP] 源目录未找到 {brf}.brf")
            continue
        src = os.path.join(src_res, fname)
        dst = os.path.join(target_res, f"{brf}.brf")
        shutil.copyfile(src, dst)
        replaced = downgrade_brf_materials_strict(dst)
        copied += 1
        print(f"  [BRF] {brf}.brf ({os.path.getsize(dst):,} bytes) | 安全降级 shader: {len(replaced)} 处")
        for mat_n, old_s, new_s in replaced[:6]:
            print(f"        {mat_n}: {old_s} -> {new_s}")
    print(f"[Step 1] 完成拷贝并安全降级 {copied}/{len(ALLOWED_BRFS)} 个 P1/P2 BRF")


def copy_textures_case_exact(src_tex, target_tex, target_res):
    if not os.path.isdir(src_tex) or not os.path.isdir(target_tex):
        print(f"[WARN] 跳过贴图同步（目录不存在）: src={src_tex}, dst={target_tex}")
        return
    src_map = {f.lower(): f for f in os.listdir(src_tex) if f.lower().endswith(".dds")}
    existing_exact = set(os.listdir(target_tex))
    refs = set()
    for brf in ALLOWED_BRFS:
        p = os.path.join(target_res, f"{brf}.brf")
        if os.path.isfile(p):
            refs.update(extract_dds_refs_preserve_case(p))
    copied = 0
    for ref in sorted(refs):
        if ref in existing_exact:
            continue
        src_name = src_map.get(ref.lower())
        if src_name:
            shutil.copyfile(os.path.join(src_tex, src_name), os.path.join(target_tex, ref))
            existing_exact.add(ref)
            copied += 1
    print(f"[Step 2] Linux 精确大小写贴图同步完成: 新增 {copied} 张 (共扫描引用 {len(refs)} 张)")


def register_ini(target_ini):
    if not os.path.isfile(target_ini):
        print(f"[ERROR] 未找到 {target_ini}")
        sys.exit(1)
    with open(target_ini, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    added = 0
    for brf in ALLOWED_BRFS:
        if not re.search(rf"load_(?:mod|module)_resource\s*=\s*{re.escape(brf)}\b", content, re.I):
            if not content.endswith("\n"):
                content += "\n"
            content += f"load_mod_resource = {brf}\n"
            added += 1
    if added:
        with open(target_ini, "w", encoding="utf-8") as f:
            f.write(content)
    print(f"[Step 3] module.ini 注册完成: 新增 {added} 条 (总允许列表 {len(ALLOWED_BRFS)} 个 P1/P2 BRF)")


def main():
    parser = argparse.ArgumentParser(description="Meio1493 安全 P1/P2 资产部署工具")
    parser.add_argument("--source-mod", default=DEFAULT_SRC_MOD, help="Touhou Gensokyo Warfare 目录路径")
    args = parser.parse_args()

    target_res = os.path.join(TARGET_MOD, "Resource")
    target_tex = os.path.join(TARGET_MOD, "Textures")
    target_ini = os.path.join(TARGET_MOD, "module.ini")
    src_res = os.path.join(args.source_mod, "Resource")
    src_tex = os.path.join(args.source_mod, "Textures")

    print(f"=== Meio1493 Safe P1/P2 Deployment ===\n  TARGET_MOD: {TARGET_MOD}\n  SOURCE_MOD: {args.source_mod}")
    cleanup_p3(target_res, target_ini)
    copy_and_downgrade_brfs(src_res, target_res)
    copy_textures_case_exact(src_tex, target_tex, target_res)
    register_ini(target_ini)
    print("=== 完成！请接着执行 python2 ./compile.py 与校验脚本 ===")


if __name__ == "__main__":
    main()
