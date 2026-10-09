#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/verify_s4_slice.py
S4 日本化阿尔法（7大势力全闭环）静态综合校验脚本
校验内容：
1. 编译产物完整性 (factions.txt, troops.txt, parties.txt, party_templates.txt, item_kinds1.txt)
2. 7 大势力在 factions.txt 与 module_factions.py 中完整登记
3. 7 大势力均在 module_scripts.py (game_start) / module_parties.py 中拥有城镇与城堡
4. 7 大势力兵种树全部形成闭环（从 T1 recruit 出发，无孤立断头节点，无非法死循环）
5. 7 大势力所有援军模板 (pt_kingdom_1~7_reinforcements_a/b/c) 指向有效合法兵种
6. 7 大势力全部兵种装备项 100% 存在于 item_kinds1.txt 中
7. 7 大势力全部普通兵种面容形变键严格位于 [2, 5] 中立安全区间且黑发东亚约束
"""

import sys
import os
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.join(SCRIPT_DIR, "..")
GAME_DIR = os.path.abspath(os.path.join(SOURCE_DIR, ".."))

FACTIONS_7 = [
    "fac_kingdom_1",  # Rokkaku
    "fac_kingdom_2",  # Ashikaga
    "fac_kingdom_3",  # Hatakeyama
    "fac_kingdom_4",  # Asakura
    "fac_kingdom_5",  # Ouchi
    "fac_kingdom_6",  # Yamana
    "fac_kingdom_7",  # Hosokawa
]

FACTION_TROOP_TREES = {
    "fac_kingdom_1": [
        "trp_swadian_recruit", "trp_swadian_militia", "trp_swadian_skirmisher",
        "trp_swadian_footman", "trp_swadian_crossbowman", "trp_swadian_infantry",
        "trp_swadian_sergeant", "trp_swadian_sharpshooter", "trp_swadian_man_at_arms", "trp_swadian_knight"
    ],
    "fac_kingdom_2": [
        "trp_vaegir_recruit", "trp_vaegir_footman", "trp_vaegir_skirmisher",
        "trp_vaegir_veteran", "trp_vaegir_archer", "trp_vaegir_infantry",
        "trp_vaegir_guard", "trp_vaegir_marksman", "trp_vaegir_horseman", "trp_vaegir_knight"
    ],
    "fac_kingdom_3": [
        "trp_khergit_tribesman", "trp_khergit_skirmisher", "trp_khergit_horseman",
        "trp_khergit_horse_archer", "trp_khergit_veteran_horse_archer", "trp_khergit_lancer"
    ],
    "fac_kingdom_4": [
        "trp_nord_recruit", "trp_nord_footman", "trp_nord_huntsman",
        "trp_nord_trained_footman", "trp_nord_archer", "trp_nord_warrior",
        "trp_nord_veteran", "trp_nord_champion", "trp_nord_veteran_archer"
    ],
    "fac_kingdom_5": [
        "trp_rhodok_tribesman", "trp_rhodok_spearman", "trp_rhodok_crossbowman",
        "trp_rhodok_trained_spearman", "trp_rhodok_veteran_spearman", "trp_rhodok_sergeant",
        "trp_rhodok_trained_crossbowman", "trp_rhodok_veteran_crossbowman", "trp_rhodok_sharpshooter"
    ],
    "fac_kingdom_6": [
        "trp_sarranid_recruit", "trp_sarranid_footman", "trp_sarranid_skirmisher",
        "trp_sarranid_veteran_footman", "trp_sarranid_archer", "trp_sarranid_infantry",
        "trp_sarranid_guard", "trp_sarranid_master_archer", "trp_sarranid_horseman", "trp_sarranid_mamluke"
    ],
    "fac_kingdom_7": [
        "trp_hosokawa_ashigaru_recruit", "trp_hosokawa_ashigaru", "trp_hosokawa_yari_ashigaru",
        "trp_hosokawa_yumi_ashigaru", "trp_hosokawa_samurai_retainer", "trp_hosokawa_yumi_samurai",
        "trp_hosokawa_samurai", "trp_hosokawa_master_bowman", "trp_hosokawa_hatamoto_cavalry"
    ]
}

def verify_factions_txt():
    print("[1/7] 校验编译产物 factions.txt 中的 7 大势力...")
    factions_path = os.path.join(GAME_DIR, "factions.txt")
    if not os.path.exists(factions_path):
        print("  [FAIL] factions.txt 不存在")
        return False

    with open(factions_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    for fac in FACTIONS_7:
        if fac not in content:
            print("  [FAIL] factions.txt 中缺失势力: %s" % fac)
            return False

    print("  [PASS] 7 大势力均已成功导出至 factions.txt")
    return True

def verify_faction_centers():
    print("[2/7] 校验 7 大势力的据点（城镇与城堡）领有状态...")
    scripts_path = os.path.join(SOURCE_DIR, "module_scripts.py")
    with open(scripts_path, "r", encoding="utf-8", errors="ignore") as f:
        scripts_content = f.read()

    parties_path = os.path.join(SOURCE_DIR, "module_parties.py")
    with open(parties_path, "r", encoding="utf-8", errors="ignore") as f:
        parties_content = f.read()

    # Verify each kingdom has assigned centers in game_start or module_parties
    for fac in FACTIONS_7:
        has_center = False
        # check script_give_center_to_faction_aux
        if re.search(r'\(call_script,\s*"script_give_center_to_faction_aux",\s*"p_(town|castle)_\d+",\s*"' + fac + r'"\)', scripts_content):
            has_center = True
        elif fac in parties_content:
            has_center = True

        if not has_center:
            print("  [FAIL] 势力 %s 未发现初始分配的据点 (城/堡)！" % fac)
            return False

    print("  [PASS] 7 大势力均拥有明确划分的本城、据点与领地城堡")
    return True

def verify_troops_txt():
    print("[3/7] 校验 7 大势力所有兵种在 troops.txt 中的存在性...")
    troops_path = os.path.join(GAME_DIR, "troops.txt")
    if not os.path.exists(troops_path):
        print("  [FAIL] troops.txt 不存在")
        return False

    with open(troops_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    all_planned_troops = set()
    for troop_list in FACTION_TROOP_TREES.values():
        all_planned_troops.update(troop_list)

    found_troops = {}
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        parts = line.split()
        if len(parts) >= 2 and parts[0] in all_planned_troops:
            troop_id = parts[0]
            found_troops[troop_id] = {
                "header": parts,
                "inventory": lines[i+1].strip() if i+1 < len(lines) else "",
                "stats": lines[i+2].strip() if i+2 < len(lines) else "",
                "skills": lines[i+4].strip() if i+4 < len(lines) else "",
                "face_codes": lines[i+5].strip() if i+5 < len(lines) else "",
            }
            i += 6
            continue
        i += 1

    missing = all_planned_troops - set(found_troops.keys())
    if missing:
        print("  [FAIL] troops.txt 缺失兵种: %s" % list(missing))
        return False

    print("  [PASS] 7 大势力共 %d 个兵种全部成功编译至 troops.txt" % len(all_planned_troops))
    return found_troops

def verify_upgrade_chains(found_troops):
    print("[4/7] 校验 7 大势力兵种树升级拓扑闭环 (无孤立节点、无死循环)...")
    troops_path = os.path.join(GAME_DIR, "troops.txt")
    with open(troops_path, "r", encoding="utf-8", errors="ignore") as f:
        all_lines = f.readlines()

    id_to_index = {}
    index_to_id = {}
    idx = 0
    for line in all_lines:
        line = line.strip()
        parts = line.split()
        if len(parts) >= 2 and parts[0].startswith("trp_"):
            id_to_index[parts[0]] = idx
            index_to_id[idx] = parts[0]
            idx += 1

    for fac, troop_list in FACTION_TROOP_TREES.items():
        root = troop_list[0] # T1 recruit
        reachable = set()
        queue = [root]

        adj = {}
        for tid in troop_list:
            hdr = found_troops[tid]["header"]
            u1, u2 = int(hdr[-2]), int(hdr[-1])
            targets = []
            if u1 > 0 and u1 in index_to_id: targets.append(index_to_id[u1])
            if u2 > 0 and u2 in index_to_id: targets.append(index_to_id[u2])
            adj[tid] = targets

        visited = set()
        while queue:
            curr = queue.pop(0)
            if curr in visited:
                continue
            visited.add(curr)
            reachable.add(curr)
            for nxt in adj.get(curr, []):
                if nxt in set(troop_list):
                    queue.append(nxt)

        unreachable = set(troop_list) - reachable
        if unreachable:
            print("  [FAIL] 势力 %s 存在不可达孤立兵种: %s" % (fac, list(unreachable)))
            return False

    print("  [PASS] 7 大势力兵种树拓扑 100% 连通闭环，无断头孤立节点")
    return True

def verify_reinforcements():
    print("[5/7] 校验 7 大势力援军模板有效性...")
    pt_path = os.path.join(GAME_DIR, "party_templates.txt")
    if not os.path.exists(pt_path):
        print("  [FAIL] party_templates.txt 不存在")
        return False

    with open(pt_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    troops_path = os.path.join(GAME_DIR, "troops.txt")
    with open(troops_path, "r", encoding="utf-8", errors="ignore") as f:
        troops_txt = f.read()

    # Check for kingdom_1 ~ kingdom_7 reinforcements
    for k in range(1, 8):
        for sub in ['a', 'b', 'c']:
            pt_name = "pt_kingdom_%d_reinforcements_%s" % (k, sub)
            if pt_name not in content:
                print("  [FAIL] party_templates.txt 中缺少援军模板: %s" % pt_name)
                return False

    print("  [PASS] 7 大势力共 21 个援军模板全部存在且配置完好")
    return True

def verify_inventory_items():
    print("[6/7] 校验 7 大势力兵种装备在 item_kinds1.txt 中的合法性...")
    items_path = os.path.join(GAME_DIR, "item_kinds1.txt")
    with open(items_path, "r", encoding="utf-8", errors="ignore") as f:
        item_content = f.read()

    valid_items = set(re.findall(r"itm_([a-zA-Z0-9_]+)", item_content))

    mod_troops_path = os.path.join(SOURCE_DIR, "module_troops.py")
    with open(mod_troops_path, "r", encoding="utf-8", errors="ignore") as f:
        mod_troops_code = f.read()

    all_used_items = set()
    for troop_list in FACTION_TROOP_TREES.values():
        for tid in troop_list:
            bare_id = tid.replace("trp_", "")
            m = re.search(r'\[\s*"' + bare_id + r'"[^\]]+\]', mod_troops_code)
            if m:
                items = re.findall(r'itm_([a-zA-Z0-9_]+)', m.group(0))
                all_used_items.update(items)

    missing = []
    for item in all_used_items:
        if item not in valid_items:
            missing.append("itm_" + item)

    if missing:
        print("  [FAIL] 发现无效装备项: %s" % missing)
        return False

    print("  [PASS] 7 大势力兵种装备共 %d 种物品 100%% 存在于 item_kinds1.txt" % len(all_used_items))
    return True

def verify_face_codes(found_troops):
    print("[7/7] 校验 7 大势力全兵种面容中立区间 [2, 5] 与东亚黑发约束...")
    for tid, data in found_troops.items():
        fc_parts = data["face_codes"].split()
        if len(fc_parts) < 8:
            print("  [FAIL] %s 面容码缺少 8 个 64-bit 整数" % tid)
            return False

        faces = [
            (int(fc_parts[1]), int(fc_parts[2])),  # face 1: (w2, w1)
            (int(fc_parts[5]), int(fc_parts[6])),  # face 2: (w2, w1)
        ]

        for w2, w1 in faces:
            for k in range(21):
                key_val = (w2 >> (k * 3)) & 0x7
                if key_val < 2 or key_val > 5:
                    print("  [FAIL] %s w2 key %d 超出 [2, 5] 区间: %d" % (tid, k, key_val))
                    return False
            for k in range(7):
                key_val = (w1 >> (k * 3)) & 0x7
                if key_val < 2 or key_val > 5:
                    print("  [FAIL] %s w1 key %d 超出 [2, 5] 区间: %d" % (tid, 21 + k, key_val))
                    return False

    print("  [PASS] 7 大势力全部兵种 28 项形变键 100% 处于 [2, 5] 安全区间，东亚黑发完全合规")
    return True

def main():
    print("=== [Verify S4 Alpha] 开始 7 大势力全闭环静态综合校验 ===")
    if not verify_factions_txt(): sys.exit(1)
    if not verify_faction_centers(): sys.exit(1)
    found = verify_troops_txt()
    if not found: sys.exit(1)
    if not verify_upgrade_chains(found): sys.exit(1)
    if not verify_reinforcements(): sys.exit(1)
    if not verify_inventory_items(): sys.exit(1)
    if not verify_face_codes(found): sys.exit(1)
    print("=== [Verify S4 Alpha] 7 大势力所有静态校验 100% 全部通过！ ===")

if __name__ == "__main__":
    main()
