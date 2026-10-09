# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, ".")
import module_troops
import module_skins
from header_troops import tf_female
from collections import defaultdict

def decode_28_keys(fk):
    if not fk or fk == 0:
        return None
    w1 = (fk >> 64) & 0xFFFFFFFFFFFFFFFF
    w2 = (fk >> 128) & 0xFFFFFFFFFFFFFFFF
    
    # 21 keys from w2, 7 keys from w1
    keys_w2 = [(w2 >> (i * 3)) & 0x7 for i in range(21)]
    keys_w1 = [(w1 >> (i * 3)) & 0x7 for i in range(7)]
    all_keys = keys_w2 + keys_w1 # 28 keys
    return all_keys

skin_keys = module_skins.woman_face_keys
key_names = [k[4] for k in skin_keys]

female_troops = []
for t in module_troops.troops:
    if t[3] & tf_female:
        female_troops.append(t)

print "Total female troops:", len(female_troops)

key_stats = defaultdict(lambda: [0]*8) # key_idx -> count of values 0..7
troop_anomalies = []
valid_fk_count = 0

for t in female_troops:
    t_id = t[0]
    t_name = t[1]
    fk1 = t[-2]
    fk2 = t[-1]
    
    for fk_idx, fk in enumerate([fk1, fk2]):
        k_vals = decode_28_keys(fk)
        if not k_vals:
            continue
        valid_fk_count += 1
        for kid, val in enumerate(k_vals):
            key_stats[kid][val] += 1
            
        # Check for extreme combinations on sensitive keys:
        # kid 26: Mouth-Nose_Distance
        # kid 12: Eye_Depth
        # kid 20: Face_Ratio
        # kid 22: Chin_Size
        extremes = []
        if k_vals[26] in (0, 7): extremes.append("Mouth-Nose=%d" % k_vals[26])
        if k_vals[12] in (0, 7): extremes.append("Eye_Depth=%d" % k_vals[12])
        if k_vals[20] in (0, 7): extremes.append("Face_Ratio=%d" % k_vals[20])
        if k_vals[22] in (0, 7): extremes.append("Chin_Size=%d" % k_vals[22])
        if extremes:
            troop_anomalies.append((t_id, t_name, fk_idx+1, extremes, k_vals))

print "Valid female face keys parsed:", valid_fk_count
print "Troop face keys with extreme sensitive morphs:", len(troop_anomalies)

# Write full analysis to docs/s3_female_face_codes_analysis.md
with open("docs/s3_female_face_codes_analysis.md", "w") as f:
    f.write("# S3 女性面部代码 (Face Codes) 形变位解码与分布统计报告\n\n")
    f.write("## 1. 概览\n\n")
    f.write("- **女性兵种/英雄总数**：%d\n" % len(female_troops))
    f.write("- **有效非零面部代码总数**：%d\n" % valid_fk_count)
    f.write("- **存在极端形变特征的面部代码数**：%d\n\n" % len(troop_anomalies))
    
    f.write("## 2. 28 个形变键位 (Morph Keys) 取值分布统计\n\n")
    f.write("| 键位序号 | 形变键名称 | 0 (极小) | 1 | 2 | 3 (中性) | 4 | 5 | 6 | 7 (极大) | 均值 | 极端率 (0或7) |\n")
    f.write("|---|---|---|---|---|---|---|---|---|---|---|---|\n")
    for kid, name in enumerate(key_names):
        counts = key_stats[kid]
        total = sum(counts)
        if total == 0: continue
        avg = sum(val * counts[val] for val in range(8)) / float(total)
        ext_rate = (counts[0] + counts[7]) / float(total) * 100
        f.write("| %d | `%s` | %d | %d | %d | %d | %d | %d | %d | %d | %.2f | %.1f%% |\n" % (
            kid, name, counts[0], counts[1], counts[2], counts[3], counts[4], counts[5], counts[6], counts[7], avg, ext_rate
        ))
        
    f.write("\n## 3. 旧脸码在 28 键体系下的含义漂移与破相原因\n\n")
    f.write("1. **历史背景**：底座（Dickplomacy / Onin no Ran）女性面部代码原生采用 FCO 21 键或 Native 4 键结构。\n")
    f.write("2. **含义位移**：\n")
    f.write("   - 在旧体系下高位未使用的填充位（大量默认值 7 或 0），在 12th 的 28 键系统下被映射到了关键五官：\n")
    f.write("     - 键位 26 (`Mouth-Nose_Distance` 人中长度)\n")
    f.write("     - 键位 22 (`Chin_Size` 下巴大小)\n")
    f.write("     - 键位 20 (`Face_Ratio` 面部比例)\n")
    f.write("     - 键位 12 (`Eye_Depth` 眼睛深度)\n")
    f.write("   - 这导致部分女性 NPC（如未重置初始脸的领主夫人、酒馆女侍）直接拉满人中或下巴，呈现畸形外星人面容。\n\n")
    
    f.write("## 4. 优化方案设计（归一为中性 vs 限幅）——仅出方案，不修改代码\n\n")
    f.write("### 方案 A：敏感键位限幅方案 (Clamping to Safe Range [2, 5])——推荐\n")
    f.write("- **原理**：保留 NPC 原有脸部特征的大体走向（如圆脸、瘦脸），但将 28 个键位的取值严格约束在 `[2, 5]` 安全中性区间，切除 `0, 1`（过度收缩）与 `6, 7`（过度拉伸）的畸形极值。\n")
    f.write("- **优点**：千人千面依然保留，个性化五官不丢失，彻底杜绝外星人下巴或大额头。\n")
    f.write("- **实现逻辑**：针对 `troops.txt` / `module_troops.py` 中女性代码，若某键位值 `< 2` 调整为 `2`，若 `> 5` 调整为 `5`。\n\n")
    
    f.write("### 方案 B：全量归一为中性方案 (Reset to Neutral Baseline 3)\n")
    f.write("- **原理**：将所有女性兵种与 NPC 的全部 28 个形变键位直接置为默认中性值 `3` (`0b011`)。\n")
    f.write("- **优点**：100% 绝对美观、零畸形风险，完全展现 `female_head_diaochan` 的原始对称黄金比例脸型。\n")
    f.write("- **缺点**：所有女性 NPC 的骨架脸型变为同款标准脸，仅依靠 9 款贴图与发型区分。\n\n")
    
    f.write("## 5. 典型异常样本清单（Top 30）\n\n")
    f.write("| 兵种/人物 ID | 角色名称 | 代码序号 | 异常敏感特征 | 完整键位采样 |\n")
    f.write("|---|---|---|---|---|\n")
    for row in troop_anomalies[:30]:
        f.write("| `%s` | %s | fk%d | %s | `%s` |\n" % (
            row[0], row[1], row[2], ", ".join(row[3]), str(row[4][:10]) + "..."
        ))

print "Analysis report written to docs/s3_female_face_codes_analysis.md"
