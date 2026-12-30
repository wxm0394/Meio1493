# Meio1493 Incoming Asset Live Inspection: Complete Change Log

**Date**: 2026-10-11  
**Goal**: Temporarily import 47 asset packs from `incoming/opensource/` into the game for visual inspection before deciding what to keep or delete.  
**Status**: ✅ Compiles cleanly, launches in-game, items/scenes visible.

---

## 1. Change Summary

| # | File | Change | Commits |
|---|------|------|------|
| 1 | `incoming_items.py` (new) | 288 test item definitions | `df0f3c1`, `d5dbde9`, `cadf208`, `6d75ffb` |
| 2 | `module_items.py` | Inject `incoming_items` | `df0f3c1`, `d5dbde9` |
| 3 | `module_scenes.py` | Add 3 test town scenes | `df0f3c1`, `08c68d2` |
| 4 | `module_parties.py` | Add 3 test town parties | `df0f3c1`, `08c68d2`, `5eb4666` |
| 5 | `incoming/opensource/extract_incoming.py` (new) | One-click extractor | `2cd5bfd`, `8f4c90d` |
| 6 | `incoming/opensource/register_brfs.py` (new) | BRF registration script | `0f3322d`, `ea2eedf` |
| 7 | `module.ini` (local) | Append 109 `load_mod_resource` lines | Generated locally |

---

## 2. Item System: 288 Test Items
- `incoming_items.py` placed at source root: 288 items covering 278 unique meshes from 22 equipment BRFs. Stats (price/armor/damage) are auto-generated defaults, **not manually reviewed**.
- Injected before `items_end` inside `module_items.py` under `# === MEIO 1493: INCOMING ASSET REVIEW INJECTION ===`.
- Fixes: moved to root for Python 2/WRECK imports; added `header_items`/`header_common` imports; added 8 `imodbits_*` definitions; replaced invalid `itc_pistol` etc. with real `itcf_*` flags.

## 3. Scenes: 3 Test Towns
- Added `town_26_center`, `town_27_center`, `town_28_center` (`sf_generate`, empty terrain) in `module_scenes.py` lines 1404–1408.
- Added parties `town_26` (`Test_Town_Japan`), `town_27` (`Test_Town_Garden`), `town_28` (`Test_Town_Village`) at `(150,100)`, `(160,90)`, `(170,80)` inside `towns_begin..towns_end` (`fac_neutral`).
- Renamed from `town_23` to avoid colliding with `d2026_parties.py` (Zendar).

## 4. Extraction & BRF Registration
- `extract_incoming.py`: extracts `.brf` → `Meio1493/Resource/`, `.dds` → `Meio1493/Textures/`, `.sco` → `Resource/` *(note: should be `SceneObj/`, pending fix)*. Result: **862 BRF/SCO, 840 DDS**.
- `register_brfs.py`: backs up `module.ini` and appends unregistered BRFs without `.brf` extension (`32 → +109 → 141` registered).

## 5. Known Limitations & Rollback
- Excludes JX3 and Elden Ring packs (pending).
- Scene props (Hubiis, Praven garden, Lonely Wolf village) not yet registered or placed.
- Commercial sources (Nobunaga Online, Nobunaga's Ambition, Musou 3, JX3, Elden Ring) flagged high-risk in `incoming/REVIEW.md`.
- Rollback: delete the marked injection blocks in `module_items.py`, `module_scenes.py`, `module_parties.py`, `module.ini`, remove `incoming_items.py`, and remove extracted test files.
