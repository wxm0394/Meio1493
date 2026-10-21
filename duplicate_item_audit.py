# -*- coding: utf-8 -*-
import ast, sys, re
from collections import defaultdict

SOURCE_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Meio1493_source"
CNS_FILE = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/languages/cns/item_kinds.csv"

FILE_VAR_MAP = {
    "module_items.py": ["items"],
    "onr_items.py": ["onr_items"],
    "incoming_items.py": ["incoming_items"],
    "tools/incoming_items.py": ["incoming_items"],
    "module_items_bushi.py": ["bushi_items"],
    "module_items_shogunrp.py": [
        "shogunrp_t0_1_items", "shogunrp_t0_2_items", "shogunrp_t0_3_items",
        "shogunrp_hyakki_yagyo_items",
    ],
    "tournament_items.py": ["tournament_items"],
    "opensource_new_items.py": ["opensource_new_items"],
    "module_items_t0_sundries_and_arrows.py": ["gde_t0_items"],
    "douran_items.py": ["douran_items"],
    "module_items_gde_650_catalog.py": [
        "gde_horses", "gde_horo_and_tessen", "gde_nobori_banners",
        "gde_armors", "gde_kabuto",
    ],
    "module_items_kengeki.py": ["kengeki_items"],
}

def load_chinese(path):
    t = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "|" in line:
                parts = line.split("|", 1)
                key = parts[0]
                if key.startswith("itm_"):
                    t[key[4:]] = parts[1]
    return t

def extract_list(tree, var_name):
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and tgt.id == var_name:
                    if isinstance(node.value, (ast.List, ast.Tuple)):
                        return node.value.elts
    return None

def parse_item(node):
    if not isinstance(node, (ast.List, ast.Tuple)) or len(node.elts) < 8:
        return None
    if not isinstance(node.elts[0], ast.Constant) or not isinstance(node.elts[1], ast.Constant):
        return None
    item_id = str(node.elts[0].value)
    item_name = str(node.elts[1].value)
    mesh_name = "N/A"
    if len(node.elts) > 2 and isinstance(node.elts[2], (ast.List, ast.Tuple)) and len(node.elts[2].elts) > 0:
        fm = node.elts[2].elts[0]
        if isinstance(fm, (ast.List, ast.Tuple)) and len(fm.elts) > 0:
            if isinstance(fm.elts[0], ast.Constant):
                mesh_name = str(fm.elts[0].value)
    value = 0
    weight = 0.0
    head_armor = 0.0
    body_armor = 0.0
    leg_armor = 0.0
    if len(node.elts) > 5 and isinstance(node.elts[5], ast.Constant):
        try:
            value = int(node.elts[5].value)
        except:
            pass
    if len(node.elts) > 6:
        stats_str = ast.unparse(node.elts[6]) if hasattr(ast, 'unparse') else ""
        for m in re.finditer(r'(\w+)\(([^)]+)\)', stats_str):
            try:
                sv = float(m.group(2).split(',')[0])
            except:
                sv = 0.0
            sn = m.group(1)
            if sn == 'weight': weight = sv
            elif sn == 'head_armor': head_armor = sv
            elif sn == 'body_armor': body_armor = sv
            elif sn == 'leg_armor': leg_armor = sv
    return {"id": item_id, "name": item_name, "mesh": mesh_name,
            "value": value, "weight": weight, "head_armor": head_armor,
            "body_armor": body_armor, "leg_armor": leg_armor}

def has_alpha_suffix(mesh):
    return bool(re.search(r'_[0-9a-zA-Z]+$', mesh))

def main():
    print("Loading Chinese translations...")
    cn = load_chinese(CNS_FILE)
    groups = defaultdict(list)
    total = 0
    for fname, vnames in FILE_VAR_MAP.items():
        fpath = f"{SOURCE_DIR}/{fname}"
        print(f"Parsing {fname}...")
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                src = f.read()
            tree = ast.parse(src, filename=fpath)
        except Exception as e:
            print(f"  ERROR: {e}")
            continue
        for vn in vnames:
            nodes = extract_list(tree, vn)
            if nodes is None:
                print(f"  Variable '{vn}' not found.")
                continue
            for node in nodes:
                item = parse_item(node)
                if item is None:
                    continue
                total += 1
                groups[item["name"]].append(item)
    print(f"Total items: {total}, Unique names: {len(groups)}")
    dups = {n: items for n, items in groups.items() if len(items) > 1}
    print(f"Duplicate groups: {len(dups)}")
    if not dups:
        print("No duplicates found!")
        return
    sd = sorted(dups.items(), key=lambda x: -len(x[1]))
    md = []
    md.append("# Duplicate Item Names Report (Meio1493)\n")
    md.append(f"**Total items scanned:** {total}\n")
    md.append(f"**Unique display names:** {len(groups)}\n")
    md.append(f"**Duplicate groups:** {len(dups)}\n")
    # Top 10
    md.append("\n## Top 10 Most Frequent Duplicate Names\n")
    md.append("| Rank | Display Name | Count | Item IDs |\n|------|-------------|-------|----------|\n")
    for i, (name, items) in enumerate(sd[:10], 1):
        ids = ", ".join(it["id"] for it in items[:8])
        if len(items) > 8:
            ids += f" (+{len(items)-8} more)"
        md.append(f"| {i} | {name} | {len(items)} | `{ids}` |\n")
    # Named armor section
    md.append("\n## 兵种装备重复项 (kataginu, jingasa, tatami, waraji, o-yoroi, etc.)\n")
    akeys = ["kataginu", "jingasa", "tatami", "waraji", "o-yoroi", "domaru", "kosode", "keikot", "samurai"]
    ndups = [(n, it) for n, it in sd if any(k in n.lower() for k in akeys)]
    if ndups:
        for name, items in ndups:
            md.append(f"\n### {name} ({len(items)} items)\n")
            md.append("| # | Key | Chinese | Mesh | Value | Weight | H | B | L | Notes |\n|---|-----|---------|------|-------|--------|---|---|---|-------|\n")
            for i, it in enumerate(items, 1):
                c = cn.get(it["id"], "N/A")
                mn = "Color depends on texture" if has_alpha_suffix(it["mesh"]) else it["mesh"]
                note = "suffix_mesh" if has_alpha_suffix(it["mesh"]) else ""
                md.append(f"| {i} | `{it['id']}` | {c} | {mn} | {it['value']} | {it['weight']} | {it['head_armor']} | {it['body_armor']} | {it['leg_armor']} | {note} |\n")
    else:
        md.append("_None found._\n")
    # Full list
    md.append("\n## Full Duplicate List\n")
    md.append("| Display Name | Chinese | Count | Item Keys |\n|-------------|---------|-------|----------|\n")
    for name, items in sd:
        c = cn.get(items[0]["id"], "N/A")
        ids = ", ".join(f"`{it['id']}`" for it in items)
        md.append(f"| {name} | {c} | {len(items)} | {ids} |\n")
    # Detailed
    md.append("\n## Detailed Breakdown\n")
    for name, items in sd:
        md.append(f"\n### `{name}` ({len(items)} items)\n")
        md.append("| # | Key | Chinese | Mesh | Value | W | HA | BA | LA |\n|---|-----|---------|------|-------|---|----|----|----|\n")
        for i, it in enumerate(items, 1):
            c = cn.get(it["id"], "N/A")
            mn = "Color depends on texture" if has_alpha_suffix(it["mesh"]) else it["mesh"]
            md.append(f"| {i} | `{it['id']}` | {c} | {mn} | {it['value']} | {it['weight']} | {it['head_armor']} | {it['body_armor']} | {it['leg_armor']} |\n")
    out = "/home/wxm/duplicate_item_names.md"
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"\nReport written to {out}")
    print(f"Duplicate groups: {len(dups)}")

if __name__ == "__main__":
    main()
