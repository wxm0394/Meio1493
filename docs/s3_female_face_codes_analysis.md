# S3 女性面部代码 (Face Codes) 形变位解码与分布统计报告

## 1. 概览

- **女性兵种/英雄总数**：357
- **有效非零面部代码总数**：600
- **存在极端形变特征的面部代码数**：447

## 2. 28 个形变键位 (Morph Keys) 取值分布统计

| 键位序号 | 形变键名称 | 0 (极小) | 1 | 2 | 3 (中性) | 4 | 5 | 6 | 7 (极大) | 均值 | 极端率 (0或7) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | `Chin_Forward` | 369 | 18 | 25 | 69 | 24 | 30 | 8 | 57 | 1.61 | 71.0% |
| 1 | `Jaw_Width` | 369 | 30 | 26 | 58 | 24 | 25 | 6 | 62 | 1.58 | 71.8% |
| 2 | `Mouth_Width` | 372 | 19 | 7 | 51 | 40 | 25 | 29 | 57 | 1.74 | 71.5% |
| 3 | `Jaw_Position` | 367 | 28 | 17 | 55 | 27 | 32 | 66 | 8 | 1.58 | 62.5% |
| 4 | `Cheeks` | 370 | 33 | 18 | 63 | 19 | 28 | 64 | 5 | 1.49 | 62.5% |
| 5 | `Nose_Height` | 366 | 31 | 19 | 54 | 39 | 30 | 58 | 3 | 1.51 | 61.5% |
| 6 | `Nose_Width` | 372 | 10 | 44 | 66 | 22 | 23 | 9 | 54 | 1.55 | 71.0% |
| 7 | `Nose_Size` | 375 | 39 | 8 | 51 | 20 | 37 | 8 | 62 | 1.59 | 72.8% |
| 8 | `Nose_Bridge` | 373 | 20 | 23 | 47 | 41 | 15 | 27 | 54 | 1.64 | 71.2% |
| 9 | `Cheek_Bones` | 373 | 35 | 24 | 55 | 19 | 72 | 22 | 0 | 1.36 | 62.2% |
| 10 | `Eye_to_Eye_Dist` | 377 | 38 | 26 | 58 | 13 | 12 | 19 | 57 | 1.48 | 72.3% |
| 11 | `Eye_Shape` | 378 | 33 | 12 | 69 | 17 | 8 | 22 | 61 | 1.55 | 73.2% |
| 12 | `Eye_Depth` | 375 | 32 | 12 | 47 | 30 | 31 | 14 | 59 | 1.61 | 72.3% |
| 13 | `Eyelids` | 375 | 13 | 32 | 62 | 18 | 19 | 27 | 54 | 1.62 | 71.5% |
| 14 | `Eye_Width` | 375 | 27 | 14 | 55 | 23 | 31 | 72 | 3 | 1.53 | 63.0% |
| 15 | `Eyebrow_Position` | 375 | 31 | 9 | 53 | 19 | 17 | 42 | 54 | 1.67 | 71.5% |
| 16 | `Eyebrow_Height` | 376 | 21 | 16 | 57 | 37 | 21 | 18 | 54 | 1.60 | 71.7% |
| 17 | `Eyebrow_Shape` | 373 | 36 | 18 | 50 | 39 | 14 | 70 | 0 | 1.45 | 62.2% |
| 18 | `Face_Width` | 378 | 28 | 21 | 60 | 14 | 15 | 25 | 59 | 1.57 | 72.8% |
| 19 | `Face_Depth` | 380 | 28 | 13 | 62 | 33 | 7 | 23 | 54 | 1.54 | 72.3% |
| 20 | `Face_Ratio` | 378 | 43 | 19 | 50 | 25 | 10 | 15 | 60 | 1.49 | 73.0% |
| 21 | `Chin_Shape` | 384 | 42 | 11 | 52 | 27 | 27 | 3 | 54 | 1.43 | 73.0% |
| 22 | `Chin_Size` | 374 | 40 | 18 | 53 | 36 | 20 | 2 | 57 | 1.48 | 71.8% |
| 23 | `Nose_Shape` | 374 | 5 | 55 | 66 | 25 | 5 | 70 | 0 | 1.43 | 62.3% |
| 24 | `Eyebrow_Depth` | 374 | 46 | 13 | 67 | 31 | 4 | 60 | 5 | 1.35 | 63.2% |
| 25 | `Temple_Width` | 379 | 32 | 15 | 63 | 31 | 18 | 59 | 3 | 1.40 | 63.7% |
| 26 | `Mouth-Nose_Distance` | 373 | 42 | 28 | 58 | 23 | 21 | 54 | 1 | 1.33 | 62.3% |
| 27 | `Post-Edit` | 319 | 0 | 4 | 30 | 0 | 0 | 0 | 247 | 3.04 | 94.3% |

## 3. 旧脸码在 28 键体系下的含义漂移与破相原因

1. **历史背景**：底座（Dickplomacy / Onin no Ran）女性面部代码原生采用 FCO 21 键或 Native 4 键结构。
2. **含义位移**：
   - 在旧体系下高位未使用的填充位（大量默认值 7 或 0），在 12th 的 28 键系统下被映射到了关键五官：
     - 键位 26 (`Mouth-Nose_Distance` 人中长度)
     - 键位 22 (`Chin_Size` 下巴大小)
     - 键位 20 (`Face_Ratio` 面部比例)
     - 键位 12 (`Eye_Depth` 眼睛深度)
   - 这导致部分女性 NPC（如未重置初始脸的领主夫人、酒馆女侍）直接拉满人中或下巴，呈现畸形外星人面容。

## 4. 优化方案设计（归一为中性 vs 限幅）——仅出方案，不修改代码

### 方案 A：敏感键位限幅方案 (Clamping to Safe Range [2, 5])——推荐
- **原理**：保留 NPC 原有脸部特征的大体走向（如圆脸、瘦脸），但将 28 个键位的取值严格约束在 `[2, 5]` 安全中性区间，切除 `0, 1`（过度收缩）与 `6, 7`（过度拉伸）的畸形极值。
- **优点**：千人千面依然保留，个性化五官不丢失，彻底杜绝外星人下巴或大额头。
- **实现逻辑**：针对 `troops.txt` / `module_troops.py` 中女性代码，若某键位值 `< 2` 调整为 `2`，若 `> 5` 调整为 `5`。

### 方案 B：全量归一为中性方案 (Reset to Neutral Baseline 3)
- **原理**：将所有女性兵种与 NPC 的全部 28 个形变键位直接置为默认中性值 `3` (`0b011`)。
- **优点**：100% 绝对美观、零畸形风险，完全展现 `female_head_diaochan` 的原始对称黄金比例脸型。
- **缺点**：所有女性 NPC 的骨架脸型变为同款标准脸，仅依靠 9 款贴图与发型区分。

## 5. 典型异常样本清单（Top 30）

| 兵种/人物 ID | 角色名称 | 代码序号 | 异常敏感特征 | 完整键位采样 |
|---|---|---|---|---|
| `cstm_custom_troop_1_tier_1_0_0` | A1 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_1_tier_1_0_1` | A2 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_1_tier_1_0_2` | A3 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_1_tier_1_0_3` | A4 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_1_tier_1_0_4` | A5 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_1_tier_1_0_5` | A6 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_1_tier_1_0_6` | A7 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_1_tier_1_0_6` | A7 Troop | fk2 | Eye_Depth=7, Face_Ratio=7, Chin_Size=7 | `[7L, 7L, 7L, 6L, 6L, 6L, 7L, 7L, 7L, 5L]...` |
| `cstm_custom_troop_2_tiers_1_0_0` | A1 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_0_0` | A1 Troop | fk2 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_0_1` | A2 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_1_1` | B2 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_0_2` | A3 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_1_2` | B3 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_0_3` | A4 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_1_3` | B4 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_0_4` | A5 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_1_4` | B5 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_0_5` | A6 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_0_5` | A6 Troop | fk2 | Eye_Depth=7, Face_Ratio=7, Chin_Size=7 | `[7L, 7L, 7L, 6L, 6L, 6L, 7L, 7L, 7L, 5L]...` |
| `cstm_custom_troop_2_tiers_1_1_5` | B6 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_2_tiers_1_1_5` | B6 Troop | fk2 | Eye_Depth=7, Face_Ratio=7, Chin_Size=7 | `[7L, 7L, 7L, 6L, 6L, 6L, 7L, 7L, 7L, 5L]...` |
| `cstm_custom_troop_3_tiers_1_0_0` | A1 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_3_tiers_1_0_0` | A1 Troop | fk2 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_3_tiers_1_0_1` | A2 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_3_tiers_1_1_1` | B2 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_3_tiers_1_1_1` | B2 Troop | fk2 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_3_tiers_1_0_2` | A3 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_3_tiers_1_1_2` | B3 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
| `cstm_custom_troop_3_tiers_1_2_2` | C3 Troop | fk1 | Mouth-Nose=0, Eye_Depth=0, Face_Ratio=0, Chin_Size=0 | `[0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L, 0L]...` |
