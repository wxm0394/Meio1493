# S3 Race & Face System Supplemental Audit (`s3_supplement`)

> **Note**: Partially superseded by `docs/s3_diff.md`. Kept for bit-width layout and topology reference.

## 1. 256-Bit Face Code Budget (`w3 w2 w1 w0`)
- `w3`: `hair` (bits 0–5, max 64), `beard` (6–11, max 64), `face_texture` (12–17, max 64), `hair_color` (24–29), `age` (30–35).
- `w2`: `morph_keys[0..20]` (3 bits each). `w1`: `morph_keys[21..41]` + 1 bit for `42`. `w0`: reserved zeros.

| Field | Bits | Max | Base | Gekokujo | Combined | Remaining | Usage % |
|---|---|---|---|---|---|---|---|
| Male hair | 6 | 64 | 21 | +15 | 36 | 28 | 56.25% |
| Female hair | 6 | 64 | 16 | +12 | 28 | 36 | 43.75% |
| Male face tex | 6 | 64 | 20 | +4 | 24 | 40 | 37.50% |
| Female face tex | 6 | 64 | 5 | +4 | 9 | 55 | 14.06% |
| Male beard | 6 | 64 | 23 | +0 | 23 | 41 | 35.94% |
| Female eyelashes | 6 | 64 | 2 | +0 | 2 | 62 | 3.12% |

## 2. Binary Head Mesh Comparison
Both base `corprus_female_head` (`misc.brf`) and Jouraku `FCO_corprus_female_head` (`new_faces_n_things.brf`) have identical topology: **824 base verts, 829 UV verts, 1,532 triangles, 0 rigging bones**. Base has 4 morph frames; Jouraku has 20 morph frames (strict superset).

## 3. Skin Pairing Parity & Troop Stats
- `skins[0]` ↔ `skins[2]` (male) and `skins[1]` ↔ `skins[3]` ↔ `skins[5]` (female) match 100%. Always append identically to paired skins.
- Across 1,712 troops (1,355 male / 357 female; 1,593 with face codes, 3,087 codes), appending at tail preserves all existing indices with 0 breakage.
- Automated guard `tools/guard_adult_system.py` checks `header_troops.py`, `module_skins.py`, `module_scripts.py`, and `module_mission_templates.py` (100% PASS).
