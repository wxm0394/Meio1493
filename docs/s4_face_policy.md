# S4 Face & Hair Color Policy Investigation and Plan

## 1. Investigation Findings

### 1.1 Bitmask Decode of Original Hosokawa Troop Face Codes
Initial S4 Phase B face codes:
- `japanese_man_face_1`: `0x000000010000000136db6db6db6db6db00000000000db6db0000000000000000`
- `japanese_man_face_2`: `0x00000007bf000001492492492492492400000000001249240000000000000000`

Decoding Block 0 (top 64 bits):
- **Face 1** (`0x0000000100000001`): `hair` (bits 0..5) = 1 (`man_hair_m`), `beard` (bits 6..11) = 0 (`beard_e`), `skin` (bits 12..17) = 0 (`manface_young_2`, **Caucasian youth face!**), `hair_color` (bits 24..29) = 0 (`0xffffffff`, **platinum blonde!**), `age` = 4.
- **Face 2** (`0x00000007bf000001`): `hair` = 1, `beard` = 0, `skin` = 0 (`manface_young_2`), `hair_color` = 63 (clamped to index 2 `0xff502a19`, brown), `age` = 30.

**Root cause**: `skin` was mistakenly set to `0` (Caucasian youth face), whose hair-color palette entry 0 is `0xffffffff`, producing blonde hair via multiply tinting.

### 1.2 Face Code, Skin & Random Walker Sampling Logic
1. `tf_male` binds `skins[0]`, `tf_female` binds `skins[1]`.
2. Engine samples uniformly per field between `face_code_1` and `face_code_2`. Locking both endpoints to `[20, 22]` guarantees 100% East Asian faces.
3. `hair_blonde.dds` is a **grayscale luminance base texture**, multiplied by the face texture's hair-color palette entry. Pure dark entries (`0xff171313`) render as true black hair.

### 1.3 Available East Asian Face Textures & Indices
- **Male (`skins[0]`, 23 textures total)**:
  - Native East Asian (3): index `8` `manface_asian1`, `9` `manface_asian2`, `10` `manface_asian3`
  - Gekokujo Japanese (3): index `20` `gekokujo_manface_asian1`, `21` `gekokujo_manface_asian2`, `22` `gekokujo_manface_asian3`
  - All 6 share hair-color palette `[0xff171313, 0xff007080c]` — **zero blonde/light entries**.
- **Female (`skins[1]`, 9 textures total)**:
  - East1135 East Asian female faces: indices `0–8` (`face_01`–`face_09`).

---

## 2. Plan: Lock East Asian Face & Black Hair via Face Codes (Zero `module_skins.py` Edits)
- **Red-line invariant**: Never alter `module_skins.py` structure, order, or count.
- **Fields**:
  - `skin` (bits 12..17): `[20, 22]` (Gekokujo Japanese male faces).
  - `hair_color` (bits 24..29): `0` (`0xff171313`) or `1` (`0xff007080c`).
  - `hair` (bits 0..5): `[21, 35]` (`gekokujo_man_hair_1`–`15`: sakayaki, chonmage, topknots).
  - 28 morph keys (Blocks 1 & 2): strictly inside `[2, 5]` (neutral 3–4).

## 3. Tiered Variants
- **Variant A (Ashigaru / early tiers)**: `japanese_man_face_ashigaru_1` / `_2` — age 6–18, beard 0, hair 21–28, skin 20–21, hair color 0–1.
- **Variant B (Samurai / Hatamoto)**: `japanese_man_face_samurai_1` / `_2` — age 20–38, beard 0–3, hair 28–35, skin 21–22, hair color 0–1.
