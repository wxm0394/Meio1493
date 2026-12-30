# S4 Japanese Combat Animation Porting Plan & Adult System Protection (Animation Plan)

> **Goal**: Port slash/ready katana animations (matching Gekokujo) and yumi draw animations from *Gekokujo - Jouraku* without disturbing game stability or base system IDs.

---

## 1. Target Animation Analysis & Provenance

Comparing `actions.txt` and BRF libraries between *Gekokujo - Jouraku* and *Gekokujo*:

### 1.1 Yumi Bow Animations
- **Name**: `shcherbyna_yumi` (Author: Shcherbyna)
- **Characteristics**: Traditional kyudo diagonal hold, high draw, downward settle, decisive release.
- **Parameters**:
  - `ready_bow`: frames `0 53`, speed `2.100000`, flags `519 28707`
  - `release_bow`: frames `54 71`, speed `0.300000`, flags `3 0`
- **Source BRF**: `Resource/new_anims.brf` or `Resource/shcherbyna.brf`

### 1.2 Katana & Nodachi Combat Animations
- **Name**: Psiphoon's Japanese Katana Animations (Author: Psiphoon)
- **Characteristics**:
  - **Slash Right**: `katana_slashright_a` — wide side draw and crisp cut.
  - **Slash Left**: `katana_slashleft_current` — flowing diagonal return cut.
  - **Overswing Twohanded**: `katana_overswing_version3` — high overhead two-handed strike and grounded recovery.
- **Parameters**:
  - `ready_overswing_twohanded`: `0.380000 katana_overswing_version3 4 10 7 0`
  - `release_overswing_twohanded`: `0.440000 katana_overswing_version3 10 21 6 0`
  - `release_overswing_twohanded_continue`: `0.250000 katana_overswing_version3 21 24 2 0`
- **Source BRF**: `Resource/new_anims.brf` or `Resource/psiphoon.brf`

---

## 2. Protecting Adult System Animation Slots 503–514

### 2.1 Architectural Risk
- Triggers, menus, and scripts call animations by integer ID (e.g., `anim_female_fucker`). The 12 critical adult animations occupy slots **503–514** in `ID_animations.py`.
- Inserting new entries mid-list shifts all subsequent IDs by `+N`, causing wrong animations or immediate CTD on scene entry.

### 2.2 Solution: In-Place Slot Replacement
1. **Zero added entries**: keep total entry count in `module_animations.py` unchanged.
2. **In-place mesh/frame swap**:
   - Update `ready_slashright_onehanded` to `katana_slashright_a`.
   - Update `ready_overswing_twohanded` to `katana_overswing_version3`.
   - Update `ready_bow` / `release_bow` to `shcherbyna_yumi`.
3. **Guarantee**:
   - Total animation count unchanged;
   - Slots 503–514 have zero ID shift and remain byte-for-byte identical;
   - `python3 tools/guard_adult_system.py` passes 100%.

---

## 3. Skeleton & Physics Compatibility
- Standard Warband skeleton is `skel_human` (19 bones). Both Psiphoon and Shcherbyna animations were built natively for `skel_human` with full male/female body and armor compatibility.
- Deployment requires only copying the animation BRF into `Resource/` and appending `load_mod_resource = new_anims` to `module.ini`.
