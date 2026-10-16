#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
deploy_new_japanese_assets.py
一键批量导入：
1. ONR Tier 2 装备包 (9 BRF, 60 DDS, onr_items.py, item_kinds.csv)
2. ONR Tier 3+4 建筑场景包 (7 BRF, 31 DDS, 41 .sco, onr_scene_props, onr_map_icons, onr_scenes)
3. OSP 日本场景建筑整合包 (5 BRF, 215 DDS, 208 .sco, osp_scene_props, 本地贴图同步)
4. module.ini 安全配置更新
"""

import os
import sys
import shutil
import zipfile
import re

SOURCE_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Meio1493_source"
MOD_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493"
GK_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/gekokujo-1493/Textures"
GK_DAIMYO_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Gekokujo - Daimyo Edition Reimagined/Textures"

BACKUP_DIR = os.path.join(SOURCE_DIR, ".backup_batch20261016")
os.makedirs(BACKUP_DIR, exist_ok=True)

T2_ZIP = os.path.join(SOURCE_DIR, "incoming/new_source/ONR_Tier2_Equipment_Full_Migration_Pack.zip")
T34_ZIP = os.path.join(SOURCE_DIR, "incoming/new_source/ONR_Tier3_and_Tier4_Scenes_Buildings_BRFs_Complete_Pack.zip")
OSP_ZIP = os.path.join(SOURCE_DIR, "incoming/new_source/OSP_Japan_Scenes_and_Architecture_Integration_Pack.zip")

print("=== 开始执行日本和风资产一键迁移部署 ===")

# -----------------------------------------------------------------------------
# 1. 备份关键文件
# -----------------------------------------------------------------------------
files_to_backup = [
    (os.path.join(MOD_DIR, "module.ini"), "module.ini"),
    (os.path.join(SOURCE_DIR, "onr_items.py"), "onr_items.py"),
    (os.path.join(SOURCE_DIR, "module_scene_props.py"), "module_scene_props.py"),
    (os.path.join(SOURCE_DIR, "module_map_icons.py"), "module_map_icons.py"),
    (os.path.join(SOURCE_DIR, "module_scenes.py"), "module_scenes.py"),
    (os.path.join(SOURCE_DIR, "languages/cns/item_kinds.csv"), "item_kinds_source.csv"),
    (os.path.join(MOD_DIR, "languages/cns/item_kinds.csv"), "item_kinds_mod.csv"),
]

for src, name in files_to_backup:
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(BACKUP_DIR, name))
print(f"[OK] 源码与配置文件已备份至 {BACKUP_DIR}")

# -----------------------------------------------------------------------------
# 2. 部署 Tier 2 装备包
# -----------------------------------------------------------------------------
print("\n--- [Step 1] 部署 ONR Tier 2 装备包 ---")
with zipfile.ZipFile(T2_ZIP, 'r') as z:
    for name in z.namelist():
        if name.startswith("Resource/") and name.endswith(".brf"):
            dst = os.path.join(MOD_DIR, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
            print(f"  + BRF: {name} -> {dst}")
        elif name.startswith("Textures/") and name.lower().endswith(".dds"):
            dst = os.path.join(MOD_DIR, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
        elif name == "Meio1493_source/onr_items.py":
            dst = os.path.join(SOURCE_DIR, "onr_items.py")
            with open(dst, 'wb') as f:
                f.write(z.read(name))
            print(f"  + Python: onr_items.py (364 items)")
        elif name == "languages/cns/item_kinds.csv":
            content = z.read(name)
            with open(os.path.join(SOURCE_DIR, "languages/cns/item_kinds.csv"), 'wb') as f:
                f.write(content)
            with open(os.path.join(MOD_DIR, "languages/cns/item_kinds.csv"), 'wb') as f:
                f.write(content)
            print(f"  + CNS: item_kinds.csv 覆盖更新并同步模组目录 (1841 行)")

# -----------------------------------------------------------------------------
# 3. 部署 Tier 3 & Tier 4 建筑与京都场景包
# -----------------------------------------------------------------------------
print("\n--- [Step 2] 部署 ONR Tier 3+4 建筑与场景包 ---")
with zipfile.ZipFile(T34_ZIP, 'r') as z:
    for name in z.namelist():
        if name.startswith("Resource/") and name.endswith(".brf"):
            dst = os.path.join(MOD_DIR, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
            print(f"  + BRF: {name} -> {dst}")
        elif name.startswith("Textures/") and name.lower().endswith(".dds"):
            dst = os.path.join(MOD_DIR, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
        elif name.startswith("SceneObj/") and name.endswith(".sco"):
            dst = os.path.join(MOD_DIR, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
        elif name in ["Meio1493_source/onr_scene_props.py", "Meio1493_source/onr_map_icons.py", "Meio1493_source/onr_scenes.py"]:
            fname = os.path.basename(name)
            dst = os.path.join(SOURCE_DIR, fname)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
            print(f"  + Python: {fname}")

# -----------------------------------------------------------------------------
# 4. 部署 OSP 场景与建筑整合包
# -----------------------------------------------------------------------------
print("\n--- [Step 3] 部署 OSP 场景建筑整合包 ---")
# 备份将要被覆盖的 200 个 vanilla .sco
sco_backup_dir = os.path.join(MOD_DIR, "SceneObj_backup_vanilla")
os.makedirs(sco_backup_dir, exist_ok=True)

with zipfile.ZipFile(OSP_ZIP, 'r') as z:
    for name in z.namelist():
        if name.startswith("Resource/") and name.endswith(".brf"):
            dst = os.path.join(MOD_DIR, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
            print(f"  + BRF: {name} -> {dst}")
        elif name.startswith("Textures/") and name.lower().endswith(".dds"):
            dst = os.path.join(MOD_DIR, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
        elif name == "Meio1493_source/osp_scene_props.py":
            dst = os.path.join(SOURCE_DIR, "osp_scene_props.py")
            with open(dst, 'wb') as f:
                f.write(z.read(name))
            print(f"  + Python: osp_scene_props.py")
        elif name.startswith("SceneObj_Indoor_and_Arenas/") and name.endswith(".sco"):
            sco_name = os.path.basename(name)
            dst = os.path.join(MOD_DIR, "SceneObj", sco_name)
            if os.path.exists(dst):
                # 备份旧版
                shutil.copy2(dst, os.path.join(sco_backup_dir, sco_name))
            with open(dst, 'wb') as f:
                f.write(z.read(name))

print(f"  + OSP 208 个日式室内/武道场场景已部署入 Meio1493/SceneObj（原文件已备份至 SceneObj_backup_vanilla/）")

# 同步下克上基础贴图
print("\n--- [Step 3.1] 从 gekokujo-1493/Textures 同步 26 张建筑基础贴图 ---")
gk_prop_textures = [
    "gekokujo_door.dds", "gekokujo_door_normal.dds", "gekokujo_fusuma.dds", "gekokujo_fusuma_normal.dds",
    "gekokujo_fusuma-e_1.dds", "gekokujo_fusuma-e_1_normal.dds", "gekokujo_fusuma-e_2.dds", "gekokujo_fusuma-e_2_normal.dds",
    "gekokujo_fusuma-e_3.dds", "gekokujo_fusuma-e_4.dds", "gekokujo_mural_1.dds", "gekokujo_mural_2.dds",
    "gekokujo_paper.dds", "gekokujo_paper_gold.dds", "gekokujo_plaster.dds", "gekokujo_plaster_2.dds",
    "gekokujo_plaster_normal.dds", "gekokujo_roof_tiles.dds", "gekokujo_roof_tiles_nagoya.dds", "gekokujo_roof_tiles_normal.dds",
    "gekokujo_shoji.dds", "gekokujo_shoji_normal.dds", "gekokujo_shoji_window.dds", "gekokujo_shoji_window_normal.dds",
    "gekokujo_tatami_mat.dds", "gekokujo_tatami_mat_normal.dds"
]

copied_gk = 0
for tex in gk_prop_textures:
    src_tex = os.path.join(GK_DIR, tex)
    dst_tex = os.path.join(MOD_DIR, "Textures", tex)
    if os.path.exists(src_tex):
        shutil.copy2(src_tex, dst_tex)
        copied_gk += 1
print(f"  + 成功复制 {copied_gk}/{len(gk_prop_textures)} 张贴图至 Meio1493/Textures")

# 补全 new_arena_kimono
for tex in ["new_arena_kimono.dds", "new_arena_kimono_normal.dds", "new_arena_kimono_specular.dds"]:
    src_tex = os.path.join(GK_DAIMYO_DIR, tex)
    dst_tex = os.path.join(MOD_DIR, "Textures", tex)
    if os.path.exists(src_tex):
        shutil.copy2(src_tex, dst_tex)
        print(f"  + 补齐: {tex}")

# -----------------------------------------------------------------------------
# 5. 代码安全挂载 (module_scene_props, module_map_icons, module_scenes)
# -----------------------------------------------------------------------------
print("\n--- [Step 4] 源码挂载 (module_scene_props, module_map_icons, module_scenes) ---")

# 5.1 module_scene_props.py
with open(os.path.join(SOURCE_DIR, "module_scene_props.py"), "r", encoding="utf-8") as f:
    sp_content = f.read()

if "onr_scene_props" not in sp_content:
    injection_sp = """
# === MEIO 1493: ONR TIER 3 MUROMACHI ARCHITECTURE & SCENE PROPS INJECTION ===
from onr_scene_props import onr_scene_props
scene_props.extend(onr_scene_props)
# === END ONR TIER 3 INJECTION ===

# === MEIO 1493: OSP JAPANESE ARCHITECTURE & INTERIORS INJECTION ===
from osp_scene_props import osp_scene_props
scene_props.extend(osp_scene_props)
# === END OSP JAPANESE INJECTION ===
"""
    # 插入在 modmerger_start 之前
    target = "# modmerger_start version=201 type=2"
    if target in sp_content:
        sp_content = sp_content.replace(target, injection_sp.strip() + "\n" + target)
    else:
        sp_content = sp_content + "\n" + injection_sp
    with open(os.path.join(SOURCE_DIR, "module_scene_props.py"), "w", encoding="utf-8") as f:
        f.write(sp_content)
    print("  + module_scene_props.py 注入 onr_scene_props & osp_scene_props 完成")
else:
    print("  . module_scene_props.py 已包含 onr_scene_props，跳过")

# 5.2 module_map_icons.py
with open(os.path.join(SOURCE_DIR, "module_map_icons.py"), "r", encoding="utf-8") as f:
    mi_content = f.read()

if "onr_map_icons" not in mi_content:
    injection_mi = """
# === MEIO 1493: ONR TIER 3 STRATEGIC MAP ICONS INJECTION ===
from onr_map_icons import onr_map_icons
map_icons.extend(onr_map_icons)
# === END ONR TIER 3 INJECTION ===
"""
    target = "# modmerger_start version=201 type=2"
    if target in mi_content:
        mi_content = mi_content.replace(target, injection_mi.strip() + "\n" + target)
    else:
        mi_content = mi_content + "\n" + injection_mi
    with open(os.path.join(SOURCE_DIR, "module_map_icons.py"), "w", encoding="utf-8") as f:
        f.write(mi_content)
    print("  + module_map_icons.py 注入 onr_map_icons 完成")
else:
    print("  . module_map_icons.py 已包含 onr_map_icons，跳过")

# 5.3 module_scenes.py
with open(os.path.join(SOURCE_DIR, "module_scenes.py"), "r", encoding="utf-8") as f:
    scenes_content = f.read()

if "onr_scenes" not in scenes_content:
    injection_sc = """
# === MEIO 1493: ONR TIER 4 KYOTO & MUROMACHI SCENES INJECTION ===
from onr_scenes import onr_scenes
scenes_end_idx = -1
for _i in range(len(scenes) - 1, -1, -1):
    if scenes[_i][0] == "scenes_end":
        scenes_end_idx = _i
        break
if scenes_end_idx >= 0:
    scenes[scenes_end_idx:scenes_end_idx] = onr_scenes
else:
    scenes.extend(onr_scenes)
# === END ONR TIER 4 INJECTION ===
"""
    target = "# modmerger_start version=201 type=2"
    if target in scenes_content:
        scenes_content = scenes_content.replace(target, injection_sc.strip() + "\n" + target)
    else:
        scenes_content = scenes_content + "\n" + injection_sc
    with open(os.path.join(SOURCE_DIR, "module_scenes.py"), "w", encoding="utf-8") as f:
        f.write(scenes_content)
    print("  + module_scenes.py 注入 onr_scenes 完成")
else:
    print("  . module_scenes.py 已包含 onr_scenes，跳过")

# -----------------------------------------------------------------------------
# 6. 更新 module.ini
# -----------------------------------------------------------------------------
print("\n--- [Step 5] 更新 module.ini ---")
ini_path = os.path.join(MOD_DIR, "module.ini")
with open(ini_path, "r", encoding="utf-8", errors="ignore") as f:
    ini_content = f.read()

# 6.1 追加 Tier 2 资源
tier2_entries = [
    "load_mod_resource = onr_arrows",
    "load_mod_resource = onr_kabuto_variants",
    "load_mod_resource = onr_extra_weapons",
]
tier3_entries = [
    "load_mod_resource = onr_icon_materials",
    "load_mod_resource = onr_objects",
    "load_mod_resource = onr_shinden",
    "load_mod_resource = onr_interiors",
    "load_mod_resource = onr_fortifications",
    "load_mod_resource = onr_map_icons",
    "load_mod_resource = onr_map_icon_units",
]
osp_entries = [
    "load_mod_resource = osp_gekokujo_prop_materials",
    "load_mod_resource = osp_gekokujo_town",
    "load_mod_resource = osp_gekokujo_interiors",
    "load_mod_resource = osp_gekokujo_interiors2",
    "load_mod_resource = osp_new_props",
]

lines = ini_content.splitlines()
new_lines = []
inserted_t2_t3 = False

for line in lines:
    new_lines.append(line)
    # 在 load_mod_resource = onr_items1 下方插入 Tier 2 与 Tier 3+4
    if line.strip() == "load_mod_resource = onr_items1" and not inserted_t2_t3:
        for t2 in tier2_entries:
            if t2 not in ini_content:
                new_lines.append(t2)
        for t3 in tier3_entries:
            if t3 not in ini_content:
                new_lines.append(t3)
        inserted_t2_t3 = True

# 在文件末尾追加 OSP 资源
for osp in osp_entries:
    if osp not in ini_content:
        new_lines.append(osp)

with open(ini_path, "w", encoding="utf-8") as f:
    f.write("\n".join(new_lines) + "\n")

print("  + module.ini 资源条目更新完成 (Tier 2: 3条, Tier 3+4: 7条, OSP: 5条)")
print("\n=== 全部资源迁移与源码挂载就绪！ ===")
