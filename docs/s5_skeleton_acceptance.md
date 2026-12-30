# S5 Skeleton Acceptance Checklist

**Branch**: `nine-skeleton`
**Date**: 2026-10-12
**Reviewers**: wexham (in-game) / Muse (code)

## Completed (Code Side)
- [x] Compile passed (local `python2 compile.py`)
- [x] Guard 12/12 passed
- [x] K8/K9 faction/culture definitions
- [x] Hosokawa `culture_1` -> `culture_7`
- [x] Placeholder monarchs/pretenders/lords/ladies (`tf_male`/`tf_female`)
- [x] Title/adjective strings
- [x] Reinforcement templates a/b/c
- [x] `initialize_faction_troop_types` branches
- [x] `kct_restore_native_guards` branches
- [x] Culture tier slots (troop tree viewer)
- [x] Leader assignment (`slot_faction_leader`)
- [x] Named leaders: K8 Hatakeyama Hisanobu, K9 Amago Tsunehisa (D7 TBD verify)
- [x] Temp holdings: `town_26` -> K8, `town_27` -> K9
- [x] Filtered 57 missing-mesh items (231/288 retained)

## Pending (In-Game)
- [ ] New game shows 9 factions (`Hatakeyama Soshu Clan`, `Amago Clan`, Hosokawa Keicho)
- [ ] K8 owns `Test_Town_Japan` (`town_26`); K9 owns `Test_Town_Garden` (`town_27`)
- [ ] Proper leader names shown in diplomacy (not "no ruler")
- [ ] Rest 30 days: K8/K9 survive, no `rgl_log` errors
- [ ] Troop tree viewer shows Hosokawa 5 tiers and K8/K9 placeholders
- [ ] Zero "Unable to find mesh" spam, cheat item finder & test town enter/exit stable

**Notes**: 57 missing-mesh items filtered (non-blocking); test town dialogue bug known (non-blocking); formal center assignment (D17) waits on final map selection.
