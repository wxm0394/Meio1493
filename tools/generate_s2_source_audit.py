# -*- coding: utf-8 -*-
import re
import os

def parse_item_kinds(filepath):
    with open(filepath, 'r', encoding='latin-1') as f:
        lines = [l.strip() for l in f.readlines()]
    items = {}
    i = 2
    while i < len(lines):
        line = lines[i]
        if not line.startswith('itm_'):
            i += 1
            continue
        parts = line.split()
        itm_id = parts[0]
        name = parts[1]
        mesh_cnt = int(parts[3])
        mesh_idx = 4 + mesh_cnt * 2
        rest = parts[mesh_idx:]
        flags = int(rest[0])
        val = int(rest[2])
        wt = float(rest[4])
        head = int(rest[6]) if len(rest) > 6 else 0
        body = int(rest[7]) if len(rest) > 7 else 0
        leg = int(rest[8]) if len(rest) > 8 else 0
        diff = int(rest[9]) if len(rest) > 9 else 0
        items[itm_id] = {
            'name': name,
            'flags': flags,
            'val': val,
            'wt': wt,
            'head': head,
            'body': body,
            'leg': leg,
            'diff': diff,
        }
        i += 1
    return items

def main():
    onr_path = '/home/wxm/项目/mb_migration/mod_port/Onin no Ran/item_kinds1.txt'
    meio_path = '/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/item_kinds1.txt'

    onr_items = parse_item_kinds(onr_path)
    meio_items = parse_item_kinds(meio_path)

    # 44 ONR items in Meio
    onr_keys = [k for k in meio_items if k.startswith('itm_onr_')]
    
    # Sort in order of definition in onr_items.py
    with open('onr_items.py', 'r', encoding='utf-8') as f:
        onr_py = f.read()
    ordered_ids = ['itm_' + m for m in re.findall(r'\[\s*\"(onr_[^\"]+)\"', onr_py)]

    lines = [
        '# ONR 物品逐字段比对审计报告 (s2_onr_source_audit)\n',
        '> **核对范围**：44 款 Onin no Ran 移植装备（大铠、腹卷、直垂、小袖、乌帽子、兜、足具）',
        '> **比对维度**：逐字段核对 `[价格 | 重量 | 头防 | 身防 | 腿防 | 需求难度 | 标志位(flags)]`',
        '> **底座价格参照基准**（来自底座 0~874 序号 875 件原生装备统计）：',
        '> - 重型身甲 (身防 >= 50)：￥2558 ~ ￥9496（最高达 ￥10k+）',
        '> - 中型身甲 (身防 25~49)：￥352 ~ ￥3454',
        '> - 轻型便服 (身防 < 25)：￥1 ~ ￥500',
        '> - 重型头盔 (头防 >= 40)：￥340 ~ ￥1240',
        '> - 轻便头饰 (头防 10~39)：￥6 ~ ￥760',
        '> - 重型足具 (腿防 >= 20)：￥254 ~ ￥2770',
        '> - 轻型足具 (腿防 < 20)：￥1 ~ ￥174\n',
        '| 序号 | 物品 ID (`itm_`) | 判定 | 原 mod 值 [价/重/头/身/腿/难/flags] | 当前值 [价/重/头/身/腿/难/flags] | 字段差异说明（动态生成） | 底座同类装备价格参照 |',
        '|---|---|---|---|---|---|---|'
    ]

    field_names = [
        ('val', '价格', '￥'),
        ('wt', '重量', 'kg'),
        ('head', '头防', ''),
        ('body', '身防', ''),
        ('leg', '腿防', ''),
        ('diff', '难度', ''),
        ('flags', 'flags', '')
    ]

    for idx, mid in enumerate(ordered_ids, 1):
        cur = meio_items.get(mid)
        orig_id = mid.replace('itm_onr_', 'itm_')
        orig = onr_items.get(orig_id)
        if not orig or not cur:
            continue

        diff_list = []
        same_list = []
        for key, label, unit in field_names:
            o_val = orig[key]
            c_val = cur[key]
            if key == 'flags':
                if o_val != c_val:
                    diff_list.append('%s: %s -> %s' % (label, hex(o_val), hex(c_val)))
                else:
                    same_list.append(label)
            elif key == 'wt':
                if abs(o_val - c_val) > 0.01:
                    diff_list.append('%s: %.1f%s -> %.1f%s (Δ%+.1f)' % (label, o_val, unit, c_val, unit, c_val - o_val))
                else:
                    same_list.append(label)
            else:
                if o_val != c_val:
                    diff_list.append('%s: %s%s -> %s%s (Δ%+d)' % (label, unit, o_val, unit, c_val, c_val - o_val))
                else:
                    same_list.append(label)

        status = '一致' if len(diff_list) == 0 else '不同'
        
        # Format string
        orig_fmt = '￥%d / %.1fkg / 头%d 身%d 腿%d 难%d / %s' % (orig['val'], orig['wt'], orig['head'], orig['body'], orig['leg'], orig['diff'], hex(orig['flags']))
        cur_fmt = '￥%d / %.1fkg / 头%d 身%d 腿%d 难%d / %s' % (cur['val'], cur['wt'], cur['head'], cur['body'], cur['leg'], cur['diff'], hex(cur['flags']))

        # Dynamic explanation text
        explanation_parts = []
        if diff_list:
            explanation_parts.append('**差异项**：' + '；'.join(diff_list))
        if same_list:
            explanation_parts.append('**一致项**：' + '、'.join(same_list))
        explanation = '<br>'.join(explanation_parts)

        # Baseline reference range
        item_type = cur['flags'] & 0x000000ff
        if item_type == 13: # body
            if cur['body'] >= 50:
                ref_str = '重甲 (身防>=50): ￥2558 ~ ￥9496'
            elif cur['body'] >= 25:
                ref_str = '中甲 (身防25~49): ￥352 ~ ￥3454'
            else:
                ref_str = '轻服 (身防<25): ￥1 ~ ￥500'
        elif item_type == 12: # head
            if cur['head'] >= 40:
                ref_str = '重盔 (头防>=40): ￥340 ~ ￥1240'
            else:
                ref_str = '轻帽 (头防10~39): ￥6 ~ ￥760'
        elif item_type == 14: # foot
            if cur['leg'] >= 20:
                ref_str = '重腿 (腿防>=20): ￥254 ~ ￥2770'
            else:
                ref_str = '轻鞋 (腿防<20): ￥1 ~ ￥174'
        else:
            ref_str = '-'

        lines.append('| %d | `%s` | %s | %s | %s | %s | %s |' % (idx, mid, status, orig_fmt, cur_fmt, explanation, ref_str))

    with open('reports/s2_onr_source_audit.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('Generated reports/s2_onr_source_audit.md successfully.')

if __name__ == '__main__':
    main()
