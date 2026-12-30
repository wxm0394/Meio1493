# R3-4 Map Extent Measurement and Evaluation Report

## 0. User Requirement
The user drew a rectangle on a full map of Japan (`docs/map_frame.png`, pixel bounds `Y[174..223], X[196..245]`), explicitly stating: **frame bounds = Onin no Ran (ONR) map coverage area**.

Using game coordinates of known cities in ONR `parties.txt` paired with real-world latitude/longitude, this report covers five analyses.

---

## 1. Real-World Extent of the ONR Map

### 1.1 Coordinate Regression Method
Least-squares linear regression of ONR `(X, Y)` vs. real lat/lon using 10 anchor cities (`South_Kyoto`, `Himeji`, `Sakai`, `Nara`, `Otsu`, `Wakayama`, `Tsuruga`, `Hyogo`, `Obama`, `Hikone`):

```
Lat = 0.000550·X + (−0.004924)·Y + 34.9775
Lon = (−0.006193)·X + (−0.000940)·Y + 135.4718
```

> Residuals: latitude error ≤ 0.043°, longitude error ≤ 0.082° (max error toward Tsuruga).

### 1.2 Real-World Coordinates of Map Corners
| Corner | ONR Coords | Real Coords | Location |
|------|----------|----------|----------|
| SW | (−192.9, 196.1) | 33.91°N, 136.48°E | Eastern Kii Peninsula / Ise Bay |
| NW | (−192.9, −197.8) | 35.85°N, 136.85°E | Echizen / north of Tsuruga |
| NE | (196.1, −197.8) | 36.06°N, 134.44°E | North of Tajima / Tango |
| SE | (196.1, 196.1) | 34.12°N, 134.07°E | West of Harima / Awaji |
| **Center** | (0, 0) | **34.98°N, 135.47°E** | **Between Osaka and Kyoto** |

### 1.3 Coverage Area
| Metric | Value |
|------|------|
| Latitude span | 33.91°N–36.06°N (~2.15°, ≈239 km) |
| Longitude span | 134.07°E–136.85°E (~2.78°, ≈253 km) |
| Approximate area | ~60,000 km² |
| Scale | ~0.656 km/unit (avg, ±50% local deviation) |

### 1.4 Covered Historical Provinces
| Province | Modern Area | Coverage |
|--------|-------------|----------|
| Yamashiro | Kyoto | ✅ Core |
| Yamato | Nara | ✅ Core |
| Settsu | Northern Osaka | ✅ Core |
| Kawachi | SE Osaka | ✅ Core |
| Izumi | Southern Osaka | ✅ Core |
| Omi | Shiga | ✅ Core |
| Tanba | Western Kyoto Pref. | ✅ Core |
| Harima | Himeji | ✅ Core |
| Wakasa | Obama | ✅ Core |
| Tango | Miyazu | ✅ Core |
| Tajima | Izushi | ✅ Core |
| Iga | Ueno | ✅ Core |
| Kii | Wakayama | ⚠️ Northern part |
| Echizen | Fukui | ⚠️ Edge (Tsuruga inside) |
| Inaba | Tottori | ⚠️ Edge |
| Hoki | Yonago | ⚠️ Edge |
| Ise | Northern Mie | ⚠️ Edge |

---

## 2. Nine Factions vs. ONR Frame
| Faction | Core Provinces | Relation to Frame | Notes |
|------|----------|------------|------|
| **Hosokawa** | Settsu, Tanba, Yamashiro | ✅ **Inside** | Core fully inside |
| **Hatakeyama** | Kawachi, Yamato, Kii | ✅ **Inside** | Core fully inside |
| **Rokkaku** | Southern Omi | ✅ **Inside** | Core fully inside |
| **Yamana** | Tajima, Inaba, Hoki | ⚠️ **Inside/Edge** | Tajima inside; Inaba/Hoki on edge |
| **Asakura** | Echizen | ⚠️ **Edge** | Tsuruga inside; Ichijodani on edge/outside |
| **Ouchi** | Suo, Nagato, N. Kyushu | ❌ **Outside** | Yamaguchi, Shimonoseki completely outside |
| **Kyogoku/Jinbo** | Etchu, Hida | ❌ **Outside** | Hojutsu completely outside |
| **Ikki (Religious)** | Kaga / Kyoto | ⚠️ **Inside (scattered)** | Yamashina Hongan-ji inside; Kaga outside |
| **Ashikaga Shogunate** | Kyoto | ✅ **Inside** | — |

> **Key Issue**: With the ONR-bounded map, Ouchi and Kyogoku/Jinbo have **no core territory on the map**, requiring westward/northward expansion or dropping them as playable factions.

---

## 3. Minimum Inter-Town Distances & Kyoto Spacing

### 3.1 Top 10 Closest Pairs Globally
| Distance (units) | ≈ km | City A | City B |
|------------|------|--------|--------|
| 3.16 | 2.1 | South_Kyoto | East_Kyoto |
| 3.61 | 2.4 | South_Kyoto | West_Kyoto |
| 3.76 | 2.5 | West_Kyoto | North_Kyoto |
| 4.12 | 2.7 | West_Kyoto | East_Kyoto |
| 4.80 | 3.1 | North_Kyoto | East_Kyoto |
| 6.46 | 4.2 | South_Kyoto | North_Kyoto |
| 14.20 | 9.3 | South_Kyoto | Uji |
| 16.78 | 11.0 | West_Kyoto | Uji |
| 17.11 | 11.2 | East_Kyoto | Uji |
| 18.51 | 12.1 | Kakogawa | Akashi |

### 3.2 Kyoto to Neighboring Strongholds
| Distance (units) | ≈ km | From | To |
|------------|------|-----|-----|
| 14.20 | 9.3 | South_Kyoto | Uji |
| 19.28 | 12.6 | East_Kyoto | Otsu |
| 26.70 | 17.5 | South_Kyoto | Yodo |
| 35.95 | 23.6 | North_Kyoto | Enryaku-ji |
| 36.14 | 23.7 | South_Kyoto | Kameyama |

### 3.3 Design Takeaway
- ONR's 4 Kyoto quarters sit 3–6 units apart (~2–4 km), densely packed.
- Kyoto to first non-Kyoto site (Uji) is ~14 units (~9 km), preserving a "few minutes riding across Kyoto" feel.
- Minimum spacing between non-Kyoto sites is ~18 units (~12 km, Kakogawa–Akashi).
- **Takeaway**: If Meio1493 places 4 Kyoto nodes (Kamigyo, Shimogyo + 2 temples), 3–6 units spacing is a solid benchmark.

---

## 4. Westward Expansion to Northern Kyushu: Area & Vertex Estimate

### 4.1 Expansion Distance
| Metric | Value |
|------|------|
| Current ONR lon span | 134.07°E–136.85°E (2.78°, ≈253 km) |
| Expand west to Shimonoseki (130.95°E) | Add 3.12° (≈284 km) |
| Area increase | **+112%** (constant lat span) |

### 4.2 Vertex Estimates
| Option | Vertex Density | Estimated Total Vertices | Notes |
|------|----------|------------|------|
| **Full ONR density** | 0.33/sq unit | ~105,000 | ❌ Exceeds recommended engine cap of 80,000 |
| **ONR core + lower outer density** | Hybrid | ~70,000–75,000 | ⚠️ Near cap |
| **Full Meio1493 density** | 0.032/sq unit | ~25,000–30,000 | ✅ Safe but too sparse |
| **Balanced option** | High Kinai / mid outer | ~50,000–60,000 | ✅ Recommended |

### 4.3 Assumptions & Risks
- Assumes pure westward expansion with unchanged latitude span; covering N. Kyushu (Fukuoka, Moji) may require extending south.
- Maps above 80,000 vertices risk AI pathfinding slowdowns.
- Recommendation: **graded density** — high detail in Kinai core, lower triangle density in Chugoku/N. Kyushu, keeping total under 60,000.

---

## 5. World Map Editing Workflow

### 5.1 `map.txt` Format
```
49947                          ← vertex count N
-192.914856 -196.143433 1.500  ← vertex 1 X Y Z
-189.686157 -197.757782 1.500  ← vertex 2
...                            ← N lines total
99002                          ← face count M
0 0  3  0  1  224              ← terrain_code flags num_verts v1 v2 v3
0 0  3  0  224  223            ← face 2
...                            ← M lines total
```
`terrain_code`: 0=plain, 1=forest, 2=steppe/marsh, 3=sea, 4=river, 5=desert, 7=snow, 8=shore, 10=mountain, 11=deep forest, 12=estuary/marsh.

### 5.2 Editing Tools
| Tool | Purpose | Advantage |
|------|------|------|
| **Thorgrim Map Editor (TME)** | Visual vertex mesh editor | Drag elevation/terrain; import/export `map.txt` |
| **Text editor / Python scripts** | Batch transform coords/faces | Scaling, shifting, merging maps |
| **ModuleSystem** | Does not touch `map.txt` | Loaded directly at runtime |

### 5.3 Workflow
1. Generate/edit `map.txt` via TME or script
2. Update X, Y coordinates of all strongholds in `parties.txt`
3. Link strongholds to battle/visit scenes in `scenes.txt`
4. Launch game to test (no ModuleSystem compile needed)

### 5.4 Notes
- Recommended engine limit: **< 80,000 vertices**
- Faces ≈ vertices × 2
- Oversized maps slow AI pathfinding
- `terrain_code` directly governs travel speed and battle terrain templates
