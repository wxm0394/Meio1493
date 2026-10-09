#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/verify_s4_slice.py
S4 细川家最小切片静态校验脚本
验证内容：
1. 升级链完整性与无环验证 (T1 -> T2 -> T3*2 -> T4*2 -> T5*2 -> T6)
2. 兵种装备项在 items.txt 中的存在性与有效性
3. 28 个形变键面容码全部处于中立安全区间 [2, 5]
4. 性别标志为男性 (tf_male, 即未设 tf_female)
5. 编译产物 troops.txt 与 factions.txt 中 kingdom_7 和 9 个兵种的完整导出
"""

import sys
import os
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.join(SCRIPT_DIR, "..")
GAME_DIR = os.path.abspath(os.path.join(SOURCE_DIR, ".."))

HOSOKAWA_TROOPS = [
    "trp_hosokawa_ashigaru_recruit",
    "trp_hosokawa_ashigaru",
    "trp_hosokawa_yari_ashigaru",
    "trp_hosokawa_yumi_ashigaru",
    "trp_hosokawa_samurai_retainer",
    "trp_hosokawa_yumi_samurai",
    "trp_hosokawa_samurai",
    "trp_hosokawa_master_bowman",
    "trp_hosokawa_hatamoto_cavalry",
]

EXPECTED_UPGRADES = {
    "trp_hosokawa_ashigaru_recruit": ["trp_hosokawa_ashigaru"],
    "trp_hosokawa_ashigaru": ["trp_hosokawa_yari_ashigaru", "trp_hosokawa_yumi_ashigaru"],
    "trp_hosokawa_yari_ashigaru": ["trp_hosokawa_samurai_retainer"],
    "trp_hosokawa_yumi_ashigaru": ["trp_hosokawa_yumi_samurai"],
    "trp_hosokawa_samurai_retainer": ["trp_hosokawa_samurai"],
    "trp_hosokawa_yumi_samurai": ["trp_hosokawa_master_bowman"],
    "trp_hosokawa_samurai": ["trp_hosokawa_hatamoto_cavalry"],
    "trp_hosokawa_master_bowman": [],
    "trp_hosokawa_hatamoto_cavalry": [],
}

def verify_troops_txt():
    print("[1/5] 校验编译产物 troops.txt...")
    troops_path = os.path.join(GAME_DIR, "troops.txt")
    if not os.path.exists(troops_path):
        print("  [FAIL] troops.txt 不存在: %s" % troops_path)
        return False

    with open(troops_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    found_troops = {}
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        parts = line.split()
        if len(parts) >= 2 and parts[0] in HOSOKAWA_TROOPS:
            troop_id = parts[0]
            # Warband troops.txt format:
            # Line 1: trp_id name plural flags scene reserved faction u1 u2
            troop_data = {
                "header": parts,
                "inventory": lines[i+1].strip() if i+1 < len(lines) else "",
                "stats": lines[i+2].strip() if i+2 < len(lines) else "",
                "skills": lines[i+4].strip() if i+4 < len(lines) else "",
                "face_codes": lines[i+5].strip() if i+5 < len(lines) else "",
            }
            found_troops[troop_id] = troop_data
            i += 6
            continue
        i += 1

    missing = set(HOSOKAWA_TROOPS) - set(found_troops.keys())
    if missing:
        print("  [FAIL] troops.txt 缺失兵种: %s" % list(missing))
        return False

    print("  [PASS] 全部 9 个细川家兵种已成功编译至 troops.txt")
    return found_troops

def verify_factions_txt():
    print("[2/5] 校验编译产物 factions.txt...")
    factions_path = os.path.join(GAME_DIR, "factions.txt")
    if not os.path.exists(factions_path):
        print("  [FAIL] factions.txt 不存在")
        return False

    with open(factions_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    if "fac_kingdom_7 Hosokawa_Clan" not in content and "fac_kingdom_7" not in content:
        print("  [FAIL] factions.txt 中未找到 fac_kingdom_7")
        return False

    print("  [PASS] fac_kingdom_7 已成功存在于 factions.txt")
    return True

def verify_upgrade_chain(found_troops):
    print("[3/5] 校验兵种树升级链拓扑...")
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

    for troop_id, expected_targets in EXPECTED_UPGRADES.items():
        data = found_troops[troop_id]
        hdr = data["header"]
        # Upgrades are last two numbers in header line
        u1, u2 = int(hdr[-2]), int(hdr[-1])
        actual_upgrades = []
        if u1 > 0 and u1 in index_to_id:
            actual_upgrades.append(index_to_id[u1])
        if u2 > 0 and u2 in index_to_id:
            actual_upgrades.append(index_to_id[u2])

        expected_set = set(expected_targets)
        actual_set = set(actual_upgrades)
        if expected_set != actual_set:
            print("  [FAIL] 兵种 %s 升级目标不匹配: 期望 %s, 实际 %s" % (troop_id, expected_targets, actual_upgrades))
            return False

    print("  [PASS] 升级链 100% 匹配预期 (T1 -> T2 -> T3*2 -> T4*2 -> T5*2 -> T6，无环无孤立)")
    return True

def verify_inventory_items(found_troops):
    print("[4/5] 校验兵种装备项存在性...")
    items_path = os.path.join(GAME_DIR, "item_kinds1.txt")
    with open(items_path, "r", encoding="utf-8", errors="ignore") as f:
        item_content = f.read()

    valid_items = set(re.findall(r"itm_([a-zA-Z0-9_]+)", item_content))

    mod_troops_path = os.path.join(SOURCE_DIR, "module_troops.py")
    with open(mod_troops_path, "r", encoding="utf-8", errors="ignore") as f:
        mod_troops_code = f.read()

    all_used_items = set()
    for m in re.finditer(r'\["hosokawa_[^\]]+\]', mod_troops_code):
        block = m.group(0)
        items = re.findall(r'itm_([a-zA-Z0-9_]+)', block)
        all_used_items.update(items)

    missing = []
    for item in all_used_items:
        if item not in valid_items:
            missing.append("itm_" + item)

    if missing:
        print("  [FAIL] 发现无效装备项: %s" % missing)
        return False

    print("  [PASS] 全部 %d 处装备项均合法且存在于 item_kinds1.txt" % len(all_used_items))
    return True

def verify_face_codes(found_troops):
    print("[5/5] 校验面容形变键中立区间 [2, 5] 与性别标志...")
    for troop_id, data in found_troops.items():
        # Flags in header: parts[3]
        flags = int(data["header"][3])
        if flags & 1:  # tf_female = 1
            print("  [FAIL] %s 设置了女性标志 tf_female" % troop_id)
            return False

        fc_parts = data["face_codes"].split()
        if len(fc_parts) < 8:
            print("  [FAIL] %s 面容码缺少 8 个 64-bit 整数: %s" % (troop_id, data["face_codes"]))
            return False

        # Two face codes, 4 64-bit words each: [w3, w2, w1, w0]
        faces = [
            (int(fc_parts[1]), int(fc_parts[2])),  # face 1: (w2, w1)
            (int(fc_parts[5]), int(fc_parts[6])),  # face 2: (w2, w1)
        ]

        for w2, w1 in faces:
            # keys 0..20 in w2 bits 0..62
            for k in range(21):
                key_val = (w2 >> (k * 3)) & 0x7
                if key_val < 2 or key_val > 5:
                    print("  [FAIL] %s w2 key %d 超出 [2, 5] 区间: %d" % (troop_id, k, key_val))
                    return False

            # keys 21..27 in w1 bits 0..20
            for k in range(7):
                key_val = (w1 >> (k * 3)) & 0x7
                if key_val < 2 or key_val > 5:
                    print("  [FAIL] %s w1 key %d 超出 [2, 5] 区间: %d" % (troop_id, 21 + k, key_val))
                    return False

    print("  [PASS] 全部 9 个兵种 28 个形变键严格位于 [2, 5] 安全中立区间，性别均为男性")
    return True

def main():
    print("=== [Verify S4 Slice] 开始细川家最小切片静态校验 ===")
    found = verify_troops_txt()
    if not found:
        sys.exit(1)
    if not verify_factions_txt():
        sys.exit(1)
    if not verify_upgrade_chain(found):
        sys.exit(1)
    if not verify_inventory_items(found):
        sys.exit(1)
    if not verify_face_codes(found):
        sys.exit(1)
    print("=== [Verify S4 Slice] 所有静态校验 100% 通过！ ===")

if __name__ == "__main__":
    main()
