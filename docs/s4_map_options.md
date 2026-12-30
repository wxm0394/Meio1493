# S4 Japanese Overworld Map Options & Migration Feasibility

> **Goal**: Enforce D11 Zero-Calradia principle by selecting the best Japanese overworld map architecture for Meio1493.

## 1. Candidate Map Comparison

| Metric | Option A: Onin no Ran (ONR) | Option B: Gekokujo / Jouraku | Option C: Life50-Furinkazan |
| :--- | :--- | :--- | :--- |
| **Vertices** | **49,947** (ultra-high detail) | **20,549** (macro all-Japan) | ~**28,000** (mid-detail all-Japan) |
| **Coverage** | **Kinai & Chubu core** | **All Japan** (Tohoku to Kyushu) | **All Japan** (Honshu/Shikoku/Kyushu) |
| **1493 Fit** | **★★★★★** (Hosokawa/Yamana/Rokkaku/Asakura) | **★★★★☆** (fits Ouchi Saigoku) | **★★★★☆** |
| **Kyoto Detail** | Extreme (Mt. Hiei, Lake Biwa, Katsura) | Medium (crowded Kinai) | Medium-high |
| **Porting Effort** | Medium (need enclave workaround for Ouchi) | Easy (existing 120+ coords) | Medium |
| **Performance** | Good | Excellent | Good |

## 2. Migration Risks & Safeguards
1. Migrate `map.txt` together with terrain textures (`Textures/terrain_*.dds`).
2. Never swap `map.txt` without reprojecting `module_parties.py` coordinates (`tools/reproject_map_parties.py`) — otherwise towns fall into the sea.
3. Preserve passable river/strait fords across Seto Inland Sea, Kanmon Strait, and Lake Biwa.

## 3. Recommendation
- Prefer **Option B (Gekokujo / Jouraku)** as the all-Japan base so both Ouchi (west) and Jinbo (north) fit naturally; keep **Option A (ONR)** as an alternate Kinai-focused scenario option.
