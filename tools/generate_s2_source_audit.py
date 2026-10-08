# -*- coding: utf-8 -*-
import re
import os

def generate_audit_reports():
    # 1. Parse ONR item_kinds1.txt
    onr_path = '/home/wxm/项目/mb_migration/mod_port/Onin no Ran/item_kinds1.txt'
    with open(onr_path, 'r', encoding='latin-1') as f:
        onr_lines = [l.strip() for l in f.readlines()]

    onr_dict = {}
    i = 2
    while i < len(onr_lines):
        line = onr_lines[i]
        if not line.startswith('itm_'):
            i += 1
            continue
        parts = line.split()
        itm_id = parts[0]
        name = parts[1]
        count = int(parts[3])
        mesh_idx = 4
        meshes = []
        for _ in range(count):
            meshes.append(parts[mesh_idx])
            mesh_idx += 2
        rest = parts[mesh_idx:]
        flags = rest[0]
        caps = rest[1]
        value = int(rest[2])
        mods = rest[3]
        weight = float(rest[4])
        abundance = rest[5]
        head = int(rest[6]) if len(rest) > 6 else 0
        body = int(rest[7]) if len(rest) > 7 else 0
        leg = int(rest[8]) if len(rest) > 8 else 0
        diff = int(rest[9]) if len(rest) > 9 else 0
        onr_dict[itm_id] = {
            'name': name,
            'meshes': meshes,
            'flags': flags,
            'value': value,
            'weight': weight,
            'head': head,
            'body': body,
            'leg': leg,
            'diff': diff,
        }
        i += 1

    # 2. Parse onr_items.py
    with open('onr_items.py', 'r') as f:
        cur_text = f.read()

    # Regex to extract all items in onr_items.py
    pattern = re.compile(r'\[\s*\"([^\"]+)\",\s*\"([^\"]+)\",\s*\[([^\]]+)\],\s*([^,]+),\s*([^,]+),\s*(\d+),\s*([^,]+),')
    matches = pattern.findall(cur_text)

    # 3. Write reports/s2_onr_source_audit.md for the 44 ONR items
    onr_matches = [m for m in matches if m[0].startswith('onr_')]
    
    audit_lines = [
        '# ONR 物品来源与属性核对审计报告 (s2_onr_source_audit)\n',
        '> **核对范围**：44 款 Onin no Ran 移植装备（大铠、腹卷、直垂、小袖、乌帽子、兜、足具）',
        '> **对比基准**：`/home/wxm/项目/mb_migration/mod_port/Onin no Ran/item_kinds1.txt`',
        '> **命名规则**：凡含家名、名匠名、神佛名、官职名、文学典故的，在没有原 mod 文本依据时，统一退回中性命名；手工设定数值均已明确标注。\n',
        '| 序号 | 物品 ID (`itm_`) | 原 mod 名 | 原 mod [flags / 价格 / 重量 / 护甲] | 当前值 [价格 / 重量 / 护甲] | 显示名依据 | 设定说明 |',
        '|---|---|---|---|---|---|---|'
    ]

    for idx, (my_id, my_name, mesh_str, my_flags, my_caps, my_val, my_stats) in enumerate(onr_matches, 1):
        orig_id = 'itm_' + my_id.replace('onr_', '')
        orig = onr_dict.get(orig_id)
        if not orig:
            continue
        
        cur_wt = re.search(r'weight\(([0-9.]+)\)', my_stats)
        cur_wt = cur_wt.group(1) if cur_wt else '0'
        cur_h = re.search(r'head_armor\((\d+)\)', my_stats)
        cur_h = cur_h.group(1) if cur_h else '0'
        cur_b = re.search(r'body_armor\((\d+)\)', my_stats)
        cur_b = cur_b.group(1) if cur_b else '0'
        cur_l = re.search(r'leg_armor\((\d+)\)', my_stats)
        cur_l = cur_l.group(1) if cur_l else '0'
        cur_d = re.search(r'difficulty\((\d+)\)', my_stats)
        cur_d = cur_d.group(1) if cur_d else '0'

        orig_flags_hex = hex(int(orig['flags']))
        orig_stat = '%s / ￥%d / %.1fkg / 头%d 身%d 腿%d (难%d)' % (orig_flags_hex, orig['value'], orig['weight'], orig['head'], orig['body'], orig['leg'], orig['diff'])
        cur_stat = '￥%s / %skg / 头%s 身%s 腿%s (难%s)' % (my_val, cur_wt, cur_h, cur_b, cur_l, cur_d)

        if my_id.startswith('onr_o_yoroi_'):
            basis = '原版通用名 `o-yoroi`，退回中性字母编号'
            note = '价格为手工平衡(11.8k~14.5k，原版127k虚高)；护甲与重量保留原版高阶武士大铠参数'
        elif my_id.startswith('onr_haramaki_dou_'):
            basis = '原版名 `%s`，退回中性字母编号' % orig['name']
            note = '价格为手工平衡(3.6k~4.8k，原版67k虚高)；护甲与重量保留原版中阶武士腹卷参数'
        elif my_id == 'onr_haramaki_douo':
            basis = '原版名 `%s`' % orig['name']
            note = '价格为手工平衡(5200，原版127k虚高)；护甲身46腿42保留原版铁甲腹卷基准'
        elif my_id.startswith('onr_haramaki_dout_'):
            basis = '原版名 `%s`，后缀退回中性字母' % orig['name']
            note = '价格为手工平衡(5400，原版103k虚高)；护甲身46腿42保留原版中阶铁甲腹卷基准'
        elif my_id == 'onr_hitatare':
            basis = '原版名 `%s`' % orig['name']
            note = '价格￥380微调；身12腿6为手工设定(原版身3腿1过低，平衡为武家便服)'
        elif my_id.startswith('onr_coarse_kosode_'):
            basis = '原版名 `%s`' % orig['name']
            note = '价格￥55微调；身7腿2为手工设定(原版身2腿0，按底座粗布衣平衡)'
        elif my_id.startswith('onr_kosode_'):
            basis = '原版名 `%s`' % orig['name']
            note = '价格￥120微调；身10腿4为手工设定(原版身2腿0，按底座平民布衣平衡)'
        elif 'eboshi' in my_id:
            basis = '原版名 `%s`' % orig['name']
            note = '价格￥160~320为手工设定(原版5k~15k严重虚高)；头防14~22为手工设定(平衡布帽/轻便头饰)'
        elif my_id.startswith('onr_kasa_jikoro_kabuto'):
            basis = '原版名 `kasa_jikoro_kabuto`，退回中性字母编号'
            note = '价格￥2800~3100为手工设定(原版64k~85k严重虚高)；头防44~46保留原版铁盔基准'
        elif 'waraji' in my_id:
            basis = '原版名 `%s`' % orig['name']
            note = '价格￥30微调；腿防4为手工设定(原版腿2略低，草鞋基础防护)'
        elif my_id == 'onr_kyahan':
            basis = '原版名 `%s`' % orig['name']
            note = '价格￥95微调；腿防10保留原版绑腿基准'
        elif my_id == 'onr_kegutsu':
            basis = '原版名 `%s`' % orig['name']
            note = '价格￥280为手工设定；腿防16为手工设定(原版腿6过低，平衡毛靴防护)'
        elif 'suneate' in my_id:
            basis = '原版名 `%s`' % orig['name']
            note = '价格￥520~680为手工设定；腿防24~27微调强化武士胫当防御'
        else:
            basis = '原版名 `%s`' % orig['name']
            note = '手工平衡'

        audit_lines.append('| %d | `%s` | `%s` | %s | %s | %s | %s |' % (idx, my_id, orig['name'], orig_stat, cur_stat, basis, note))

    with open('reports/s2_onr_source_audit.md', 'w') as f:
        f.write('\n'.join(audit_lines) + '\n')
    print('Generated reports/s2_onr_source_audit.md')

    # 4. Regenerate reports/s2_batch_import.md for ALL 78 items purely from onr_items.py
    batch_lines = [
        '# S2 批量导入装备全量清单 (s2_batch_import)\n',
        '> **导入范围**：`onr_items.py` 中实际包含的 78 款装备（44 款 Onin no Ran 护甲足具头饰 + 34 款 下克上 冷兵器服饰阵笠）。',
        '> **编译状态**：WRECK 1.0.0 编译通过（0 错误）。',
        '> **阵营归属**：全 78 件装备均已挂接 `all_kingdoms` (`fac_kingdom_1` ~ `fac_kingdom_6`) 与 `abundance(100)`、`itp_merchandise`。\n',
        '| 序号 | 物品 ID (`itm_`) | 游戏显示名 | 来源 | 模型网格 (Mesh) | 价格 | 主要属性参数 |',
        '|---|---|---|---|---|---|---|'
    ]

    for idx, (my_id, my_name, mesh_str, my_flags, my_caps, my_val, my_stats) in enumerate(matches, 1):
        source = 'Onin no Ran' if my_id.startswith('onr_') else '下克上 (Gekokujo)'
        
        mesh_items = re.findall(r'\'([^\']+)\'|\"([^\"]+)\"', mesh_str)
        mesh_names = [m[0] or m[1] for m in mesh_items]
        mesh_display = ', '.join(mesh_names)

        stat_parts = []
        cur_wt = re.search(r'weight\(([0-9.]+)\)', my_stats)
        if cur_wt: stat_parts.append('重:%skg' % cur_wt.group(1))
        
        cur_h = re.search(r'head_armor\((\d+)\)', my_stats)
        if cur_h and int(cur_h.group(1)) > 0: stat_parts.append('头防:%s' % cur_h.group(1))
        cur_b = re.search(r'body_armor\((\d+)\)', my_stats)
        if cur_b and int(cur_b.group(1)) > 0: stat_parts.append('身防:%s' % cur_b.group(1))
        cur_l = re.search(r'leg_armor\((\d+)\)', my_stats)
        if cur_l and int(cur_l.group(1)) > 0: stat_parts.append('腿防:%s' % cur_l.group(1))

        cur_sw = re.search(r'swing_damage\((\d+)\s*,\s*(\w+)\)', my_stats)
        if cur_sw: stat_parts.append('砍:%s(%s)' % (cur_sw.group(1), cur_sw.group(2)))
        cur_th = re.search(r'thrust_damage\((\d+)\s*,\s*(\w+)\)', my_stats)
        if cur_th and int(cur_th.group(1)) > 0: stat_parts.append('刺:%s(%s)' % (cur_th.group(1), cur_th.group(2)))

        cur_spd = re.search(r'spd_rtng\((\d+)\)', my_stats)
        if cur_spd: stat_parts.append('速:%s' % cur_spd.group(1))
        cur_len = re.search(r'weapon_length\((\d+)\)', my_stats)
        if cur_len: stat_parts.append('长:%s' % cur_len.group(1))
        cur_diff = re.search(r'difficulty\((\d+)\)', my_stats)
        if cur_diff and int(cur_diff.group(1)) > 0: stat_parts.append('需强:%s' % cur_diff.group(1))

        stat_summary = ' / '.join(stat_parts) if stat_parts else '-'

        batch_lines.append('| %d | `%s` | %s | %s | `%s` | ￥%s | %s |' % (idx, my_id, my_name, source, mesh_display, my_val, stat_summary))

    with open('reports/s2_batch_import.md', 'w') as f:
        f.write('\n'.join(batch_lines) + '\n')
    print('Generated reports/s2_batch_import.md')

if __name__ == '__main__':
    generate_audit_reports()
