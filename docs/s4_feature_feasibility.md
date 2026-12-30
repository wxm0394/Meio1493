# S4 Feature Feasibility Report: Morale/Routing & Animation Migration

> **Note**: Read-only technical reverse-engineering report (no code edits).

---

## 1. Morale & Routing Mechanism Investigation
- **Entry script**: `script_decide_run_away_or_not` (`module_scripts.py:31887`), polled periodically inside `lead_charge` / `castle_attack_walls_ladder`.
- **Gate check**: `script_cf_agent_can_rout` (`module_scripts.py:70364`) checks casualty ratio (`$battle_ratio`).
- **Courage check**: `(store_sub, ":limit", 1500, ":agent_hit_points")`, `(lt, ":courage", ":limit")`.
- **Current exemption**: `(neg|troop_is_hero, ":troop_id")`.
- **Minimal surgical fix**: add `(neg|troop_slot_ge, ":troop_id", slot_troop_never_rout, 1)` (preferred decoupled slot approach) or explicit Hosokawa elite troop checks.
- **Adult system impact**: **Zero (0% risk)** — adult scenes run in dedicated `mst_fuck_*` mission templates that never invoke `decide_run_away_or_not` or touch `start_fucking`.

---

## 2. Animation Migration Feasibility & Conflict Audit
- Native, Gekokujo, and Meio1493 all have **670 animation entries**.
- **Critical discovery**: entries **503–514** in Meio1493 are **adult system slots** (`anim_female_fucker` = 503 through `anim_fuck_female_blow` = 513). Overwriting `actions.txt` directly destroys all 11 adult animations and causes CTD / T-pose.
- **Only safe method**: **in-place replacement** in `module_animations.py` (keep total count = 670, never shift indices 503–514).
  - *East1135* thumb-draw bow (`ready_bow` 178 / `release_bow` 179): reference `anim_human_ready_bow1` from `llqsbrf.brf` (2.8MB).
  - *Gekokujo* katana/iaijutsu slashes: reference sequences from `gekokujo_animations.brf` in-place.

| Feature | Feasibility | Adult Red-Line Risk | Recommended Approach |
| :--- | :--- | :--- | :--- |
| Morale/no-rout | **High** | **None (0%)** | Add `slot_troop_never_rout` check in `script_decide_run_away_or_not` |
| East Asian bow anim | **High** | **None (0%)** if in-place / **Fatal** if overwriting `actions.txt` | Load `llqsbrf.brf`, replace slots 178/179 in-place |
| Japanese sword anim | **High** | **None (0%)** if in-place / **Fatal** if overwriting `actions.txt` | Load `gekokujo_animations.brf`, replace two-handed slots in-place |
