# S4 Factions & Troop Trees Investigation Report (docs/s4_investigation.md)

> **Goal**: Audit base factions, slot hard-limits, recruitment/upgrade pipelines, S2 78-item distribution, 28-key face-code formula, 1493 historical daimyo facts, and Phase B Hosokawa minimal-slice plan.
> **Principle**: Read-only audit; zero source edits; respect adult red lines; mark memory-based historical notes "TBD verify".

---

## 1. Base Factions & Troop Tree Inventory
`module_factions.py` contains **34 entries (indices 0–33)**:
- 0–6: `no_faction`, `commoners`, `outlaws`, `neutral`, `innocents`, `merchants`, `dark_knights`
- 7–12: `culture_1`–`culture_6` (Swadia, Vaegir, Khergit, Nord, Rhodok, Sarranid)
- 13: `player_faction`; 14: `player_supporters_faction` (`kingdoms_begin`)
- 15–20: `kingdom_1`–`kingdom_6` (`npc_kingdoms_begin`)
- 21: `kingdoms_end` sentinel
- 22–33: `robber_knights`, `khergits`, `black_khergits`, `manhunters`, `deserters`, `mountain_bandits`, `forest_bandits`, `undeads`, `slavers`, `peasant_rebels`, `noble_refugees`, `culture_player`

**Stronghold totals**: 23 towns + 70 castles + 112 villages = **205 centers** (assigned in `game_start` via `script_give_center_to_faction_aux`).

**Dickplomacy red-line systems (must remain intact)**:
1. Diplomacy & domestic policies (`dplmc_slot_faction_centralization`–`mercantilism`), treaties, chancellor/chamberlain/constable.
2. Recruiters (`spt_recruiter`), patrols, messengers, scouts.
3. Tournament Play Enhancements (`kit_tournament_play_enhancements.brf`).
4. Naval combat & sea travel (`p_ship`, `mst_sea_battle`).
5. **Adult Sex Encounters**: enter scene `(val_add, ":troop_type", 2)`, exit scene `(val_sub, ":troop_type", 2)`. Never alter `tf_female`, `troop_type_mask`, or `skins[0..5]`.

---

## 2. Faction Slot Hard-Limit Audit (`module_constants.py`)
- `cultures_begin = "fac_culture_1"` (7), `cultures_end = "fac_player_faction"` (13) — 6 cultures.
- `kingdoms_begin = "fac_player_supporters_faction"` (14), `kingdoms_end = "fac_kingdoms_end"` (21).
- Lines 260–268 (stride = **10**!):
  - `slot_faction_truce_days_with_factions_begin = 120`
  - `slot_faction_provocation_days_with_factions_begin = 130`
  - `slot_faction_war_damage_inflicted_on_factions_begin = 140`
  - `slot_faction_sum_advice_about_factions_begin = 150`
  - `dplmc_slot_faction_attitude_begin = 160`
  - `dplmc_slot_faction_policy_time = 200`
- **Overwrite trap**: exceeding 10 total kingdoms (`kingdoms_end - kingdoms_begin > 10`) overwrites slot 130+ (provocation days), corrupting diplomacy.
- **Max NPC kingdoms without refactoring constants**: **9** (`kingdom_1`–`kingdom_9`). Phase B Hosokawa (`kingdom_7`) brings total kingdoms to 8 (`<= 10`, completely safe).

---

## 3. Troop Naming, Upgrades & Recruitment
- IDs: `[faction_prefix]_[tier_role]` (e.g., `hosokawa_ashigaru_recruit` .. `hosokawa_hatamoto_cavalry`).
- Upgrades: `upgrade()` / `upgrade2()` placed before `modmerge` in `module_troops.py`.
- Recruitment: `script_update_volunteer_troops_in_village` reads `slot_center_culture` -> `slot_faction_tier_1_troop`.
- Reinforcements: `pt_[faction]_reinforcements_a/b/c` bound in `script_initialize_faction_troop_types`.

---

## 4. S2 78-Item Distribution Mapping
- Two-handed swords (`gk_`, 7): `gk_tachi_1`–`5`, `gk_nodachi_1`–`2`
- Polearms (`gk_`, 7): `gk_yari_bamboo_1`, `gk_fukuro_yari_1`–`2`, `gk_naginata_1`–`4`
- Bows & arrows (`gk_`, 6): `gk_yumi_1`–`4`, `gk_arrows_1`–`2`
- Headgear (14): `gk_sugegasa_1`, `gk_jingasa_1`–`3`, 5 `onr_*_eboshi`, 5 `onr_kasa_jikoro_kabuto`
- Body (36): 10 `gk_kimono_*`, 3 `onr_coarse_kosode_*`, 5 `onr_kosode_*`, `onr_hitatare`, 7 `onr_haramaki_*`, 10 `onr_o_yoroi_a`–`j`
- Feet (8): `onr_waraji_a/b`, `onr_kyahan`, `onr_kegutsu`, 4 `onr_shino_suneate`

| Tier | Example | Lv | Head | Body | Feet | Weapon | Ranged |
|---|---|---|---|---|---|---|---|
| T1 | Ashigaru Recruit | 4 | `gk_sugegasa_1` | `onr_coarse_kosode_*` / `gk_kimono_2_*` | `onr_waraji_*` | `gk_yari_bamboo_1` | — |
| T2 | Ashigaru | 9 | `gk_jingasa_1`–`3` | `onr_kosode_a`–`e` | `onr_waraji_*`, `onr_kyahan` | `gk_fukuro_yari_1`–`2` | optional `gk_yumi_1` |
| T3 | Yari/Yumi Ashigaru | 14 | `gk_jingasa_*`, `onr_samurai_eboshi` | `onr_hitatare`, `onr_haramaki_dou_c` | `onr_kyahan`, `onr_shino_suneate` | `gk_fukuro_yari_*`, `gk_tachi_1`–`2` | `gk_yumi_3`, `gk_arrows_1`–`2` |
| T4 | Samurai Retainer | 19 | `ori`/`tateage`/`happuri_eboshi` | `onr_haramaki_dou_a`–`d` | `onr_shino_suneate_b/c` | `gk_tachi_1`–`3`, `gk_naginata_1`–`2` | `gk_yumi_4`, `gk_arrows_2` |
| T5 | Veteran Samurai | 24 | `onr_kasa_jikoro_kabuto` 1–3 | `onr_haramaki_dout_a/b`, `onr_o_yoroi_j` | `onr_shino_suneate_d`, `onr_kegutsu` | `gk_nodachi_1`–`2`, `gk_naginata_3`, `gk_tachi_4` | `gk_yumi_2`, `gk_arrows_2` |
| T6 | Hatamoto Cavalry | 28 | `onr_kasa_jikoro_kabuto` 2–5 | `onr_o_yoroi_a`–`i` | `onr_kegutsu`, `onr_shino_suneate_d` | `gk_tachi_5`, `gk_naginata_4`, warhorse | `gk_yumi_2`, `gk_arrows_2` |

---

## 5. Face Code Formula (28 Morph Keys in Safe Neutral Range `[2, 5]`)
```python
def generate_s4_face_code(is_female=False, face_idx=0, hair_idx=0, beard_idx=0, morph_val=3):
    if is_female:
        f_idx, h_idx, b_idx = face_idx % 9, hair_idx % 25, 0
    else:
        f_idx, h_idx, b_idx = face_idx % 36, hair_idx % 23, beard_idx % 5
    w0 = (f_idx & 0x3F) | ((h_idx & 0x3F) << 6) | ((b_idx & 0x1F) << 12) | (0x1c << 24)
    m_val = max(2, min(5, morph_val)) & 0x7
    w2 = sum(m_val << (i * 3) for i in range(21))
    w1 = sum(m_val << (j * 3) for j in range(7))
    return (w2 << 128) | (w1 << 64) | w0
```

---

## 6. 1493 Historical Figure Verification Summary
Verified reliable: Hosokawa Masamoto, Ashikaga Yoshiki, Ashikaga Yoshizumi (Yoshito), Hatakeyama Masanaga (**died Apr 25, 1493 / leap-Apr 25 at Shokakuji!**), Hatakeyama Hisanobu, Hatakeyama Yoshitoyo, Ouchi Masahiro (still head in 1493; d. 1495), Ouchi Yoshioki, Asakura Sadakage, Ise Soun (Hojo Soun), Imagawa Ujichika, Shiba Yoshihiro, Rokkaku Takayori, Amago Tsunehisa, Uesugi Sadamasa, Uesugi Akisada, Akamatsu Masanori. Takeda Nobutsuna: TBD verify.

---

## 7. Phase B Minimal-Slice Blueprint
Files modified: `module_factions.py` (`kingdom_7`), `module_troops.py` (9 Hosokawa troops), `module_party_templates.py` (`reinforcements_a/b/c`), `module_scripts.py` (slot init). Verify with `python2 compile.py`, `python3 tools/guard_adult_system.py`, and `python3 tools/verify_s4_slice.py`.
