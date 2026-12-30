# Onin no Ran: Meio 1493 Reborn — Project Implementation Plan
*(Onin no Ran: 1493 Reborn)*

## 1. Project Vision & Base Positioning
- **Positioning**: A Warband-scale remake built on the visual and historical skeleton of the classic 1011 mod *Onin no Ran*, anchored to the **1493 Meio Incident** in the late Muromachi shogunate.
- **Technical Base**: **Dickplomacy Reloaded 2026**.
  - **Core Rule**: Do not alter underlying mechanics code (keep all diplomacy, Freelancer, arena, naval combat, and **adult content master toggle**); deeply overhaul data, assets, scenes, and writing only.
- **Technical Conventions**:
  - **External asset prefix isolation**: Onin no Ran uses `onr_`, Gekokujo uses `gk_`, Tainted Paths uses `tp_`; never overwrite native IDs.
  - **Native Linux compatibility**: Normalize all materials to native shaders (`agent_shader` / `diffuse_shader` / `iron_shader`), strip invalid alpha flags (`0x40`, etc.), strictly forbid Windows-only `cwe_shaders.fx`.
  - **Compilation iron rule**: Every session must end with a 0-error WRECK (`python2 compile.py`) build, updated `HANDOFF.md`, and clean git commit.

---

## 2. Full Lifecycle Session Roadmap

| Session | Theme | Core Tasks & Data Sources | Deliverables | Acceptance Criteria |
|:---:|:---|:---|:---|:---|
| **S0** | **Base Baseline Setup** | Copy Dickplomacy to Meio1493, wire WRECK build chain, supply `map.txt` and variables | Standalone Git repo & `phase0_baseline` tag | **[Done]** Launches, saves/loads without crashing |
| **S1** | **Read-Only Asset Inventory** | Scan 596 Gekokujo items & 19 TP bathhouse props; mine Onin no Ran o-yoroi / hitatare / shinden-zukuri | Three analysis reports under `docs/` | **[Done]** Era boundaries locked, faction slot limit confirmed |
| **S2** | **First Core Asset Import** | Import o-yoroi, haramaki, hitatare, eboshi, kasajikoro-kabuto, tachi, naginata, yari, yumi, townsperson attire | `onr_` & `gk_` item libraries registered in shops | **[Done]** 0-error compile, buyable in shops, no white/flickering meshes (tag `s2_done`) |
| **S3** | **Skin Swap & Adult Wiring** | Import Jouraku female skins (record texture IDs) and Gekokujo East Asian male skins/hair | New face generator & `skins.txt` config | East Asian character creator, seamless adult system compatibility |
| **S4** | **Factions & Troop Data** | Build 4–6 core 1493 factions (Hosokawa, Yamana, Hatakeyama Yoshitoyo, Hatakeyama Hisanobu, Rokkaku, Ouchi) with troop trees | Factions & troop tree system | New factions visible at start; recruitment and upgrades work |
| **S5** | **Historical Lords & Ladies** | Populate Hosokawa Masamoto, Hatakeyama Masanaga, Ouchi Yoshioki (marked "TBD verify"), attach S3 female characters | Daimyo, vassal, and lady rosters | Valid family trees; all characters adult |
| **S6** | **Overworld Map Renaming** | Preserve geometry; rename towns/castles/villages to Kyoto, Yamashiro, Settsu, Kawachi, Omi, Harima, etc. | Updated `parties.txt` & faction ownership | Reasonable territory layout, no isolated islands/dead ends |
| **S7** | **Scene 1: Bathhouse Port** | Extract `scn_public_bath.sco` from Tainted Paths, supply 9 custom props, re-register entry points | Standalone Japanese sento/bathhouse scene | Enterable/exitable, NPC & player navigation clean, no red errors |
| **S8** | **Scene 2: Mansion & Town** | Blend Onin no Ran `onr_shinden` mansion with Gekokujo Japanese street town; register guards/merchants/prison | One enterable mansion & one town | Guards, elder, merchants spawn properly; smooth transitions |
| **S9** | **Adult Scene Redirection** | Redirect bed, inn, and bathhouse entries to S7/S8 scenes; calibrate bed/water Z heights; localize text | Complete adult interaction loop | Enter/interact/exit states and relations intact |
| **S10** | **1493 Opening Coup Event** | Hosokawa Masamoto Meio Coup deposition event; Ashikaga Yoshiki exiled as pretender | Opening script trigger | Pretender questline triggers at start; diplomacy updates immediately |
| **S11** | **Regression & Release Package** | Auto-advance 100 days, diff `rgl_log.txt`, clear warnings, credit Marty Olson & Fujiwara | Complete release package & Release Notes | 100-day continuous run with 0 crashes and no severe red errors |

---

## 3. Minimal Viable Product (MVP Definition)
- **Faction Count**: 4–6 major daimyo factions (Hosokawa Masamoto Kanrei house as anchor).
- **Scenes**: One town scene, one samurai mansion scene, one public bathhouse scene.
- **Era Red Lines**: **Strictly zero firearms, zero nanban armor, zero tenshu keeps**.
- **Overworld Map**: Reuse existing geometry; localize place names and ownership only.

---

## 4. Current Session S2 Implementation Details (Historical)
1. **Curated Asset Pool**:
   - Armor: Onin no Ran o-yoroi (10 sets), haramaki (osode/tsubosode), hitatare (samurai/court formal), kikko hara-ate; Gekokujo townsperson and farmer noragi.
   - Headgear: Onin no Ran eboshi (ori-eboshi, tate-eboshi, samurai-eboshi, happuri), kasajikoro-kabuto (10); Gekokujo plain jingasa.
   - Weapons: Gekokujo tachi (Yamato/Soshu/Bizen/Mino koto), long naginata, su-yari/fukuro-yari/bamboo spears, yumi.
2. **BRF Porting & Linux Material Normalization**:
   - Copy required BRFs to `Meio1493/Resource/` and register in `module.ini`.
   - Copy textures to `Meio1493/Textures/`.
3. **Module System Injection**:
   - Write standalone `onr_items.py` and `gk_items.py` modules with `itp_merchandise` so items appear in shops.
4. **Compile & Verify**:
   - Pass WRECK compile, verify visuals and shop purchase in-game.

---

## 5. Current Status (2026-12-15, main @ `85ed42b`)

The S0–S11 table above is the original session roadmap retained for reference; actual progress has surpassed its scope (nine factions, Yamana/Hosokawa re-outfitting, Kyoto scene, Sengoku AI, etc.). Refer to this section and the top of `HANDOFF.md` for live state. Section 4 ("S2 Implementation Details") is historical; S2 is complete.

### 2026-12-14 / 12-15 Progress
- **2026-12-14 four commits on main (Antigravity direct push)**: `8c2c87a` P0–P2, K8 Hatakeyama Soshu / K9 Amago, localization, Sengoku land/naval AI (modmerger injection); `4f71bec` Kyoto `town_6` scene, prop table, cherry-blossom particles; `fce014d` `choose_scenes` menu & ID regeneration; `f3d2506` 52 stronghold coordinate fixes.
- **2026-12-15 s5 batched salvage**: `antigravity/s5-yamana-troops` (75 commits) must NOT be merged wholesale; salvaged end-states in 4 batches — Batch 1 `05b1f26` Yamana 6 + Hosokawa 13 troop end-states / dual-root trees / reinforcement templates / 49 outfitted items; Batch 2 `60e3798` animations (503–514 match original main verbatim); Batch 3 `b8a31e0` full item catalog & dedup; Batch 4 `f53d9d0` test bench / UI / music / tools (PR #13); Antigravity minimal local fix `c179f83` (filled 18 NPCs for `town_26..28`, split Yamana Lv21 mistyped tuple); user local merge + ID regen `85ed42b` pushed to main, PR #13 merged.
- **Local Verification (Antigravity, Kali)**: Backup `Meio1493_source_bak_20261215`; `python2 compile.py` succeeded 3 rounds, 0 errors, 0 ghost IDs, 2,802 items, 0 duplicates (23 existing `scene_props` duplicate warnings); 397 BRFs, 0 missing; all 131 K6–K9 outfit assets present; test bench / Kyoto `.sco` present; 675 animations / 87 music tracks present. Yamana Lv14 black armor does not exist (BRF+DDS render confirmed vermilion lacquer armor, not in-game screenshot); 2026-10-20 work-stoppage issue located and resolved (user has not formally lifted the stop order).
- **Red-Line Record**: Per user authorization on 2026-12-15, `module_animations.py` / `module_mission_templates.py` / `module_scripts.py` include s5 changes; `module_troops.py` / `header_troops.py` / `module_skins.py` untouched, animations 503–514 unchanged.
- **Local Workflow**: Kali `Meio1493_source` is not a git repo; push to main via `~/Meio1493-push` clone; `Resource/`, `Textures/`, `SceneObj/`, `map.txt` are local-only (not in git); `ID_*.py` regenerated locally by compile, never hand-merged.

### Remaining / TODO
1. All 10 in-game checks unverified (host running `SnS_remake`, not preempted): after it exits, run new-game smoke tests (launch, Yamana/Hosokawa upgrade chains, dual-root trees, reinforcements, animations, test bench + Kyoto, music/UI/faces, AI regression, save/load). Old saves expected incompatible due to ID shift.
2. Batch 5 map not merged: s5 coordinates rotated 180° vs. main's 52-stronghold coordinate frame; `module_parties.py` / `d2026_parties.py` untouched pending orientation decision.
3. 14 non-outfit catalog items missing materials/textures (2 materials `gekokujo_white_rice` / `sg_china_weapon`, 11 items missing 5 DDS, `lute` case mismatch); `required_gde_textures_list.txt` missing 10 DDS.
4. ~62.9MB of incoming binary assets stay out of git (synced locally); do not delete s5 branch before salvage verification completes.
5. S5 re-outfitting core is merged to main and compiles cleanly, but in-game smoke test is pending — do not mark fully done. Subsequent phases (coalition / subjugation edicts, etc.) not started.
