#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
批量重命名重名物品显示名：给同组重复显示名追加编号（1, 2, 3...）。
只改显示名（第2字段），不动 ID、数值、贴图、mesh、顺序。
"""
from __future__ import print_function
import os
import re
import sys
import codecs
from collections import OrderedDict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ============================================================================
# 配置：需要扫描的物品定义文件
# ============================================================================
ITEM_FILES = [
    ("module_items.py",       "items",          52, 2511),
    ("onr_items.py",          "onr_items",      25, None),
    ("incoming_items.py",     "incoming_items", 17, None),
    ("opensource_new_items.py","opensource_new_items", 20, None),
    ("module_items_gde_650_catalog.py", "gde_all", 1, None),
    ("module_items_shogunrp.py","shogunrp",     1, None),
    ("douran_items.py",       "douran_items",  1,  None),
    ("module_items_bushi.py", "bushi_items",   20, None),
    ("module_items_kengeki.py","kengeki_items", 13, None),
    ("module_items_t0_sundries_and_arrows.py", "gde_t0_items", 7, None),
]

CNS_CSV = os.path.join(BASE_DIR, "languages", "cns", "item_kinds.csv")

ITEM_RE = re.compile(r'^\s*\[?\s*["\']([^"\']+)["\'],\s*["\'](.+?)["\'],')


def scan_item_files():
    items = []
    for filename, var_name, start_line, end_line in ITEM_FILES:
        filepath = os.path.join(BASE_DIR, filename)
        if not os.path.exists(filepath):
            print("[WARN] 文件不存在，跳过: {}".format(filename))
            continue
        with codecs.open(filepath, 'r', 'utf-8') as f:
            lines = f.readlines()
        for i, line in enumerate(lines):
            line_no = i + 1
            if start_line is not None and line_no < start_line:
                continue
            if end_line is not None and line_no > end_line:
                continue
            m = ITEM_RE.search(line)
            if m:
                item_id = m.group(1)
                display_name = m.group(2)
                if display_name in ('INVALID ITEM', 'items_end'):
                    continue
                items.append({
                    'item_id': item_id,
                    'display_name': display_name,
                    'filename': filename,
                    'line_no': line_no,
                    'filepath': filepath,
                    'line_text': line.rstrip('\n').rstrip('\r'),
                })
    return items

def find_duplicates(items):
    groups = OrderedDict()
    for item in items:
        name = item['display_name']
        if name not in groups:
            groups[name] = []
        groups[name].append(item)
    dup_groups = OrderedDict()
    for name, members in groups.items():
        if len(members) > 1:
            dup_groups[name] = members
    return dup_groups

def rename_display_name(old_name, number):
    return "{} {}".format(old_name, number)


def dry_run(dup_groups):
    total_groups = len(dup_groups)
    total_items = sum(len(members) for members in dup_groups.values())
    print("=" * 70)
    print("[Dry-Run] 重名物品显示名编号方案")
    print("=" * 70)
    print("重名组数: {}".format(total_groups))
    print("受影响物品: {} 件".format(total_items))
    print()
    sorted_groups = sorted(dup_groups.items(), key=lambda x: -len(x[1]))
    for i, (name, members) in enumerate(sorted_groups[:20], 1):
        print("--- 第 {:>2d} 组: \"{}\" (共 {} 件) ---".format(i, name, len(members)))
        for j, m in enumerate(sorted(members, key=lambda x: x['item_id'])[:5], 1):
            print("  {} -> {} ({}:{})".format(
                m['display_name'],
                rename_display_name(m['display_name'], j),
                m['filename'],
                m['line_no']))
        if len(members) > 5:
            print("  ... 还有 {} 件，省略".format(len(members) - 5))
    if total_groups > 20:
        print("... (共 {} 组，仅展示前 20 组) ...".format(total_groups))
    print()
    print("=== Dry-Run 结束 ===")


def process_csv(dup_groups):
    """处理中文翻译 CSV: 为新的编号名追加翻译行"""
    csv_changes = 0
    if not os.path.exists(CNS_CSV):
        print("[INFO] CSV 文件不存在，跳过翻译处理")
        return 0
    with codecs.open(CNS_CSV, 'r', 'utf-8') as f:
        csv_lines = f.readlines()
    cn_translations = {}
    for line in csv_lines:
        line = line.strip()
        if not line or line.startswith(';'):
            continue
        parts = line.split('|', 1)
        if len(parts) == 2:
            name = parts[1]
            if name not in cn_translations:
                cn_translations[name] = name
    new_lines = list(csv_lines)
    for name, members in dup_groups.items():
        sorted_members = sorted(members, key=lambda x: x['item_id'])
        cn_name = cn_translations.get(name)
        for j, item in enumerate(sorted_members, 1):
            new_name = "{} {}".format(name, j)
            if cn_name is not None:
                new_cn = "{} {}".format(cn_name, j)
                csv_entry = "\n{}|{}".format(item['item_id'], new_cn)
                new_lines.append(csv_entry)
                csv_changes += 1
    with codecs.open(CNS_CSV, 'w', 'utf-8') as f:
        f.writelines(new_lines)
    return csv_changes


def actual_run(dup_groups):
    total_groups = 0
    total_items = 0
    file_changes = {}
    for name, members in dup_groups.items():
        total_groups += 1
        sorted_members = sorted(members, key=lambda x: x['item_id'])
        for j, item in enumerate(sorted_members, 1):
            total_items += 1
            new_name = rename_display_name(name, j)
            old_name = item['display_name']
            if old_name == new_name:
                continue
            fn = item['filename']
            if fn not in file_changes:
                file_changes[fn] = []
            # Replace: "id", "old_name", -> "id", "new_name",
            old_line = item['line_text']
            new_line = old_line.replace(
                '"{}", "{}"'.format(item['item_id'], old_name),
                '"{}", "{}"'.format(item['item_id'], new_name),
                1
            )
            file_changes[fn].append({
                'line_no': item['line_no'],
                'old_line': old_line,
                'new_line': new_line,
                'item_id': item['item_id'],
                'old_name': old_name,
                'new_name': new_name,
            })
    for fn in sorted(file_changes.keys()):
        changes = file_changes[fn]
        filepath = os.path.join(BASE_DIR, fn)
        print("[写入] {} ({} 处修改)".format(fn, len(changes)))
        for c in changes:
            print("  L{:>5d}: '{}' -> '{}'".format(
                c['line_no'], c['old_name'], c['new_name']))
        with codecs.open(filepath, 'r', 'utf-8') as f:
            lines = f.readlines()
        for c in reversed(changes):
            idx = c['line_no'] - 1
            if idx < len(lines):
                lines[idx] = c['new_line'] + '\n'
            else:
                print("  [WARN] 行号 {} 超出文件范围".format(c['line_no']))
        with codecs.open(filepath, 'w', 'utf-8') as f:
            f.writelines(lines)
    csv_changes = process_csv(dup_groups)
    print()
    print("=" * 70)
    print("完成: {} 组, {} 件物品已重命名".format(total_groups, total_items))
    if csv_changes > 0:
        print("CSV 翻译: {} 条新记录已追加".format(csv_changes))
    print("=" * 70)


def main():
    print("扫描物品定义文件...")
    all_items = scan_item_files()
    print("共扫描到 {} 件物品".format(len(all_items)))
    print()
    print("查找重名显示名...")
    dup_groups = find_duplicates(all_items)
    print("发现 {} 组重名".format(len(dup_groups)))
    print()
    if not dup_groups:
        print("未发现重名物品，任务结束。")
        return
    dry_run(dup_groups)
    print()
    response = raw_input("确认执行重命名? (yes/no): ").strip().lower()
    if response != 'yes':
        print("已取消。")
        return
    print()
    actual_run(dup_groups)


if __name__ == '__main__':
    main()