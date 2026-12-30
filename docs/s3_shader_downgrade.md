# S3 Shader Downgrade Fact Report (Shader Downgrade Report)

## 1. Core Facts
* **Symptom**: Half-face whiteout. Under the native 32-bit Linux OpenGL client, male lords (e.g., King Harlaus) and certain custom characters show blown-out pure-white specular highlights across one side of the face/neck.
* **Mitigation**: Downgraded to `faceshader` via length-prefixed binary replacement (`0x00000018 + "faceshader_high_specular"` -> `0x0000000A + "faceshader"`).
* **Root cause (unconfirmed)**: Likely missing/incomplete GLSL uniform support for Windows DirectX `faceshader_high_specular` in closed-source `mb_warband_linux`.

---

## 2. Affected Scope
- **Skins**: `man` (0) & `man_nude` (2), `woman` (1) & `woman_nude` (3), `undead` (4), `calfwoman` (5).
- **BRF files (84 total replacements)**:
  1. `Resource/early_load.brf` (58) — core male/female face materials
  2. `Resource/gk_gekokujo_faces.brf` (7) — Gekokujo Japanese face materials
  3. `Resource/gk_new_faces_n_things.brf` (11) — extended face materials
  4. `Resource/woman.brf` (6) — female-specific materials
  5. `Resource/man.brf` (1) — base male material
  6. `Resource/armours.brf` (1) — head/neck armor material

---

## 3. Rollback Capability
**Fully reversible per file**:
1. Extract single files from timestamped archive `snapshot_20261009_103048.tar` (e.g., `tar -xf snapshot_20261009_103048.tar Resource/gk_gekokujo_faces.brf`).
2. Reverse binary replacement (`faceshader` -> `faceshader_high_specular`) without shifting mesh or texture offsets.
