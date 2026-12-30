# Merge Risk Assessment: Gekokujo, Tainted Paths & Dickplomacy Reloaded (MERGE_RISKS)

Ranked from **highest to lowest severity**, covering technical risks across the full S0–S11 porting lifecycle with mitigation guidance.

---

## Risk Level 1: Material & Shader Rendering Crashes on Native Linux (Fatal)
- **Description**:
  - Tainted Paths heavily uses Windows DirectX-specific `cwe_shaders.fx` and complex materials with alpha-blending / specular flags.
  - Under Linux native (`mb_warband_linux`) OpenGL rendering, loading Windows-exclusive shaders or invalid transparency flags causes:
    1. Instant SIGBUS or Segmentation Fault on scene entry;
    2. Models rendering solid white, solid black, or invisible;
    3. Heap double-free / invalid size errors.
- **Mitigation (Plan 1867)**:
  - Strictly forbid adding external fxo resources such as `cwe_shaders` to `module.ini`.
  - For every newly imported BRF file, inspect Material shader settings and normalize to natively supported `diffuse_shader` or `specular_shader`.
  - Strip unnecessary Render Flags (e.g., transparency flag `0x40`), retaining clean diffuse textures.

---

## Risk Level 2: Faction Expansion Slot Out-of-Bounds Overwrite (Destructive)
- **Description**:
  - Native and Dickplomacy Reloaded reserve Faction Slots sized for 6–10 factions:
    - `slot_faction_truce_days_with_factions_begin = 120`
    - `slot_faction_provocation_days_with_factions_begin = 130`
    - `slot_faction_war_damage_inflicted_on_factions_begin = 140`
    - `slot_faction_sum_advice_about_factions_begin = 150`
  - Gekokujo has 20+ daimyo factions and remapped these slot ranges to 300–400 in its Module System.
  - Expanding beyond 10 factions on the Dickplomacy base without slot remapping overwrites diplomatic data, causing infinite loops or broken war logic.
- **Mitigation**:
  - **Strictly obey the minimal-version rule: keep initial factions to 4–6 major factions** (e.g., Hosokawa, Hatakeyama, Ouchi, Yamana, Rokkaku), safely within 120–129.
  - Never copy Gekokujo's `module_constants.py` faction slot definitions verbatim; preserve Dickplomacy's native layout.

---

## Risk Level 3: Missing Props in Tainted Paths Scenes Causing Red Errors & Load Failures (Blocker)
- **Description**:
  - Tainted Paths' `scn_public_bath.sco` is a binary scene file with hard-coded `spr_*` string references.
  - If any referenced prop is missing from `module_scene_props.py` or its mesh is missing from BRFs, the engine throws fatal "Scene prop ... not found" errors and crashes.
- **Mitigation**:
  - S1 inventory identified all 9 custom props referenced by the bathhouse (`spr_carpet_with_pillows_a/b`, `spr_5_stand_cloth`, `spr_5_grate`, `spr_5_mill_flour_sack_desk_a`, `spr_0_3_h_2`, `spr_light_red`, `spr_city_fly_day/night`).
  - Before S7, register all 9 props accurately in `module_scene_props.py` and inject corresponding meshes into controlled BRFs; substitute native timber counters/water if any model is missing.

---

## Risk Level 4: ID Namespace Pollution & Hijacking Base System Logic (Functional)
- **Description**:
  - Direct merging can overwrite Dickplomacy-specific adult system items, diplomacy items, or animation IDs.
- **Mitigation**:
  - Iron rule: **all external assets must be prefixed** — Gekokujo uses `gk_`, Tainted Paths uses `tp_`.
  - Never modify Dickplomacy core entry IDs; always append new data.

---

## Risk Level 5: Adult System Logic Desynced from New Scenes (UX)
- **Description**:
  - Dickplomacy's adult interactions (bed scenes, animations) hard-code bed surface coordinates, scene flags, and character states.
  - Hooking directly into Japanese mansions or bathhouses can sink characters below the floor, float them, lose companions on exit, or corrupt relations.
- **Mitigation**:
  - Adjust bed-surface Z heights specifically during S9;
  - Strictly preserve Dickplomacy's master toggle macros (`party_get_slot` / `globals` switches).
