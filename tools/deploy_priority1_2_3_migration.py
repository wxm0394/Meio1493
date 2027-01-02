#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
deploy_priority1_2_3_migration.py
一键批量无损迁移部署脚本 (Touhou Gensokyo Warfare → Meio1493)

本脚本记录并可复现三批优先级的全量资产迁移：
  P1: 日本战国装备与靴子 (Gekokujo weapons + boots)
  P2: 建筑、场景与大型道具 (8 scene/building BRFs + 245 scene props)
  P3: 武器、防具、角色模型、特效与旗帜 (49 BRFs + 1243 items)

迁移内容：
  1. BRF 资源包复制到 Resource/
  2. DDS 材质贴图复制到 Textures/
  3. module.ini 注册 load_mod_resource / load_module_resource
  4. item_kinds1.txt 追加物品条目 (P1: 103, P3: 1243)
  5. scene_props.txt 追加场景道具条目 (P2: 245)

用法:
  python3 tools/deploy_priority1_2_3_migration.py

前置条件:
  - 源模组路径: ../Touhou Gensokyo Warfare/
  - 目标模组路径: 当前工作目录 (Meio1493)
"""

import os
import re
import shutil

# === 路径配置 ===
SOURCE_MOD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                          "..", "Touhou Gensokyo Warfare")
TARGET_MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_RES = os.path.join(SOURCE_MOD, "Resource")
SOURCE_TEX = os.path.join(SOURCE_MOD, "Textures")
TARGET_RES = os.path.join(TARGET_MOD, "Resource")
TARGET_TEX = os.path.join(TARGET_MOD, "Textures")
TARGET_INI = os.path.join(TARGET_MOD, "module.ini")
TARGET_ITEMS = os.path.join(TARGET_MOD, "item_kinds1.txt")
TARGET_PROPS = os.path.join(TARGET_MOD, "scene_props.txt")

# === P1: Gekokujo 装备 ===
P1_BRFS = ["gekokujo_weapons", "gekokujo_boots"]

# === P2: 建筑与场景 ===
P2_BRFS = [
    "50_tianzhao_building", "fort", "sencea", "senceb",
    "sencec", "senced", "sencee", "sencelife"
]

# === P3: 武器、防具、角色、特效、旗帜 ===
P3_BRFS = [
    "materials", "multiplayer", "std_banners", "std_banners_default",
    "std_flags_vertical", "particles_2", "th_shaders", "th_face",
    "th_materials", "th_ani", "map_icons_th", "renwu", "renwub",
    "renwuc", "renwud", "wuqi", "cwr", "th_item", "th_armor",
    "th_weapons", "th_skin", "th_test", "renwue", "renwuf",
    "wuqib", "r_ani", "mtl", "touhou_particles", "fly",
    "llew", "mm_british_firearms", "mm_french_firearms", "mm_german_firearms",
    "mm_russian_firearms", "mm_shaders", "ani_crouch_down", "th_horse",
    "th_miko", "renwug", "th_newface_a", "th_newadd_item", "th_mesh",
    "wuqi_new", "renwu_new", "anim_spearwall", "book", "cg",
    "beard", "th_Koakuma"
]

ALL_BRFS = P1_BRFS + P2_BRFS + P3_BRFS


def copy_brfs():
    """复制所有 BRF 文件到目标 Resource/"""
    copied = 0
    for brf in ALL_BRFS:
        src = os.path.join(SOURCE_RES, f"{brf}.brf")
        dst = os.path.join(TARGET_RES, f"{brf}.brf")
        if os.path.isfile(src):
            shutil.copyfile(src, dst)
            copied += 1
            print(f"  [BRF] {brf}.brf ({os.path.getsize(dst):,} bytes)")
        else:
            print(f"  [SKIP] {brf}.brf not found in source")
    print(f"Total BRFs copied: {copied}")
    return copied


def copy_textures():
    """提取 BRF 引用的 DDS 贴图并复制到目标 Textures/"""
    all_dds_refs = set()
    for brf in ALL_BRFS:
        p = os.path.join(TARGET_RES, f"{brf}.brf")
        if not os.path.isfile(p):
            continue
        data = open(p, "rb").read()
        for m in re.finditer(rb"[A-Za-z0-9_\-\.]{3,}", data):
            token = m.group().decode("ascii", errors="ignore").lower()
            if token.endswith(".dds"):
                all_dds_refs.add(token)

    existing_dds = set(f.lower() for f in os.listdir(TARGET_TEX) if f.lower().endswith(".dds"))
    missing_dds = all_dds_refs - existing_dds

    copied = 0
    for dds in sorted(missing_dds):
        src = os.path.join(SOURCE_TEX, dds)
        dst = os.path.join(TARGET_TEX, dds)
        if os.path.isfile(src):
            shutil.copyfile(src, dst)
            copied += 1
        else:
            for f in os.listdir(SOURCE_TEX):
                if f.lower() == dds:
                    shutil.copyfile(os.path.join(SOURCE_TEX, f), dst)
                    copied += 1
                    break
    print(f"Total DDS textures copied: {copied} (of {len(missing_dds)} missing)")
    return copied


def register_ini():
    """在 module.ini 中注册所有 BRF"""
    with open(TARGET_INI, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    added = 0
    for brf in ALL_BRFS:
        pattern = rf"load_(mod|module)_resource\s*=\s*{re.escape(brf)}\b"
        if not re.search(pattern, content):
            content += f"\nload_mod_resource = {brf}"
            added += 1

    if added:
        with open(TARGET_INI, "w", encoding="utf-8") as f:
            f.write(content)
    print(f"module.ini: {added} new registrations added")
    return added


def parse_items(path):
    with open(path, "rb") as f:
        content = f.read().decode("utf-8", errors="ignore")
    lines = content.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    items = []
    curr = []
    for line in lines[2:]:
        if line.startswith(" itm_") or line.startswith("itm_"):
            if curr:
                items.append(curr)
            curr = [line]
        elif curr:
            curr.append(line)
    if curr:
        items.append(curr)
    return items


def append_items():
    """从 Touhou item_kinds1.txt 追加缺失物品到 Meio1493"""
    t_items = parse_items(os.path.join(SOURCE_MOD, "item_kinds1.txt"))
    m_items = parse_items(TARGET_ITEMS)

    m_regular = [i for i in m_items if i[0].split()[0] != "itm_items_end"]
    m_end = [i for i in m_items if i[0].split()[0] == "itm_items_end"]
    m_ids = set(i[0].split()[0] for i in m_regular)

    seen = set(m_ids)
    missing = []
    for itm in t_items:
        iid = itm[0].split()[0]
        if iid != "itm_items_end" and iid not in seen:
            missing.append(itm)
            seen.add(iid)

    new_count = len(m_regular) + len(missing) + len(m_end)
    out = ["itemsfile version 3", f"{new_count}"]
    for i in m_regular:
        out.extend(i)
    for i in missing:
        out.extend(i)
    for i in m_end:
        out.extend(i)

    with open(TARGET_ITEMS, "wb") as f:
        f.write("\r\n".join(out).encode("utf-8"))
    print(f"item_kinds1.txt: {len(missing)} items appended, total {new_count}")
    return len(missing)


def parse_props(path):
    with open(path, "rb") as f:
        content = f.read().decode("utf-8", errors="ignore")
    lines = content.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    props = []
    curr = []
    for line in lines[2:]:
        if line.startswith("spr_"):
            if curr:
                props.append(curr)
            curr = [line]
        elif curr:
            curr.append(line)
    if curr:
        props.append(curr)
    return props


def append_props():
    """从 Touhou scene_props.txt 追加缺失场景道具到 Meio1493"""
    t_props = parse_props(os.path.join(SOURCE_MOD, "scene_props.txt"))
    m_props = parse_props(TARGET_PROPS)
    m_ids = set(p[0].split()[0] for p in m_props if p[0].split())

    # 提取 P2 BRF 的 mesh 名称
    mesh_names = set()
    for brf in P2_BRFS:
        p = os.path.join(TARGET_RES, f"{brf}.brf")
        if not os.path.isfile(p):
            continue
        data = open(p, "rb").read()
        for m in re.finditer(rb"[A-Za-z0-9_\-\.]{3,}", data):
            mesh_names.add(m.group().decode("ascii", errors="ignore").lower())

    matched = []
    for p in t_props:
        parts = p[0].split()
        if len(parts) >= 4 and parts[3].lower() in mesh_names:
            matched.append(p)

    new_props = [p for p in matched if p[0].split()[0] not in m_ids]
    new_count = len(m_props) + len(new_props)

    out = ["scene_propsfile version 1", f" {new_count}"]
    for p in m_props:
        out.extend(p)
    for p in new_props:
        out.extend(p)

    with open(TARGET_PROPS, "wb") as f:
        f.write("\r\n".join(out).encode("utf-8"))
    print(f"scene_props.txt: {len(new_props)} props appended, total {new_count}")
    return len(new_props)


def main():
    print("=== Priority 1/2/3 Migration Deployment ===")
    print("\n[Step 1] Copying BRF files...")
    copy_brfs()
    print("\n[Step 2] Copying DDS textures...")
    copy_textures()
    print("\n[Step 3] Registering in module.ini...")
    register_ini()
    print("\n[Step 4] Appending items to item_kinds1.txt...")
    append_items()
    print("\n[Step 5] Appending props to scene_props.txt...")
    append_props()
    print("\n=== Deployment complete ===")


if __name__ == "__main__":
    main()
