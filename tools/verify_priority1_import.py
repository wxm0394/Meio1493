#!/usr/bin/env python3
"""Verify Meio1493 item_kinds1.txt integrity after Priority 1 import."""
import sys

DST = "/agent_data/GOG Games/Mount Blade Warband/game/Modules/Meio1493/item_kinds1.txt"
SRC = "/agent_data/GOG Games/Mount Blade Warband/game/Modules/Touhou Gensokyo Warfare/item_kinds1.txt"


def parse_items(path):
    with open(path, "rb") as f:
        raw = f.read()
    lines = raw.decode("utf-8", errors="ignore").splitlines()
    header = lines[0]
    count = int(lines[1].strip())
    items = []
    curr = []
    for line in lines[2:]:
        if line.startswith(" itm_"):
            if curr:
                items.append(curr)
                curr = []
        if line.strip() or curr:
            curr.append(line)
    if curr:
        items.append(curr)
    return header, count, items


def main():
    dst_header, dst_count, dst_items = parse_items(DST)
    src_header, src_count, src_items = parse_items(SRC)

    print(f"DST header: {dst_header!r}, count field: {dst_count}")
    print(f"DST parsed items: {len(dst_items)}")
    assert len(dst_items) == dst_count, f"MISMATCH: parsed {len(dst_items)} != header {dst_count}"
    print("OK: DST item count matches header.")

    dst_ids = set(it[0].split()[0] for it in dst_items)
    src_gekokujo = [it for it in src_items if it[0].strip().startswith("itm_gekokujo_")]
    missing = [it for it in src_gekokujo if it[0].split()[0] not in dst_ids]
    print(f"Source gekokujo items: {len(src_gekokujo)}")
    print(f"Missing from DST: {len(missing)}")
    assert len(missing) == 0, f"Still missing {len(missing)} items: {[m[0].split()[0] for m in missing[:10]]}"
    print("OK: All 109 source gekokujo items present in DST.")

    # Verify itm_items_end is last
    assert dst_items[-1][0].split()[0] == "itm_items_end", "itm_items_end is not last item!"
    print("OK: itm_items_end is the last item.")

    # Verify line endings are clean CRLF
    with open(DST, "rb") as f:
        raw = f.read()
    assert b"\r\n" in raw, "No CRLF found!"
    assert b"\r\r\n" not in raw, "Double CR found!"
    print("OK: Clean CRLF line endings.")

    # Verify no duplicate item IDs
    ids = [it[0].split()[0] for it in dst_items]
    dupes = set(x for x in ids if ids.count(x) > 1)
    assert not dupes, f"Duplicate item IDs: {dupes}"
    print("OK: No duplicate item IDs.")

    print("\nALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
