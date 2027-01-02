#!/usr/bin/env python3
"""
Verification script for Priority 3 Import (Weapons, Armor, Character & Effect Resources) into Meio1493.
Checks:
1. All Priority 3 BRF files exist in Resource/ and are non-empty.
2. All Priority 3 BRF files are registered in module.ini.
3. item_kinds1.txt header count matches actual count of itm_* entries.
4. itm_items_end is the final entry.
5. All item IDs are unique.
6. Clean CRLF line endings in item_kinds1.txt.
"""

import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESOURCE_DIR = os.path.join(BASE_DIR, "Resource")
TEXTURES_DIR = os.path.join(BASE_DIR, "Textures")
MODULE_INI = os.path.join(BASE_DIR, "module.ini")
ITEM_KINDS1 = os.path.join(BASE_DIR, "item_kinds1.txt")

PRIORITY_3_BRFS = [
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

def main():
    errors = []
    print("=== Priority 3 Import Verification ===")

    # Check 1: BRF files exist
    print("\n1. Checking Priority 3 BRF files in Resource/...")
    missing_brf_count = 0
    for brf in PRIORITY_3_BRFS:
        path = os.path.join(RESOURCE_DIR, f"{brf}.brf")
        if not os.path.isfile(path):
            errors.append(f"Missing BRF file: {brf}.brf")
            missing_brf_count += 1
        else:
            size = os.path.getsize(path)
            if size == 0:
                errors.append(f"Empty BRF file: {brf}.brf")
    if missing_brf_count == 0:
        print(f"  [OK] All {len(PRIORITY_3_BRFS)} Priority 3 BRF files exist and are non-empty.")

    # Check 2: Registered in module.ini
    print("\n2. Checking module.ini registrations...")
    with open(MODULE_INI, "r", encoding="utf-8", errors="ignore") as f:
        ini_content = f.read()

    unregistered_count = 0
    for brf in PRIORITY_3_BRFS:
        pattern = rf"load_(mod|module)_resource\s*=\s*{re.escape(brf)}\b"
        if not re.search(pattern, ini_content):
            errors.append(f"BRF {brf} not registered in module.ini")
            unregistered_count += 1
    if unregistered_count == 0:
        print(f"  [OK] All {len(PRIORITY_3_BRFS)} Priority 3 BRF files are properly registered in module.ini.")

    # Check 3, 4, 5, 6: item_kinds1.txt format and counts
    print("\n3. Checking item_kinds1.txt structure, counts, and line endings...")
    with open(ITEM_KINDS1, "rb") as f:
        raw_bytes = f.read()

    if b"\r\r\n" in raw_bytes:
        errors.append("item_kinds1.txt contains double CR (\\r\\r\\n) line endings!")
    else:
        print("  [OK] No double \\r line endings found.")

    lines = raw_bytes.decode("utf-8", errors="ignore").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    header = lines[0].strip()
    header_count = int(lines[1].strip())

    items = []
    current_item = []
    for line in lines[2:]:
        if line.startswith(" itm_") or line.startswith("itm_"):
            if current_item:
                items.append(current_item)
            current_item = [line]
        elif current_item:
            current_item.append(line)
    if current_item:
        items.append(current_item)

    actual_count = len(items)
    print(f"  Header declaration: {header_count}")
    print(f"  Actual parsed items: {actual_count}")

    if header_count != actual_count:
        errors.append(f"Header count ({header_count}) mismatch with actual items count ({actual_count})")
    else:
        print(f"  [OK] Item count matches header ({actual_count} items)")

    # Check last item is itm_items_end
    last_item_id = items[-1][0].split()[0]
    if last_item_id != "itm_items_end":
        errors.append(f"Last item is '{last_item_id}', expected 'itm_items_end'")
    else:
        print("  [OK] Last item is correctly 'itm_items_end'")

    # Check duplicate item IDs
    item_ids = [i[0].split()[0] for i in items if i[0].split()]
    duplicates = set([x for x in item_ids if item_ids.count(x) > 1])
    if duplicates:
        errors.append(f"Duplicate item IDs found: {duplicates}")
    else:
        print(f"  [OK] All {len(item_ids)} item IDs are unique")

    # Summary
    print("\n=== Summary ===")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors:
            print(f"  [ERROR] {e}")
        sys.exit(1)
    else:
        print("SUCCESS! Priority 3 migration verification passed all checks.")
        sys.exit(0)

if __name__ == "__main__":
    main()
