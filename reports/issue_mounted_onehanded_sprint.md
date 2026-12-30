# ISSUE: Mounted One-Handed Sprint (`ride_4`) Weapon-Hold Posture Optimization

- **Status**: OPEN (backlogged for animation deep dive)
- **Date**: 2026-10-17
- **Code**: `module_animations.py` (Slot 8 `stand_single`, Slot 131 `ride_4`)
- **Engine Mechanism**: Warband C++ Dual-Channel Animation Rendering

## 1. Symptoms
At full gallop (`ride_4`) with a one-handed weapon drawn:
- Lower body plays `new_ride_4a` (crouched over saddle).
- Upper body is forced by the engine to Slot 8 (`stand_single`), playing `new_stand_man_jh` / `stand_1hlooped`.
- Looks natural standing or walking, but lacks a dynamic leaning/trailing-blade sprint posture at full gallop.

## 2. Root Cause
Warband has no separate `ride_stand_single` or `ride_run_single` slot: Channel 0 binds `ride_0`–`ride_4` (`acf_enforce_lowerbody`), while Channel 1 hardcodes Slot 8 (`stand_single`). Twisting Slot 8 into a leaning mounted pose breaks infantry standing posture.

## 3. Candidate Solutions
1. **WSE dynamic channel redirect** (`agent_set_animation` above gallop speed threshold).
2. **Blended neutral upper-body clip** in `new_idle_move_anims.brf`.
3. **Lower-body mask override test** (`acf_enforce_all` priority test in `ride_4`).
