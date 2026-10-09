# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import sys
import io
sys.path.insert(0, ".")
import module_troops
import module_skins

skin_keys = module_skins.woman_face_keys
key_names = [k[4] for k in skin_keys]

def decode_28_keys(fk):
    if not fk or fk == 0: return [0]*28
    w1 = (fk >> 64) & 0xFFFFFFFFFFFFFFFF
    w2 = (fk >> 128) & 0xFFFFFFFFFFFFFFFF
    keys_w2 = [(w2 >> (i * 3)) & 0x7 for i in range(21)]
    keys_w1 = [(w1 >> (i * 3)) & 0x7 for i in range(7)]
    return [int(x) for x in (keys_w2 + keys_w1)]

def get_bit_range(kid):
    if kid < 21:
        start = 128 + kid * 3
        end = start + 2
        return "bit [%d:%d]" % (start, end)
    else:
        j = kid - 21
        start = 64 + j * 3
        end = start + 2
        return "bit [%d:%d]" % (start, end)

targets = [
    # 领主夫人 12 位
    ('kingdom_1_lady_1', 'Lady Anna', '领主贵妇 (Lady)'),
    ('kingdom_1_lady_2', 'Lady Nelda', '领主贵妇 (Lady)'),
    ('knight_1_lady_3', 'Lady Bela', '领主贵妇 (Lady)'),
    ('knight_1_lady_4', 'Lady Elina', '领主贵妇 (Lady)'),
    ('kingdom_l_lady_5', 'Lady Constanis', '领主贵妇 (Lady)'),
    ('kingdom_1_lady_6', 'Lady Vera', '领主贵妇 (Lady)'),
    ('kingdom_1_lady_7', 'Lady Auberina', '领主贵妇 (Lady)'),
    ('kingdom_1_lady_8', 'Lady Tibal', '领主贵妇 (Lady)'),
    ('kingdom_1_lady_9', 'Lady Magar', '领主贵妇 (Lady)'),
    ('kingdom_1_lady_10', 'Lady Thedosa', '领主贵妇 (Lady)'),
    ('kingdom_1_lady_11', 'Lady Melisar', '领主贵妇 (Lady)'),
    ('kingdom_1_lady_12', 'Lady Irena', '领主贵妇 (Lady)'),
    # 同伴 3 位
    ('npc8', 'Matheld', 'NPC同伴 (Companion)'),
    ('npc11', 'Katrin', 'NPC同伴 (Companion)'),
    ('npc16', 'Klethi', 'NPC同伴 (Companion)'),
    # 酒馆女侍与平民 5 位
    ('town_3_tavernkeeper', 'Tavern Keeper (Praven)', '酒馆掌柜 (Tavern)'),
    ('town_6_tavernkeeper', 'Tavern Keeper (Suno)', '酒馆掌柜 (Tavern)'),
    ('town_7_tavernkeeper', 'Tavern Keeper (Tihr)', '酒馆掌柜 (Tavern)'),
    ('town_9_tavernkeeper', 'Tavern Keeper (Uxkhal)', '酒馆掌柜 (Tavern)'),
    ('prostitute', 'Prostitute', '女性平民 (Town/Civilian)')
]

troops_dict = {t[0]: t for t in module_troops.troops}

out = []
out.append("## 6. 20 位代表性女性 NPC 方案 A / B 改动明细对照表 (仅供评估，不改代码)\n\n")
out.append("> **抽样说明**：精选 12 位代表性阵营领主贵妇、全部 3 位女性同伴（马蒂尔德、凯特琳、克雷斯）、4 位城镇酒馆女掌柜及平民女角色。\n")
out.append("> **比特位定义规范**：\n")
out.append("> - 键位 0~20：位于 128 位字长高阶段 `w2`，对应比特位 `bit [128:130]` 至 `bit [188:190]`（各占 3 bits，`0b000`~`0b111`）\n")
out.append("> - 键位 21~27：位于 64 位字长中阶段 `w1`，对应比特位 `bit [64:66]` 至 `bit [82:84]`（各占 3 bits，`0b000`~`0b111`）\n")
out.append("> - **方案 A（敏感限幅 [2, 5]）**：保留原有面貌趋势，将 `< 2` 钳制为 2 (`0b010`)，`> 5` 钳制为 5 (`0b101`)，区间内 `[2, 5]` 保持原值不变。\n")
out.append("> - **方案 B（全量归一中性 3）**：所有 28 键直接重置为标准中性基准 3 (`0b011`)。\n\n")

out.append("### 6.1 抽样 20 位女性 NPC 方案 A 与方案 B 调整统计汇总\n\n")
out.append("| # | 角色 ID | 姓名 | 身份类别 | 原代码 16 进制 | 方案 A 调整键数 | 方案 A 调整比特数 | 方案 B 调整键数 | 方案 B 调整比特数 |\n")
out.append("|---|---|---|---|---|---|---|---|---|\n")

npc_details = []

for idx, (tid, tname, trole) in enumerate(targets, 1):
    t = troops_dict[tid]
    if tid.startswith('npc'):
        raw_fk = t[-2]
        fk_label = "fk1 (同伴专属代码)"
    else:
        raw_fk = t[-1] if t[-1] > 0xFF else t[-2]
        fk_label = "fk2 (角色主特征代码)" if t[-1] > 0xFF else "fk1 (基础代码)"
    
    orig_keys = decode_28_keys(raw_fk)
    
    mod_A_keys = []
    bits_A_count = 0
    keys_A = []
    for kid, val in enumerate(orig_keys):
        val_A = max(2, min(5, val))
        keys_A.append(val_A)
        if val_A != val:
            diff_bits = bin(val_A ^ val).count('1')
            mod_A_keys.append((kid, val, val_A, diff_bits))
            bits_A_count += diff_bits
            
    mod_B_keys = []
    bits_B_count = 0
    keys_B = []
    for kid, val in enumerate(orig_keys):
        val_B = 3
        keys_B.append(val_B)
        if val_B != val:
            diff_bits = bin(val_B ^ val).count('1')
            mod_B_keys.append((kid, val, val_B, diff_bits))
            bits_B_count += diff_bits
            
    out.append("| %d | `%s` | %s | %s | `0x%016x` | **%d / 28** | **%d bits** | **%d / 28** | **%d bits** |\n" % (
        idx, tid, tname, trole, raw_fk >> 64, len(mod_A_keys), bits_A_count, len(mod_B_keys), bits_B_count
    ))
    
    npc_details.append({
        'idx': idx, 'tid': tid, 'tname': tname, 'trole': trole, 'raw_fk': raw_fk,
        'fk_label': fk_label, 'orig_keys': orig_keys,
        'keys_A': keys_A, 'mod_A': mod_A_keys, 'bits_A': bits_A_count,
        'keys_B': keys_B, 'mod_B': mod_B_keys, 'bits_B': bits_B_count
    })

out.append("\n---\n\n")
out.append("### 6.2 抽样 20 位女性 NPC 逐人 28 形变键位对照详表\n\n")

for item in npc_details:
    out.append("#### %d. `%s` (%s - %s)\n\n" % (item['idx'], item['tid'], item['tname'], item['trole']))
    out.append("- **分析基准码**：%s = `0x%032x`\n" % (item['fk_label'], item['raw_fk']))
    out.append("- **方案 A 评估**：调整 %d 处键位（改动 %d 比特位），消除极限破相畸变，保留骨架微差\n" % (len(item['mod_A']), item['bits_A']))
    out.append("- **方案 B 评估**：调整 %d 处键位（改动 %d 比特位），完全重置为 3 号对称中性脸模\n\n" % (len(item['mod_B']), item['bits_B']))
    
    out.append("| 键位# | 形变键位名称 | 物理比特区间 | 改前原值 (二进制) | 方案 A 值 (限幅 [2,5]) | 方案 A 改动比特 | 方案 B 值 (中性3) | 方案 B 改动比特 |\n")
    out.append("|---|---|---|---|---|---|---|---|\n")
    
    for kid in range(28):
        kname = key_names[kid]
        brange = get_bit_range(kid)
        v_orig = item['orig_keys'][kid]
        v_A = item['keys_A'][kid]
        v_B = item['keys_B'][kid]
        
        orig_bin = "%03d" % int(bin(v_orig)[2:])
        
        if v_A == v_orig:
            desc_A = "`%d`" % v_A
            change_A = "-"
        else:
            desc_A = "**%d**" % v_A
            change_A = "`%s` -> `%s`" % (orig_bin, "%03d" % int(bin(v_A)[2:]))
            
        if v_B == v_orig:
            desc_B = "`%d`" % v_B
            change_B = "-"
        else:
            desc_B = "**%d**" % v_B
            change_B = "`%s` -> `%s`" % (orig_bin, "%03d" % int(bin(v_B)[2:]))
            
        out.append("| %d | `%s` | `%s` | `%d` (`%s`) | %s | %s | %s | %s |\n" % (
            kid, kname, brange, v_orig, orig_bin, desc_A, change_A, desc_B, change_B
        ))
    out.append("\n")

with io.open("docs/s3_female_face_codes_analysis.md", "r", encoding="utf-8") as f:
    orig_doc = f.read()

if "## 6. 20 位代表性女性 NPC" in orig_doc:
    orig_doc = orig_doc.split("## 6. 20 位代表性女性 NPC")[0]

final_doc = orig_doc.rstrip() + "\n\n" + "".join(out)

with io.open("docs/s3_female_face_codes_analysis.md", "w", encoding="utf-8") as f:
    f.write(final_doc)

print "s3_female_face_codes_analysis.md updated successfully, total characters:", len(final_doc)
