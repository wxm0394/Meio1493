# -*- coding: utf-8 -*-
import sys, os

src_dir = os.path.dirname(os.path.abspath(__file__))

# -------------------------------------------------------------
# 1. 解析 Gekokujo 选定装备
# -------------------------------------------------------------
gk_path = '/home/wxm/GOG Games/Mount Blade Warband/game/Modules/gekokujo-1493/Code/Module_system 1.158'
sys.path.insert(0, gk_path)
for m in ['module_items', 'module_constants', 'header_items', 'ID_items']:
    if m in sys.modules: del sys.modules[m]

import module_items as gk_mi
import header_items as gk_hi

gk_targets = [
    'gekokujo_tachi_1', 'gekokujo_tachi_2', 'gekokujo_tachi_3', 'gekokujo_tachi_4', 'gekokujo_tachi_5',
    'gekokujo_nodachi_1', 'gekokujo_nodachi_2',
    'gekokujo_naginata_1', 'gekokujo_naginata_2', 'gekokujo_naginata_3', 'gekokujo_naginata_4',
    'gekokujo_yari_bamboo_1', 'gekokujo_fukuro_yari_1', 'gekokujo_fukuro_yari_2', 'gekokujo_su_yari_1',
    'gekokujo_yumi_1', 'gekokujo_yumi_2', 'gekokujo_yumi_3', 'gekokujo_yumi_4',
    'gekokujo_arrows_1', 'gekokujo_arrows_2',
    'gekokujo_kimono_1_1', 'gekokujo_kimono_1_2', 'gekokujo_kimono_1_3',
    'gekokujo_kimono_2_1', 'gekokujo_kimono_2_2', 'gekokujo_kimono_2_3', 'gekokujo_kimono_2_monk',
    'gekokujo_kimono_3_1', 'gekokujo_kimono_3_2', 'gekokujo_kimono_3_3',
    'gekokujo_jingasa_1', 'gekokujo_jingasa_2', 'gekokujo_jingasa_3', 'gekokujo_sugegasa_1'
]

gk_dict = {item[0]: item for item in gk_mi.items}
s2_items = []

for tid in gk_targets:
    if tid in gk_dict:
        item = list(gk_dict[tid])
        new_id = tid.replace('gekokujo_', 'gk_')
        item[0] = new_id
        # 保证带 itp_merchandise
        item[3] = item[3] | gk_hi.itp_merchandise
        s2_items.append(item)

print 'Loaded %d Gekokujo items.' % len(s2_items)

# 清理 sys.modules 并切回本目录
sys.path.remove(gk_path)
for m in ['module_items', 'module_constants', 'header_items', 'ID_items']:
    if m in sys.modules: del sys.modules[m]

sys.path.insert(0, src_dir)
import header_items as hi

# -------------------------------------------------------------
# 2. 解析 Onin no Ran 选定装备 (从 item_kinds1.txt)
# -------------------------------------------------------------
onr_txt = '/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Onin no Ran/item_kinds1.txt'
with open(onr_txt, 'r') as fp:
    onr_lines = fp.readlines()

onr_targets = [
    'itm_o_yoroi_a', 'itm_o_yoroi_b', 'itm_o_yoroi_c', 'itm_o_yoroi_d', 'itm_o_yoroi_e',
    'itm_o_yoroi_f', 'itm_o_yoroi_g', 'itm_o_yoroi_h', 'itm_o_yoroi_i', 'itm_o_yoroi_j',
    'itm_haramaki_dou_a', 'itm_haramaki_dou_b', 'itm_haramaki_dou_c', 'itm_haramaki_dou_d',
    'itm_haramaki_douo', 'itm_haramaki_dout_a', 'itm_haramaki_dout_b',
    'itm_hitatare',
    'itm_kosode_a', 'itm_kosode_b', 'itm_kosode_c', 'itm_kosode_d', 'itm_kosode_e', 'itm_kosode_f',
    'itm_coarse_kosode_a', 'itm_coarse_kosode_b', 'itm_coarse_kosode_c',
    'itm_samurai_eboshi', 'itm_ori_eboshi', 'itm_tateage_eboshi', 'itm_tachi_eboshi', 'itm_happuri_eboshi',
    'itm_kasa_jikoro_kabuto', 'itm_kasa_jikoro_kabuto_2', 'itm_kasa_jikoro_kabuto_3', 'itm_kasa_jikoro_kabuto_4', 'itm_kasa_jikoro_kabuto_5',
    'itm_kote_a', 'itm_kote_b'
]

onr_count = 0
for line in onr_lines:
    parts = line.strip().split()
    if len(parts) >= 10 and parts[0] in onr_targets:
        itm_raw_id = parts[0]
        name = parts[1].replace('_', ' ')
        plural = parts[2]
        num_meshes = int(parts[3])
        mesh_list = []
        idx = 4
        for _ in range(num_meshes):
            m_name = parts[idx]
            m_flag = int(parts[idx+1])
            mesh_list.append((m_name, m_flag))
            idx += 2
        flags = int(parts[idx])
        capabilities = int(parts[idx+1])
        value = int(parts[idx+2])
        modifier_bits = int(parts[idx+3])
        
        # 属性拆解
        weight_val = float(parts[idx+4])
        abundance_val = int(parts[idx+5])
        head_armor_val = int(parts[idx+6])
        body_armor_val = int(parts[idx+7])
        leg_armor_val = int(parts[idx+8])
        difficulty_val = int(parts[idx+9])
        hp_val = int(parts[idx+10])
        spd_val = int(parts[idx+11])
        shoot_spd_val = int(parts[idx+12])
        length_val = int(parts[idx+13])
        max_ammo_val = int(parts[idx+14])
        thrust_val = int(parts[idx+15])
        swing_val = int(parts[idx+16])
        
        # 编码属性 stats
        stats_val = (
            hi.weight(weight_val) |
            hi.head_armor(head_armor_val) |
            hi.body_armor(body_armor_val) |
            hi.leg_armor(leg_armor_val) |
            hi.difficulty(difficulty_val) |
            hi.hit_points(hp_val) |
            hi.spd_rtng(spd_val) |
            hi.weapon_length(length_val)
        )
        
        new_id = itm_raw_id.replace('itm_', 'onr_')
        flags = flags | hi.itp_merchandise
        
        item_entry = [
            new_id,
            name,
            mesh_list,
            flags,
            capabilities,
            value,
            stats_val,
            modifier_bits
        ]
        s2_items.append(item_entry)
        onr_count += 1

print 'Loaded %d Onin no Ran items.' % onr_count
print 'Total S2 items to export: %d' % len(s2_items)

# -------------------------------------------------------------
# 3. 输出为 meio_s2_items.py
# -------------------------------------------------------------
out_file = os.path.join(src_dir, 'meio_s2_items.py')
with open(out_file, 'w') as fp:
    fp.write("# -*- coding: utf-8 -*-\n")
    fp.write("# Auto-generated S2 Japanese items\n")
    fp.write("s2_items = %r\n" % s2_items)

print 'Written meio_s2_items.py successfully.'

# -------------------------------------------------------------
# 4. 挂接至 module_items.py (在 items_end 之前安全插入)
# -------------------------------------------------------------
items_file = os.path.join(src_dir, 'module_items.py')
with open(items_file, 'r') as fp:
    content = fp.read()

injection_code = """
# === MEIO 1493: S2 JAPANESE ASSETS INJECTION ===
try:
    from meio_s2_items import s2_items
    items_end_index = -1
    for i in range(len(items)-1, -1, -1):
        if items[i][0] == "items_end":
            items_end_index = i
            break
    if items_end_index >= 0:
        items[items_end_index:items_end_index] = s2_items
    else:
        items.extend(s2_items)
except Exception as e:
    print "Warning: Failed to inject meio_s2_items:", e
# === END MEIO 1493 INJECTION ===
"""

if '# === MEIO 1493: S2 JAPANESE ASSETS INJECTION ===' not in content:
    target_needle = '    from modmerger import modmerge\n'
    if target_needle in content:
        content = content.replace(target_needle, injection_code + '\n' + target_needle)
        with open(items_file, 'w') as fp:
            fp.write(content)
        print 'Injected S2 items into module_items.py before modmerge.'
    else:
        print 'Error: modmerger hook not found in module_items.py!'
else:
    print 'Injection hook already present in module_items.py.'

