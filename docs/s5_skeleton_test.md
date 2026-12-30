# S5 Skeleton Test Sheet (docs/s5_skeleton_test.md)

**Branch**: `nine-skeleton`
**Commit**: `0b86ab8aadef`
**Date**: 2026-10-11

## Test Steps
1. **Compile**:
   ```bash
   cd "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Meio1493_source/"
   git pull origin nine-skeleton
   python2 compile.py
   ```
   **Result**: Not compiled locally (no `python2` on this host; user to run).
2. **Guard Check**: `python3 tools/guard_adult_system.py` — pending user.
3. **New Game Test**: Start new game -> test menu -> rest 30 days -> verify K8 (Hatakeyama Soshu) & K9 (Amago), Hosokawa `culture_7`, placeholder troops, zero crashes.
4. **Log**: Attach last 50 lines of `rgl_log.txt`.

## Expected Results
- [ ] Compile PASS
- [ ] Guard PASS
- [ ] K8 & K9 visible in-game
- [ ] Hosokawa switched to `culture_7`
- [ ] Placeholder troops labeled TBD
- [ ] Zero crashes / errors

## Actual Result
**Pending user test.**
