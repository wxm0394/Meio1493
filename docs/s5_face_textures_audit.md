# Face Texture Color Hash Audit & Female Aged Dark-Skin Diagnosis (docs/s5_face_textures_audit.md)

## 1. Texture Content Hashes & Duplicate Screening

### Female Face Textures (9 East1135 Young + 1 Aged)
| Filename | Size | SHA256 (first 16) | Mean RGB | Weighted Luma | Group |
|---|---|---|---|---|---|
| `face_01.dds` | 512x512 | `4e06fcd9a2190f84` | (194.6, 150.8, 129.3) | 161.4 | Unique |
| `face_02.dds` | 512x512 | `3759f01284013ba0` | (198.7, 151.7, 130.0) | 163.3 | Unique |
| `face_03.dds` | 512x512 | `7fcc3abcb18fcf52` | (199.8, 153.5, 129.5) | 164.6 | Unique |
| `face_04.dds` | 512x512 | `803911957922d56e` | (190.3, 153.7, 141.3) | 163.2 | Unique |
| `face_05.dds` | 512x512 | `ea0cea8e084bf604` | (200.1, 155.4, 130.6) | 165.9 | Unique |
| `face_06.dds` | 512x512 | `6db9d08750630b77` | (204.7, 161.5, 142.5) | 172.3 | Unique |
| `face_07.dds` | 512x512 | `5c6bdb829b964952` | (191.1, 155.5, 143.1) | 164.8 | Unique |
| `face_08.dds` | 512x512 | `c26295ec4fb360ce` | (189.6, 157.9, 138.7) | 165.2 | Unique |
| `face_09.dds` | 512x512 | `a5d4c25ac15be622` | (190.0, 154.2, 141.9) | 163.5 | Unique |
| `face_01o.dds` | 512x512 | `2dc7c9ac5b33fe19` | **(86.7, 57.0, 44.5)** | **64.5** | **Severe dark outlier** |

- All 9 young female faces have distinct content hashes (0 duplicates); `face_01o.dds` is currently the sole shared aged texture.

---

## 2. Male Face Texture Color Distribution & Outliers (23 total)
| Index | Texture | SHA256 (12) | Mean RGB | Luma | Classification |
|---|---|---|---|---|---|
| 0 | `manface_young_2` | `e785b08707ef` | (178.1, 128.3, 92.7) | 139.1 | Fair |
| 1 | `manface_midage` | `bf0de6748882` | (184.0, 133.6, 93.1) | 144.0 | Fair |
| 2 | `manface_young` | `86e4243e6fa0` | (186.1, 136.8, 106.7) | 148.1 | Fair |
| 3 | `manface_young_3` | `f98bfd866b8b` | (199.8, 157.5, 126.7) | 166.7 | Very fair |
| 4 | `manface_7` | `1d5123071060` | (167.3, 131.7, 105.8) | 139.4 | Normal |
| 5 | `manface_midage_2` | `f7fd1e9fd0fe` | (193.7, 139.1, 117.7) | 152.9 | Fair |
| 6 | `manface_rugged` | `4292cc841443` | (157.6, 112.0, 95.6) | 123.8 | Rugged |
| 7 | **`manface_african`** | `d1aa9e40578f` | **(122.4, 85.6, 73.3)** | **95.2** | **Outlier (dark)** |
| 8 | `manface_asian1` | `bd4094cf2e09` | (197.9, 128.5, 85.3) | 144.3 | East Asian fair |
| 9 | `manface_asian2` | `74613b35d4fa` | (197.1, 130.6, 90.0) | 145.9 | East Asian fair |
| 10 | `manface_asian3` | `b93c209eca84` | (164.7, 90.9, 57.7) | 109.2 | Darker |
| 11 | `manface_mideast1` | `dc70eb8b1088` | (135.4, 88.1, 60.7) | 99.1 | Outlier (Mid-East) |
| 12 | `manface_mideast2` | `9523f325f8ef` | (148.7, 97.1, 76.6) | 110.2 | Mid-East dark |
| 13 | `manface_mideast3` | `b95e9503edf0` | (153.5, 108.7, 85.4) | 119.4 | Mid-East normal |
| 14 | **`manface_black1`** | `a1fd258bc449` | **(114.0, 63.7, 44.0)** | **76.5** | **Severe outlier (dark)** |
| 15 | **`manface_black2`** | `c50e13030b76` | **(132.1, 75.5, 56.8)** | **90.3** | **Outlier (dark)** |
| 16 | **`manface_black3`** | `0ce446b33036` | **(126.2, 73.3, 49.8)** | **86.4** | **Outlier (dark)** |
| 17 | `manface_white1` | `42ee47ee3f26` | (166.0, 118.6, 93.0) | 129.9 | Caucasian |
| 18 | `manface_white2` | `6c94149aa3b2` | (168.5, 119.7, 95.7) | 131.6 | Caucasian |
| 19 | `manface_white3` | `493ce14e8779` | (172.9, 124.0, 99.8) | 135.9 | Caucasian |
| 20 | `gekokujo_manface_asian1` | `83023a3c70f1` | (203.8, 131.5, 91.5) | 148.6 | Gekokujo Japanese fair |
| 21 | `gekokujo_manface_asian2` | `009070ba7a28` | (204.2, 129.5, 86.8) | 147.0 | Gekokujo Japanese fair |
| 22 | `gekokujo_manface_asian3` | `00c3bcb31f50` | (182.8, 120.3, 89.8) | 135.5 | Gekokujo Japanese yellow |

Indices 14 (`manface_black1`), 16 (`manface_black3`), 15 (`manface_black2`), and 7 (`manface_african`) are legacy Calradia textures causing the reported dark-skin outlier.

---

## 3. Current `skins` Index Mapping
- Female (`skins[1]` / `skins[3]`): indices 0–8 -> `face_01`–`face_09`.
- Male beards (`skins[0]`, 23 meshes): `[0: "beard_e", 1: "beard_d", 2: "beard_k", 3: "beard_l", 4: "beard_i", 5: "beard_j", 6: "beard_z", 7: "beard_m", 8: "beard_n", 9: "beard_y", 10: "beard_p", 11: "beard_o", 12: "beard_v", 13: "beard_f", 14: "beard_b", 15: "beard_c", 16: "beard_t", 17: "beard_u", 18: "beard_r", 19: "beard_s", 20: "beard_a", 21: "beard_h", 22: "beard_g"]`.

---

## 4. Root Cause of Female Aged Dark Skin (`Resource/meshes_face_gen2.brf`)
Every single one of the 9 female face materials (`face_01`–`face_09`, shader `faceshader`) sets **Slot 2 (aged/Diffuse2) = `face_01o`** (luma **64.5** vs. young **161.4–172.3**). Warband's `faceshader` linearly interpolates between Slot 1 and Slot 2 by character age, forcing every aging female face sharply darker.

## 5. Proposed Fixes (Plan Only)
- **Option A (emergency, zero new assets)**: patch `meshes_face_gen2.brf` so each `face_0N`'s Slot 2 points to `face_0N` (eliminates darkening; trade-off: no age wrinkles).
- **Option B (proper)**: author/source East Asian aged textures (`face_01_old`–`face_09_old`, luma 150–160).
- Note: clamping NPC ages helps fixed lords/ladies only, not random walkers or player creation — Option A is required as the primary fix.
