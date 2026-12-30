# S4 Alpha Single-Player Test Checklist & Auto-Advance Feasibility Report

> **Version**: S4 Alpha (Japanized single-player playable build).
> **Core Rules**: No external assets, strict adult-system red-line compliance, D1–D10 decisions enforced.

---

## 1. 100-Day Auto-Advance Feasibility Report (Read-Only Investigation)

### 1.1 Technical Feasibility

| Approach | Mechanism | Feasibility | Cost & Risk |
| :--- | :--- | :--- | :--- |
| **A. Built-in sleep trigger (`rest_for_hours`)** | Add `(rest_for_hours, 2400, 50, 0)` (2,400h = 100 days) to camp/debug menu; player rests inside a friendly town | **Feasible (recommended for QA)** | **Low risk**: safe inside town, no bandit interrupts; engine steps all macro AI, economy, and territory logic normally |
| **B. External keyboard/mouse (`Ctrl + Space`)** | Simulate holding `Ctrl+Space` via `xdotool` or Wine automation | **Semi-feasible** | **High risk**: bandit intercepts & encounter popups interrupt; requires modal-dialog handling |
| **C. Headless CLI** | Run single-player via `mb_warband_dedicated.exe` without GUI | **Infeasible** | **Engine limit**: Dedicated Server only supports multiplayer; SP campaign requires full client graphics init |

### 1.2 Risks & Mitigations for 100-Day Runs
1. **Modal popup interruption**: War/peace/fief/ransom notifications can stall automation around day 5–15. Mitigation: park player inside Kyoto Muromachi (`p_town_6`) while resting.
2. **Long-run memory leaks / fragmentation**: Frequent party create/destroy in old Warband engine leaks virtual memory over 100+ days. Mitigation: use 30–50 day checkpoints and monitor `rgl_log.txt`.
3. **Recommendation**: Do NOT run a 100-day soak on every build; add a dedicated `mnu_debug_fast_forward_100_days` button in Beta for on-demand stress tests.

---

## 2. Single-Player Test Checklist

### 1. New Game & Character Creation
- [ ] **Launch & init**: Enter "Meio 1493 (Meio1493)" and select "Start a New Game".
- [ ] **Character creator**:
  - Male hair/beards are Japanese samurai styles (chonmage, sakayaki, etc.) with East Asian face textures (no Caucasian default faces);
  - Female 27 sliders intact; standard 234-vertex East Asian female head mesh has no clipping.
- [ ] **Spawn point**: Confirm starting location matches chosen daimyo domain.

### 2. Stronghold Ownership & Overworld
- [ ] **Kyoto & Kinai**: Kyoto Muromachi (`p_town_6`), Akutagawayama (`p_town_4`), and nearby castles belong to **Hosokawa Keicho** (ultramarine, Hosokawa Masamoto); Kannonji (`p_town_7`) and Minakuchi (`p_town_16`) belong to **South Omi Rokkaku** (orange-red, Rokkaku Takayori).
- [ ] **Hokuriku**: Hojozu (`p_town_8`) and Toyama (`p_town_9`) belong to **Etchu Kubo** (white, Ashikaga Yoshiki); Ichijodani (`p_town_1`) and Tsuruga (`p_town_2`) belong to **Echizen Asakura** (pale cyan, Asakura Sadakage).
- [ ] **Saigoku & Nankaido**: Yamaguchi (`p_town_5`) and Shimonoseki (`p_town_15`) belong to **Suo Ouchi** (young grass green, Ouchi Masahiro/Yoshioki); Konosumiyama (`p_town_19`) and Tottori (`p_town_21`) belong to **Tajima Yamana** (gold, Yamana Masatoyo); Takaya (`p_town_14`), Wakayama (`p_town_10`), and Negoroji (`p_town_18`) belong to **Kawachi/Kii Hatakeyama** (wisteria purple, Hatakeyama Hisanobu).

### 3. Village Recruitment & Troop Trees
- [ ] **7-faction village recruitment**: Confirm Tier 1 recruits are faction ashigaru (no European militia/recruits).
- [ ] **Upgrade chains**:
  - Rokkaku: Recruit -> Yari/Yumi -> Kannonji Spearmen / Koga Shinobi -> Yari Phalanx Master / Koga Jonin (0 cavalry);
  - Etchu Kubo: Recruit -> Naginata Sohei -> Hojozu Gokoshu Cavalry (1 cavalry unit only);
  - Hatakeyama: Recruit -> Negoroji Tetsubo Sohei (blunt armor-break) -> Saika Elite Bowman (0 cavalry);
  - Asakura: Recruit -> Tachi Group -> Ichijodani Hokoshu / Master Bowman / Soteki Vanguard;
  - Ouchi: Recruit -> Keigo-shu Marine (axe + javelin + shield) -> Sue Vanguard Cavalry (`deer_horse`);
  - Yamana: Recruit -> Tajima Iron Shieldman (hammer + large shield) -> Yamana Master Defender (0 cavalry);
  - Hosokawa: Recruit -> Yari/Yumi -> Samurai Retainer -> Hatamoto Cavalry (`dragon_horse`).

### 4. Lord Dialogue & Titles
- [ ] Monarchs titled Daimyo / Shogun / Kanrei; lords titled Lord; ladies titled Lady; zero King/Count/Boyar leftovers.
- [ ] Guard and lord self-introductions reference Japanese locations only.

### 5. Combat & Equipment Shaders
- [ ] Enter bandit/pirate battle.
- [ ] Confirm o-yoroi, haramaki, kosode, jingasa, eboshi, waraji, and suneate have **no white missing textures** and **no black/purple missing meshes**.
- [ ] Confirm yari, odachi, nodachi, and naginata swing/sheathe cleanly without inversion.
- [ ] Confirm warhorses (`samurai_horse`, `dragon_horse`, `deer_horse`) run cleanly with intact saddles/barding.

### 6. Adult System Safety Baseline (Red Line)
- [ ] **Brothel / encounter scenes**: Tavern/brothel options and dialogue appear normally.
- [ ] **Animations**: Trigger adult scene; all 12 posture animations play cleanly without crashes or freezes.
- [ ] **Exit restore**: Stats, gear, and party count restore cleanly on exit (exit decrement-by-2 intact); no ghost troops or corrupt saves.
- [ ] **Red-line guard**: Run `tools/guard_adult_system.py` after every change; must remain 100% PASS.
