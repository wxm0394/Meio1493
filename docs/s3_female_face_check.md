# S3 Female Head Mesh & Face Texture Topology Check (`s3_female_face_check.md`)

> **Date**: 2026-10-08
> **Goal**: Compare Native/Gekokujo female head mesh against the base `corprus_female_head` and Jouraku `FCO_corprus_female_head` topology/UVs, diagnosing distortion and evaluating replacement textures.

## 1. Female Skin Declarations Comparison
| Metric | Gekokujo | Jouraku | Meio1493 (Current Base) |
|---|---|---|---|
| **Head Mesh** | `female_head` | `FCO_corprus_female_head` | `corprus_female_head` |
| **Base Type** | Native standard | Queens Blade / Corprus variant | Queens Blade / Corprus custom |
| **Morph Keys** | **28** | **21** | **4** (`Caucasian 1/2`, `Forehead`, `Post-Edit`) |
| **Face Textures** | 9 | 9 | 9 (5 base + 4 S3 Gekokujo) |

## 2. Streaming BRF Topology Matrix (`tools/verify_brf_heads.py`)
| Metric | Native `female_head` | Base `corprus_female_head` | Jouraku `FCO_corprus_female_head` |
|---|---|---|---|
| **Source File** | `CommonRes/meshes_face_gen.brf` | `Meio1493/Resource/misc.brf` | `Gekokujo - Jouraku/Resource/new_faces_n_things.brf` |
| **Mesh Offset** | `0x2E5FC` (189948) | `0x14FD52` (1375570) | `0x483920` (4733216) |
| **`num_verts`** | **234** | **824** | **824** |
| **Expanded verts / UVs (`vert_cnt`)** | **234** | **829** | **829** |
| **Triangles (`face_cnt`)** | **408** | **1532** | **1532** |
| **Morph frames (`morph_cnt`)** | **28** | **4** | **20** |

## 3. UV Compatibility Conclusion
- `female_head` (234 verts) vs. `corprus_female_head` / `FCO_corprus_female_head` (829 verts) are **incomparable / incompatible** (different topology).
- `corprus_female_head` and `FCO_corprus_female_head` share identical vertex/UV/triangle topology (824/829/1532).
