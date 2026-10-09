#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/palette_audit.py
读取全部日式服饰、头盔、甲胄的漫反射贴图 (DDS)，计算主色 RGB 与色相 (Hue)，
输出 [物品 id | 物品名 | 类型 | 主色 Hex | 色相 (度) | 色系分类]。
作为各势力专属配色与辨识度定制的底层依据。
"""

import os
import re
import glob
import struct
import colorsys
from PIL import Image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "Resource"))
TEX_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "Textures"))

# 1. 解析所有 BRF 中的 Material -> Texture 映射
def build_material_texture_map():
    mat_to_tex = {}
    for p in glob.glob(os.path.join(RES_DIR, "*.brf")):
        try:
            with open(p, 'rb') as f:
                d = f.read()
            m_idx = d.find(b'\x08\x00\x00\x00material')
            if m_idx == -1:
                continue
            offset = m_idx + 12
            cnt, = struct.unpack('<I', d[offset:offset+4]); offset += 4
            for _ in range(cnt):
                slen, = struct.unpack('<I', d[offset:offset+4]); offset += 4
                mat_name = d[offset:offset+slen].decode('ascii', errors='replace'); offset += slen
                offset += 4 # flags
                s_len, = struct.unpack('<I', d[offset:offset+4]); offset += 4 + s_len
                t_len, = struct.unpack('<I', d[offset:offset+4]); offset += 4
                tex_name = d[offset:offset+t_len].decode('ascii', errors='replace'); offset += t_len
                for _ in range(3):
                    l, = struct.unpack('<I', d[offset:offset+4]); offset += 4 + l
                u_len, = struct.unpack('<I', d[offset:offset+4])
                if 0 < u_len < 99: offset += 4 + u_len
                offset += 16
                mat_to_tex[mat_name] = tex_name
        except Exception:
            pass
    return mat_to_tex

# 2. 解析 BRF 中的 Mesh -> Material 映射
def build_mesh_material_map():
    mesh_to_mat = {}
    brf_files = [
        "onr_armours.brf", "onr_costumesTrig1.brf", "onr_costumesTrig2.brf",
        "onr_hitatare.brf", "onr_items1.brf", "onr_kote.brf",
        "gk_gekokujo_clothes.brf", "gk_gekokujo_helmets.brf",
        "gk_gekokujo_helmets_kasa.brf", "gk_bogmir.brf"
    ]
    for bname in brf_files:
        p = os.path.join(RES_DIR, bname)
        if not os.path.exists(p):
            continue
        try:
            with open(p, 'rb') as f:
                d = f.read()
            matches = re.findall(rb'([\x01-\x30]\x00\x00\x00[a-zA-Z0-9_]{3,30}\x00\x00\x00\x00[\x01-\x30]\x00\x00\x00[a-zA-Z0-9_]{3,30})', d)
            for m in matches:
                l1, = struct.unpack('<I', m[:4])
                name1 = m[4:4+l1].decode('ascii', errors='replace')
                off2 = 4 + l1 + 4
                l2, = struct.unpack('<I', m[off2:off2+4])
                name2 = m[off2+4:off2+4+l2].decode('ascii', errors='replace')
                mesh_to_mat[name1] = name2
        except Exception:
            pass
    return mesh_to_mat

# 3. 计算 DDS 漫反射主色与色相
def analyze_texture(tex_name):
    candidates = [
        os.path.join(TEX_DIR, tex_name + ".dds"),
        os.path.join(TEX_DIR, tex_name),
    ]
    tex_path = None
    for c in candidates:
        if os.path.exists(c):
            tex_path = c
            break

    if not tex_path:
        return (128, 128, 128), 0.0, "未找到贴图"

    try:
        im = Image.open(tex_path).convert("RGB")
        im.thumbnail((128, 128))
        pixels = list(im.getdata())
        
        valid_rgb = [(r, g, b) for r, g, b in pixels if (r + g + b > 36)]
        if not valid_rgb:
            valid_rgb = pixels

        avg_r = sum(p[0] for p in valid_rgb) // len(valid_rgb)
        avg_g = sum(p[1] for p in valid_rgb) // len(valid_rgb)
        avg_b = sum(p[2] for p in valid_rgb) // len(valid_rgb)

        h, s, v = colorsys.rgb_to_hsv(avg_r / 255.0, avg_g / 255.0, avg_b / 255.0)
        hue_deg = round(h * 360.0, 1)

        if s < 0.06:
            if v < 0.25:
                cat = "黑色/铁黑"
            elif v > 0.75:
                cat = "白色/素白"
            else:
                cat = "灰色/鼠色"
        elif 230 <= hue_deg <= 340:
            cat = "紫色/紫紺/紫威 (细川专属)"
        elif (340 < hue_deg <= 360) or (0 <= hue_deg < 22):
            cat = "红色/朱赤 (山名)"
        elif 22 <= hue_deg < 50:
            cat = "橙色/柿色/茶褐 (六角)"
        elif 50 <= hue_deg < 75:
            cat = "黄色/金黄 (朝仓)"
        elif 75 <= hue_deg < 170:
            cat = "绿色/若草 (大内)"
        elif 170 <= hue_deg < 230:
            cat = "蓝色/浅葱/绀青 (越中神保)"
        else:
            cat = "杂色/中立"

        return (avg_r, avg_g, avg_b), hue_deg, cat
    except Exception as e:
        return (128, 128, 128), 0.0, f"解析异常:{e}"

def audit_palette():
    mat_to_tex = build_material_texture_map()
    mesh_to_mat = build_mesh_material_map()

    items_py = os.path.join(BASE_DIR, "onr_items.py")
    with open(items_py, "r", encoding="utf-8") as f:
        text = f.read()

    parsed_items = re.findall(
        r'\[\"([a-z0-9_]+)\",\s*\"([^\"]+)\",\s*\[\(\'([^\']+)\',\s*0\)\],',
        text
    )

    results = []
    print("=== [Palette Audit] 开始审计装备漫反射贴图色调 ===")

    for item_id, item_name, mesh_name in parsed_items:
        if any(k in item_id for k in ["yoroi", "haramaki", "kosode", "hitatare"]):
            cat_type = "身体甲胄/衣服"
        elif any(k in item_id for k in ["kabuto", "eboshi", "kasa"]):
            cat_type = "头盔/帽子"
        elif any(k in item_id for k in ["waraji", "suneate", "kegutsu", "kyahan"]):
            cat_type = "靴子/腿甲"
        elif any(k in item_id for k in ["horse", "warhorse"]):
            cat_type = "战马"
        else:
            cat_type = "武器/其他"

        if cat_type not in ["身体甲胄/衣服", "头盔/帽子", "战马"]:
            continue

        mat_name = mesh_to_mat.get(mesh_name, mesh_name)
        tex_name = mat_to_tex.get(mat_name, mat_name)
        if not os.path.exists(os.path.join(TEX_DIR, tex_name + ".dds")):
            if os.path.exists(os.path.join(TEX_DIR, mesh_name + ".dds")):
                tex_name = mesh_name

        rgb, hue, color_cat = analyze_texture(tex_name)
        hex_color = f"#{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"
        results.append({
            "id": item_id,
            "name": item_name,
            "type": cat_type,
            "mesh": mesh_name,
            "tex": tex_name,
            "rgb": rgb,
            "hex": hex_color,
            "hue": hue,
            "color_cat": color_cat
        })

    report_path = os.path.join(BASE_DIR, "docs", "s4_palette_audit.md")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# S4 服饰甲胄色彩空间与色相审计表 (Palette Audit)\n\n")
        f.write("> **规范依据**：D12 真实脚本测算原则；通过 PIL 读取贴图像素平均 RGB 与 HSV 色相度数计算得出。\n\n")
        f.write("## 1. 颜色分类统计分布\n\n")
        cat_counts = {}
        for r in results:
            c = r["color_cat"]
            cat_counts[c] = cat_counts.get(c, 0) + 1
        f.write("| 色系分类 | 包含装备数 | 推荐对应势力定位 |\n")
        f.write("| :--- | :---: | :--- |\n")
        for c, cnt in sorted(cat_counts.items(), key=lambda x: -x[1]):
            f.write(f"| **{c}** | {cnt} | 参见势力特色配色规划 |\n")

        f.write("\n## 2. 细川高雅紫色装备清单 (Hosokawa Purple)\n\n")
        f.write("| 物品 ID | 显示名 | 类别 | 网格名 | 贴图文件 | 主色 Hex | 色相 (Hue) |\n")
        f.write("| :--- | :--- | :--- | :--- | :--- | :--- | :---: |\n")
        purple_items = [r for r in results if "紫色" in r["color_cat"] or "samuraiTrig4" in r["tex"] or "hoso" in r["mesh"] or "kosode_a" in r["id"]]
        for r in purple_items:
            f.write(f"| `{r['id']}` | {r['name']} | {r['type']} | `{r['mesh']}` | `{r['tex']}.dds` | `{r['hex']}` | {r['hue']}° |\n")

        f.write("\n## 3. 全量服饰/头盔色彩审计明细\n\n")
        f.write("| 物品 ID | 显示名 | 类别 | 主色 Hex | 色相 | 色系判定 |\n")
        f.write("| :--- | :--- | :--- | :--- | :---: | :--- |\n")
        for r in results:
            f.write(f"| `{r['id']}` | {r['name']} | {r['type']} | `{r['hex']}` | {r['hue']}° | {r['color_cat']} |\n")

    print(f"[PASS] 色彩审计完成，共统计 {len(results)} 件服饰甲胄，报告已保存至 {report_path}")

if __name__ == "__main__":
    audit_palette()
