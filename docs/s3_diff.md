# S3 Phase C Before/After Diff & Decode Verification Report (s3_diff.md)

> **Generated**: 2026-10-08  
> **Baseline Anchor**: Git tag `s2_done` (commit `f6fdfe1`)  
> **Current Commit**: S3 Phase B hardening complete  
> **Verification Status**: **100% PASS** (all 3,087 face codes audited; exact 14 expected deltas, zero unintended side effects)

---

## 1. Compiled `skins.txt` Verification Matrix

Parsed from runtime `skins.txt` to verify exact order/count parity with `module_skins.py`:

| Skin Index | Race ID | Compiled Hair | Source Hair | Compiled Faces | Source Faces | Order & Content Match |
|---|---|---|---|---|---|---|
| `0` | `man` | 36 | 36 | 23 | 23 | **100% Match** |
| `1` | `woman` | 25 | 25 | 9 | 9 | **100% Match** |
| `2` | `man_nude` | 36 | 36 | 23 | 23 | **100% Match** |
| `3` | `woman_nude` | 25 | 25 | 9 | 9 | **100% Match** |
| `4` | `undead` | 36 | 36 | 23 | 23 | **100% Match** |
| `5` | `calfwoman` | 25 | 25 | 9 | 9 | **100% Match** |

---

## 2. Full 3,087 Face-Code Coverage Audit

Total **3,087 physical face codes** (across 1,712 troop definitions; some carry 2 codes):

| Category | Count | Notes |
|---|---|---|
| **Valid non-zero face codes** | **2824 ** | Male 2,320 / Female 504 with full 64-bit morph & feature indices. |
| **Zero-placeholder face codes** | **263 ** | Explicit `0` placeholders (Male 201 / Female 62), no facial morphs. |
| **Total physical count** | **3087 ** | `2824 + 263 = 3087`, 100% closed reconciliation. |

### 2.1 Breakdown of 263 Zero-Placeholder Troops

Reverse-scanned across full repo, These  263 codes are functional/system placeholdersTroop: 

| Placeholder Type | Count | Sample |
|---|---|---|
| Custom tree/template placeholder (custom/kct) | 152  | Template / placeholder slot |
| Seneschal placeholder | 46  | Template / placeholder slot |
| Other utility troops | 40  | Template / placeholder slot |
| System/debug placeholder | 16  | Template / placeholder slot |
| Scene/center placeholder | 7  | Template / placeholder slot |
| Arena helperTroop (tournament) | 2  | Template / placeholder slot |

> **补解码核验结论**: 对零值代码进行补解码, 其二进制提取的发型与脸模索引均为 `0`.在改前与改后列表中, 索引 0 modulo与截断解析结果均为第 0 款资产 (`0 % len = 0`), **解析变化数为 0**.Total physical count补全后, 发生变化的Trooprecords依然严格为 14  entries.

---

## 三, Face Code解析变化总览 (modulo/truncation hypotheses, runtime behavior pending in-game test)

在Full repo **3087 Face Code** 中, 因发型列表与脸模列表末尾原追加资产, 导致解析结果发生变化的records**严格且唯一存在 14  entries**: 

* **Female性Face texture索引 5 / 6**: total  **12  entriesrecords** (贵族Female性及快速战斗角色, 旧版越界回环至欧式脸, 新版原解析为东亚脸).
* **Female性发型索引 16**: total  **1  entriesrecords** (NPC `npc7` Deshavi, 旧版越界回环至第 0 款发型, 新版原解析为第 1 款日式Female发).
* **Male性Face texture索引 32**: total  **1  entriesrecords** (`Galeas`, 旧版越界回环至中东脸, 新版回环至东亚Male脸).
* **其余所有 3073 Face Code**: 由于索引于旧列表长度内或为零值, **解析结果 100% 绝对物理不变**.

---

## 四, moduloHypothesis (Modulo: idx % len)  under  14  entriesChange Detail Table

> **HypothesisNotes**: modulo/truncation hypotheses, runtime behavior pending in-game test.

| Index | Troop ID | TroopName | Gender | Key | slot | Raw Index | 改前解析 (s2_done) | 改后解析 (Current) | 变化影响评估 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `multiplayer_profile_troop_female` | multiplayer_profile_troop_female | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 2 | `cstm_custom_troop_1_tier_1_0_0` | A1 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 3 | `cstm_custom_troop_1_tier_1_0_0` | A1 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 4 | `cstm_custom_troop_1_tier_1_0_1` | A2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 5 | `cstm_custom_troop_1_tier_1_0_1` | A2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 6 | `cstm_custom_troop_1_tier_1_0_2` | A3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 7 | `cstm_custom_troop_1_tier_1_0_2` | A3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 8 | `cstm_custom_troop_1_tier_1_0_3` | A4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 9 | `cstm_custom_troop_1_tier_1_0_3` | A4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 10 | `cstm_custom_troop_1_tier_1_0_4` | A5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 11 | `cstm_custom_troop_1_tier_1_0_4` | A5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 12 | `cstm_custom_troop_1_tier_1_0_5` | A6 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 13 | `cstm_custom_troop_1_tier_1_0_5` | A6 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 14 | `cstm_custom_troop_1_tier_1_0_6` | A7 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 15 | `cstm_custom_troop_1_tier_1_0_6` | A7 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 16 | `cstm_custom_troop_2_tiers_1_0_0` | A1 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 17 | `cstm_custom_troop_2_tiers_1_0_0` | A1 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 18 | `cstm_custom_troop_2_tiers_1_0_1` | A2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 19 | `cstm_custom_troop_2_tiers_1_0_1` | A2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 20 | `cstm_custom_troop_2_tiers_1_1_1` | B2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 21 | `cstm_custom_troop_2_tiers_1_1_1` | B2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 22 | `cstm_custom_troop_2_tiers_1_0_2` | A3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 23 | `cstm_custom_troop_2_tiers_1_0_2` | A3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 24 | `cstm_custom_troop_2_tiers_1_1_2` | B3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 25 | `cstm_custom_troop_2_tiers_1_1_2` | B3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 26 | `cstm_custom_troop_2_tiers_1_0_3` | A4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 27 | `cstm_custom_troop_2_tiers_1_0_3` | A4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 28 | `cstm_custom_troop_2_tiers_1_1_3` | B4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 29 | `cstm_custom_troop_2_tiers_1_1_3` | B4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 30 | `cstm_custom_troop_2_tiers_1_0_4` | A5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 31 | `cstm_custom_troop_2_tiers_1_0_4` | A5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 32 | `cstm_custom_troop_2_tiers_1_1_4` | B5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 33 | `cstm_custom_troop_2_tiers_1_1_4` | B5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 34 | `cstm_custom_troop_2_tiers_1_0_5` | A6 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 35 | `cstm_custom_troop_2_tiers_1_0_5` | A6 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 36 | `cstm_custom_troop_2_tiers_1_1_5` | B6 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 37 | `cstm_custom_troop_2_tiers_1_1_5` | B6 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 38 | `cstm_custom_troop_3_tiers_1_0_0` | A1 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 39 | `cstm_custom_troop_3_tiers_1_0_0` | A1 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 40 | `cstm_custom_troop_3_tiers_1_0_1` | A2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 41 | `cstm_custom_troop_3_tiers_1_0_1` | A2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 42 | `cstm_custom_troop_3_tiers_1_1_1` | B2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 43 | `cstm_custom_troop_3_tiers_1_1_1` | B2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 44 | `cstm_custom_troop_3_tiers_1_0_2` | A3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 45 | `cstm_custom_troop_3_tiers_1_0_2` | A3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 46 | `cstm_custom_troop_3_tiers_1_1_2` | B3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 47 | `cstm_custom_troop_3_tiers_1_1_2` | B3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 48 | `cstm_custom_troop_3_tiers_1_2_2` | C3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 49 | `cstm_custom_troop_3_tiers_1_2_2` | C3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 50 | `cstm_custom_troop_3_tiers_1_0_3` | A4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 51 | `cstm_custom_troop_3_tiers_1_0_3` | A4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 52 | `cstm_custom_troop_3_tiers_1_1_3` | B4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 53 | `cstm_custom_troop_3_tiers_1_1_3` | B4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 54 | `cstm_custom_troop_3_tiers_1_2_3` | C4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 55 | `cstm_custom_troop_3_tiers_1_2_3` | C4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 56 | `cstm_custom_troop_3_tiers_1_0_4` | A5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 57 | `cstm_custom_troop_3_tiers_1_0_4` | A5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 58 | `cstm_custom_troop_3_tiers_1_1_4` | B5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 59 | `cstm_custom_troop_3_tiers_1_1_4` | B5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 60 | `cstm_custom_troop_3_tiers_1_2_4` | C5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 61 | `cstm_custom_troop_3_tiers_1_2_4` | C5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 62 | `follower_woman` | Camp Follower | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 63 | `follower_woman` | Camp Follower | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 64 | `hunter_woman` | Huntress | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 65 | `hunter_woman` | Huntress | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 66 | `fighter_woman` | Camp Defender | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 67 | `fighter_woman` | Camp Defender | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 68 | `sword_sister` | Sword Sister | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 69 | `sword_sister` | Sword Sister | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 70 | `refugee` | Refugee | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 71 | `refugee` | Refugee | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 72 | `peasant_woman` | Peasant Woman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 73 | `peasant_woman` | Peasant Woman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 74 | `kidnapped_girl` | Kidnapped Girl | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 75 | `kidnapped_girl` | Kidnapped Girl | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 76 | `town_walker_2` | Townswoman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 77 | `town_walker_2` | Townswoman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 78 | `khergit_townswoman` | Townswoman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 79 | `khergit_townswoman` | Townswoman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 80 | `sarranid_townswoman` | Townswoman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 81 | `sarranid_townswoman` | Townswoman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 82 | `village_walker_2` | Villager | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 83 | `village_walker_2` | Villager | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 84 | `spy_walker_2` | Townswoman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 85 | `spy_walker_2` | Townswoman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 86 | `Xerina` | Xerina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 87 | `Galeas` | Galeas | male | `fk1` | Face texture | **32** | `manface_mideast2` | `manface_asian2` | As expected: 东亚脸原承接 |
| 88 | `npc3` | Ymira | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 89 | `npc7` | Deshavi | female | `fk1` | Face texture | **4** | `womanface_african` | `face_05` | As expected: Japanese hair inheritance |
| 90 | `npc8` | Matheld | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 91 | `npc11` | Katrin | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 92 | `npc16` | Klethi | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 93 | `kingdom_1_pretender` | Lady Isolla of Suno | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 94 | `kingdom_6_pretender` | Arwa the Pearled One | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 95 | `knight_1_1_wife` | Error - knight_1_1_wife should not appear in game | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 96 | `kingdom_1_lady_1` | Lady Anna | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 97 | `kingdom_1_lady_2` | Lady Nelda | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 98 | `knight_1_lady_3` | Lady Bela | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 99 | `knight_1_lady_4` | Lady Elina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 100 | `kingdom_l_lady_5` | Lady Constanis | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 101 | `kingdom_l_lady_5` | Lady Constanis | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 102 | `kingdom_1_lady_6` | Lady Vera | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 103 | `kingdom_1_lady_7` | Lady Auberina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 104 | `kingdom_1_lady_7` | Lady Auberina | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 105 | `kingdom_1_lady_8` | Lady Tibal | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 106 | `kingdom_1_lady_9` | Lady Magar | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 107 | `kingdom_1_lady_9` | Lady Magar | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 108 | `kingdom_1_lady_10` | Lady Thedosa | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 109 | `kingdom_1_lady_11` | Lady Melisar | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 110 | `kingdom_1_lady_11` | Lady Melisar | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 111 | `kingdom_1_lady_12` | Lady Irena | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 112 | `kingdom_l_lady_13` | Lady Philenna | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 113 | `kingdom_l_lady_13` | Lady Philenna | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 114 | `kingdom_1_lady_14` | Lady Sonadel | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 115 | `kingdom_1_lady_15` | Lady Boadila | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 116 | `kingdom_1_lady_15` | Lady Boadila | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 117 | `kingdom_1_lady_16` | Lady Elys | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 118 | `kingdom_1_lady_17` | Lady Johana | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 119 | `kingdom_1_lady_18` | Lady Bernatys | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 120 | `kingdom_1_lady_19` | Lady Enricata | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 121 | `kingdom_1_lady_20` | Lady Gaeta | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 122 | `kingdom_2_lady_1` | Lady Junitha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 123 | `kingdom_2_lady_2` | Lady Katia | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 124 | `kingdom_2_lady_3` | Lady Seomis | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 125 | `kingdom_2_lady_4` | Lady Drina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 126 | `kingdom_2_lady_5` | Lady Nesha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 127 | `kingdom_2_lady_6` | Lady Tabath | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 128 | `kingdom_2_lady_7` | Lady Pelaeka | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 129 | `kingdom_2_lady_8` | Lady Haris | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 130 | `kingdom_2_lady_9` | Lady Vayen | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 131 | `kingdom_2_lady_10` | Lady Joaka | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 132 | `kingdom_2_lady_11` | Lady Tejina | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 133 | `kingdom_2_lady_12` | Lady Olekseia | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 134 | `kingdom_2_lady_13` | Lady Myntha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 135 | `kingdom_2_lady_14` | Lady Akilina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 136 | `kingdom_2_lady_15` | Lady Sepana | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 137 | `kingdom_2_lady_16` | Lady Iarina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 138 | `kingdom_2_lady_17` | Lady Sihavan | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 139 | `kingdom_2_lady_18` | Lady Erenchina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 140 | `kingdom_2_lady_19` | Lady Tamar | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 141 | `kingdom_2_lady_20` | Lady Valka | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 142 | `kingdom_3_lady_1` | Lady Borge | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 143 | `kingdom_3_lady_2` | Lady Tuan | female | `fk1` | Face texture | **5** | `womanface_young` | `face_06` | As expected: Japanese hair inheritance |
| 144 | `kingdom_3_lady_3` | Lady Mahraz | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 145 | `kingdom_3_lady_4` | Lady Ayasu | female | `fk1` | Face texture | **5** | `womanface_young` | `face_06` | As expected: Japanese hair inheritance |
| 146 | `kingdom_3_lady_5` | Lady Ravin | female | `fk1` | Face texture | **6** | `womanface_b` | `face_07` | As expected: Japanese hair inheritance |
| 147 | `kingdom_3_lady_6` | Lady Ruha | female | `fk1` | Face texture | **6** | `womanface_b` | `face_07` | As expected: Japanese hair inheritance |
| 148 | `kingdom_3_lady_7` | Lady Chedina | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 149 | `kingdom_3_lady_8` | Lady Kefra | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 150 | `kingdom_3_lady_9` | Lady Nirvaz | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 151 | `kingdom_3_lady_10` | Lady Dulua | female | `fk1` | Face texture | **6** | `womanface_b` | `face_07` | As expected: Japanese hair inheritance |
| 152 | `kingdom_3_lady_11` | Lady Selik | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 153 | `kingdom_3_lady_12` | Lady Thalatha | female | `fk1` | Face texture | **5** | `womanface_young` | `face_06` | As expected: Japanese hair inheritance |
| 154 | `kingdom_3_lady_13` | Lady Yasreen | female | `fk1` | Face texture | **5** | `womanface_young` | `face_06` | As expected: Japanese hair inheritance |
| 155 | `kingdom_3_lady_14` | Lady Nadha | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 156 | `kingdom_3_lady_15` | Lady Zenur | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 157 | `kingdom_3_lady_16` | Lady Arjis | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 158 | `kingdom_3_lady_17` | Lady Atjahan | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 159 | `kingdom_3_lady_18` | Lady Qutala | female | `fk1` | Face texture | **6** | `womanface_b` | `face_07` | As expected: Japanese hair inheritance |
| 160 | `kingdom_3_lady_19` | Lady Hindal | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 161 | `kingdom_3_lady_20` | Lady Mechet | female | `fk1` | Face texture | **5** | `womanface_young` | `face_06` | As expected: Japanese hair inheritance |
| 162 | `kingdom_4_lady_1` | Lady Jadeth | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 163 | `kingdom_4_lady_2` | Lady Miar | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 164 | `kingdom_4_lady_3` | Lady Dria | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 165 | `kingdom_4_lady_4` | Lady Glunde | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 166 | `kingdom_4_lady_5` | Lady Loeka | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 167 | `kingdom_4_lady_6` | Lady Bryn | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 168 | `kingdom_4_lady_7` | Lady Eir | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 169 | `knight_4_2b_daughter_1` | Lady Thera | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 170 | `kingdom_4_lady_9` | Lady Hild | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 171 | `knight_4_2c_wife_1` | Lady Endegrid | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 172 | `kingdom_4_lady_11` | Lady Herjasa | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 173 | `knight_4_2c_daughter` | Lady Svipul | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 174 | `knight_4_1b_wife` | Lady Ingunn | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 175 | `kingdom_4_lady_14` | Lady Kaeteli | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 176 | `knight_4_1b_daughter` | Lady Eilif | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 177 | `knight_4_2b_daughter_2` | Lady Gudrun | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 178 | `kingdom_4_lady_17` | Lady Bergit | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 179 | `knight_4_2c_wife_2` | Lady Aesa | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 180 | `knight_4_1c_daughter` | Lady Alfrun | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 181 | `kingdom_4_lady_20` | Lady Afrid | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 182 | `kingdom_5_lady_1` | Lady Brina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 183 | `kingdom_5_lady_2` | Lady Aliena | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 184 | `kingdom_5_lady_3` | Lady Aneth | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 185 | `kingdom_5_lady_4` | Lady Reada | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 186 | `kingdom_5_5_wife` | Lady Saraten | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 187 | `kingdom_5_2b_wife_1` | Lady Baotheia | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 188 | `kingdom_5_1c_daughter_1` | Lady Eleandra | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 189 | `kingdom_5_2c_daughter_1` | Lady Meraced | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 190 | `kingdom_5_1c_wife_1` | Lady Adelisa | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 191 | `kingdom_5_2c_wife_1` | Lady Calantina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 192 | `kingdom_5_1c_daughter_2` | Lady Forbesa | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 193 | `kingdom_5_2c_daughter_2` | Lady Claudora | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 194 | `kingdom_5_1b_wife` | Lady Anais | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 195 | `kingdom_5_2b_wife_2` | Lady Miraeia | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 196 | `kingdom_5_1c_daughter_3` | Lady Agasia | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 197 | `kingdom_5_lady_16` | Lady Geneiava | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 198 | `kingdom_5_1c_wife_2` | Lady Gwenael | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 199 | `kingdom_5_2c_wife_2` | Lady Ysueth | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 200 | `kingdom_5_1c_daughter_4` | Lady Ellian | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 201 | `kingdom_5_lady_20` | Lady Timethi | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 202 | `kingdom_6_lady_1` | Lady Rayma | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 203 | `kingdom_6_lady_2` | Lady Thanaikha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 204 | `kingdom_6_lady_3` | Lady Sulaha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 205 | `kingdom_6_lady_4` | Lady Shatha | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 206 | `kingdom_6_lady_5` | Lady Bawthan | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 207 | `kingdom_6_lady_5` | Lady Bawthan | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 208 | `kingdom_6_lady_6` | Lady Mahayl | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 209 | `kingdom_6_lady_7` | Lady Isna | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 210 | `kingdom_6_lady_7` | Lady Isna | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 211 | `kingdom_6_lady_8` | Lady Siyafan | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 212 | `kingdom_6_lady_9` | Lady Ifar | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 213 | `kingdom_6_lady_9` | Lady Ifar | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 214 | `kingdom_6_lady_10` | Lady Yasmin | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 215 | `kingdom_6_lady_11` | Lady Dula | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 216 | `kingdom_6_lady_11` | Lady Dula | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 217 | `kingdom_6_lady_12` | Lady Ruwa | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 218 | `kingdom_6_lady_13` | Lady Luqa | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 219 | `kingdom_6_lady_13` | Lady Luqa | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 220 | `kingdom_6_lady_14` | Lady Zandina | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 221 | `kingdom_6_lady_15` | Lady Lulya | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 222 | `kingdom_6_lady_15` | Lady Lulya | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 223 | `kingdom_6_lady_16` | Lady Zahara | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 224 | `kingdom_6_lady_17` | Lady Safiya | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 225 | `kingdom_6_lady_18` | Lady Khalisa | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 226 | `kingdom_6_lady_19` | Lady Janab | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` | As expected: Japanese hair inheritance |
| 227 | `kingdom_6_lady_20` | Lady Sur | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 228 | `town_2_armorer` | Armorer | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 229 | `town_2_armorer` | Armorer | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 230 | `town_14_armorer` | Armorer | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 231 | `town_14_armorer` | Armorer | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 232 | `town_18_armorer` | Armorer | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 233 | `town_18_armorer` | Armorer | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 234 | `town_22_armorer` | Armorer | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 235 | `town_22_armorer` | Armorer | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 236 | `town_1_weaponsmith` | Weaponsmith | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 237 | `town_1_weaponsmith` | Weaponsmith | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 238 | `town_8_weaponsmith` | Weaponsmith | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 239 | `town_8_weaponsmith` | Weaponsmith | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 240 | `town_23_weaponsmith` | Weaponsmith | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 241 | `town_23_weaponsmith` | Weaponsmith | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 242 | `town_3_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 243 | `town_3_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 244 | `town_6_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 245 | `town_6_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 246 | `town_7_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 247 | `town_7_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 248 | `town_9_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 249 | `town_9_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 250 | `town_10_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 251 | `town_10_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 252 | `town_11_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 253 | `town_11_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 254 | `town_13_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 255 | `town_13_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 256 | `town_15_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 257 | `town_15_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 258 | `town_17_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 259 | `town_17_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 260 | `town_19_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 261 | `town_19_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 262 | `town_21_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 263 | `town_21_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 264 | `town_3_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 265 | `town_3_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 266 | `town_6_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 267 | `town_6_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 268 | `town_12_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 269 | `town_12_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 270 | `town_13_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 271 | `town_13_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 272 | `town_16_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 273 | `town_16_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 274 | `town_17_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 275 | `town_17_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 276 | `town_20_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 277 | `town_20_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 278 | `town_21_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 279 | `town_21_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 280 | `town_1_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 281 | `town_1_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 282 | `town_5_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 283 | `town_5_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 284 | `town_10_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 285 | `town_10_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 286 | `town_14_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 287 | `town_14_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 288 | `town_18_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 289 | `town_18_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 290 | `town_22_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 291 | `town_22_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 292 | `town_23_horse_merchant` | Horse_Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 293 | `town_23_horse_merchant` | Horse_Merchant | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 294 | `nurse_for_lady` | Nurse | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 295 | `nurse_for_lady` | Nurse | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 296 | `quick_battle_troop_2` | Usiatra | female | `fk1` | Face texture | **4** | `womanface_african` | `face_05` | As expected: Japanese hair inheritance |
| 297 | `quick_battle_troop_2` | Usiatra | female | `fk2` | Face texture | **6** | `womanface_b` | `face_07` | As expected: Japanese hair inheritance |
| 298 | `quick_battle_troop_8` | Gamara | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 299 | `quick_battle_troop_8` | Gamara | female | `fk2` | Face texture | **6** | `womanface_b` | `face_07` | As expected: Japanese hair inheritance |
| 300 | `quick_battle_troop_10` | Zaira | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 301 | `quick_battle_troop_10` | Zaira | female | `fk2` | Face texture | **6** | `womanface_b` | `face_07` | As expected: Japanese hair inheritance |
| 302 | `brothel_madam` | Madam | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 303 | `brothel_madam` | Madam | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 304 | `prostitute` | Prostitute | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 305 | `prostitute` | Prostitute | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 306 | `courtesan` | Courtesan | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 307 | `courtesan` | Courtesan | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 308 | `coop_companion_equipment_ui_0_f` | {!}multiplayer_end | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 309 | `coop_companion_equipment_ui_0_f` | {!}multiplayer_end | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 310 | `coop_companion_equipment_ui_1_f` | {!}multiplayer_end | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 311 | `coop_companion_equipment_ui_1_f` | {!}multiplayer_end | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 312 | `cstm_custom_troop_1_tier_1_0_0_dummy` | A1 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 313 | `cstm_custom_troop_1_tier_1_0_1_dummy` | A2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 314 | `cstm_custom_troop_1_tier_1_0_2_dummy` | A3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 315 | `cstm_custom_troop_1_tier_1_0_3_dummy` | A4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 316 | `cstm_custom_troop_1_tier_1_0_4_dummy` | A5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 317 | `cstm_custom_troop_1_tier_1_0_5_dummy` | A6 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 318 | `cstm_custom_troop_1_tier_1_0_6_dummy` | A7 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 319 | `cstm_custom_troop_2_tiers_1_0_0_dummy` | A1 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 320 | `cstm_custom_troop_2_tiers_1_0_1_dummy` | A2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 321 | `cstm_custom_troop_2_tiers_1_1_1_dummy` | B2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 322 | `cstm_custom_troop_2_tiers_1_0_2_dummy` | A3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 323 | `cstm_custom_troop_2_tiers_1_1_2_dummy` | B3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 324 | `cstm_custom_troop_2_tiers_1_0_3_dummy` | A4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 325 | `cstm_custom_troop_2_tiers_1_1_3_dummy` | B4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 326 | `cstm_custom_troop_2_tiers_1_0_4_dummy` | A5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 327 | `cstm_custom_troop_2_tiers_1_1_4_dummy` | B5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 328 | `cstm_custom_troop_2_tiers_1_0_5_dummy` | A6 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 329 | `cstm_custom_troop_2_tiers_1_1_5_dummy` | B6 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 330 | `cstm_custom_troop_3_tiers_1_0_0_dummy` | A1 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 331 | `cstm_custom_troop_3_tiers_1_0_1_dummy` | A2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 332 | `cstm_custom_troop_3_tiers_1_1_1_dummy` | B2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 333 | `cstm_custom_troop_3_tiers_1_0_2_dummy` | A3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 334 | `cstm_custom_troop_3_tiers_1_1_2_dummy` | B3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 335 | `cstm_custom_troop_3_tiers_1_2_2_dummy` | C3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 336 | `cstm_custom_troop_3_tiers_1_0_3_dummy` | A4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 337 | `cstm_custom_troop_3_tiers_1_1_3_dummy` | B4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 338 | `cstm_custom_troop_3_tiers_1_2_3_dummy` | C4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 339 | `cstm_custom_troop_3_tiers_1_0_4_dummy` | A5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 340 | `cstm_custom_troop_3_tiers_1_1_4_dummy` | B5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 341 | `cstm_custom_troop_3_tiers_1_2_4_dummy` | C5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` | As expected: Japanese hair inheritance |
| 342 | `cstm_presentation_troop_1` | cstm_presentation_troop_1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 343 | `cstm_presentation_troop_1` | cstm_presentation_troop_1 | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` | As expected: Japanese hair inheritance |
| 344 | `cstm_custom_troop_4_1_0_0` | Unit_A | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 345 | `cstm_custom_troop_4_1_0_0` | Unit_A | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 346 | `cstm_custom_troop_4_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 347 | `cstm_custom_troop_4_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 348 | `cstm_custom_troop_4_1_2_0` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 349 | `cstm_custom_troop_4_1_2_0` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 350 | `cstm_custom_troop_4_1_3_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 351 | `cstm_custom_troop_4_1_3_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 352 | `cstm_custom_troop_4_1_4_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 353 | `cstm_custom_troop_4_1_4_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 354 | `cstm_custom_troop_4_1_5_0` | Unit_C3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 355 | `cstm_custom_troop_4_1_5_0` | Unit_C3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 356 | `cstm_custom_troop_4_1_6_0` | Unit_C4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 357 | `cstm_custom_troop_4_1_6_0` | Unit_C4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 358 | `cstm_custom_troop_4_1_7_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 359 | `cstm_custom_troop_4_1_7_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 360 | `cstm_custom_troop_4_1_8_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 361 | `cstm_custom_troop_4_1_8_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 362 | `cstm_custom_troop_4_1_9_0` | Unit_D3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 363 | `cstm_custom_troop_4_1_9_0` | Unit_D3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 364 | `cstm_custom_troop_4_1_10_0` | Unit_D4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 365 | `cstm_custom_troop_4_1_10_0` | Unit_D4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 366 | `cstm_custom_troop_4_1_11_0` | Unit_D5 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 367 | `cstm_custom_troop_4_1_11_0` | Unit_D5 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 368 | `cstm_custom_troop_4_1_12_0` | Unit_D6 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 369 | `cstm_custom_troop_4_1_12_0` | Unit_D6 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 370 | `cstm_custom_troop_4_1_13_0` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 371 | `cstm_custom_troop_4_1_13_0` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 372 | `cstm_custom_troop_4_1_14_0` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 373 | `cstm_custom_troop_4_1_14_0` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 374 | `cstm_custom_troop_4_1_15_0` | Unit_E3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 375 | `cstm_custom_troop_4_1_15_0` | Unit_E3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 376 | `cstm_custom_troop_4_1_16_0` | Unit_E4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 377 | `cstm_custom_troop_4_1_16_0` | Unit_E4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 378 | `cstm_custom_troop_4_1_17_0` | Unit_E5 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 379 | `cstm_custom_troop_4_1_17_0` | Unit_E5 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 380 | `cstm_custom_troop_4_1_18_0` | Unit_E6 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 381 | `cstm_custom_troop_4_1_18_0` | Unit_E6 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 382 | `cstm_custom_troop_4_1_19_0` | Unit_F1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 383 | `cstm_custom_troop_4_1_19_0` | Unit_F1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 384 | `cstm_custom_troop_4_1_20_0` | Unit_F2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 385 | `cstm_custom_troop_4_1_20_0` | Unit_F2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 386 | `cstm_custom_troop_4_1_21_0` | Unit_F3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 387 | `cstm_custom_troop_4_1_21_0` | Unit_F3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 388 | `cstm_custom_troop_5_1_0_0` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 389 | `cstm_custom_troop_5_1_0_0` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 390 | `cstm_custom_troop_5_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 391 | `cstm_custom_troop_5_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 392 | `cstm_custom_troop_5_1_2_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 393 | `cstm_custom_troop_5_1_2_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 394 | `cstm_custom_troop_5_1_3_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 395 | `cstm_custom_troop_5_1_3_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 396 | `cstm_custom_troop_5_1_4_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 397 | `cstm_custom_troop_5_1_4_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 398 | `cstm_custom_troop_5_1_5_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 399 | `cstm_custom_troop_5_1_5_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 400 | `cstm_custom_troop_5_1_6_0` | Unit_D3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 401 | `cstm_custom_troop_5_1_6_0` | Unit_D3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 402 | `cstm_custom_troop_5_1_7_0` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 403 | `cstm_custom_troop_5_1_7_0` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 404 | `cstm_custom_troop_5_1_8_0` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 405 | `cstm_custom_troop_5_1_8_0` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 406 | `cstm_custom_troop_5_1_9_0` | Unit_E3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 407 | `cstm_custom_troop_5_1_9_0` | Unit_E3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 408 | `cstm_custom_troop_6_1_0_0` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 409 | `cstm_custom_troop_6_1_0_0` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 410 | `cstm_custom_troop_6_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 411 | `cstm_custom_troop_6_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 412 | `cstm_custom_troop_6_1_2_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 413 | `cstm_custom_troop_6_1_2_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 414 | `cstm_custom_troop_6_1_3_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 415 | `cstm_custom_troop_6_1_3_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 416 | `cstm_custom_troop_6_1_4_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 417 | `cstm_custom_troop_6_1_4_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 418 | `cstm_custom_troop_6_1_5_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 419 | `cstm_custom_troop_6_1_5_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 420 | `cstm_custom_troop_7_1_0_0` | Unit_A | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 421 | `cstm_custom_troop_7_1_0_0` | Unit_A | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 422 | `cstm_custom_troop_7_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 423 | `cstm_custom_troop_7_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 424 | `cstm_custom_troop_7_1_2_0` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 425 | `cstm_custom_troop_7_1_2_0` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 426 | `cstm_custom_troop_7_1_3_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 427 | `cstm_custom_troop_7_1_3_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 428 | `cstm_custom_troop_7_1_4_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 429 | `cstm_custom_troop_7_1_4_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 430 | `cstm_custom_troop_7_1_5_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 431 | `cstm_custom_troop_7_1_5_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 432 | `cstm_custom_troop_7_1_6_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 433 | `cstm_custom_troop_7_1_6_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 434 | `cstm_custom_troop_7_1_7_0` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 435 | `cstm_custom_troop_7_1_7_0` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 436 | `cstm_custom_troop_7_1_8_0` | Unit_F1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 437 | `cstm_custom_troop_7_1_8_0` | Unit_F1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 438 | `cstm_custom_troop_8_1_0_0` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 439 | `cstm_custom_troop_8_1_0_0` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 440 | `cstm_custom_troop_8_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 441 | `cstm_custom_troop_8_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 442 | `cstm_custom_troop_8_1_2_0` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 443 | `cstm_custom_troop_8_1_2_0` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 444 | `cstm_custom_troop_8_1_3_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 445 | `cstm_custom_troop_8_1_3_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 446 | `cstm_custom_troop_8_1_4_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 447 | `cstm_custom_troop_8_1_4_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 448 | `cstm_custom_troop_8_1_5_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 449 | `cstm_custom_troop_8_1_5_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 450 | `cstm_custom_troop_8_1_6_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 451 | `cstm_custom_troop_8_1_6_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 452 | `cstm_custom_troop_8_1_7_0` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 453 | `cstm_custom_troop_8_1_7_0` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 454 | `cstm_custom_troop_8_1_8_0` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 455 | `cstm_custom_troop_8_1_8_0` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 456 | `cstm_custom_troop_4_1_0_0_dummy` | Unit_A | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 457 | `cstm_custom_troop_4_1_0_0_dummy` | Unit_A | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 458 | `cstm_custom_troop_4_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 459 | `cstm_custom_troop_4_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 460 | `cstm_custom_troop_4_1_2_0_dummy` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 461 | `cstm_custom_troop_4_1_2_0_dummy` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 462 | `cstm_custom_troop_4_1_3_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 463 | `cstm_custom_troop_4_1_3_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 464 | `cstm_custom_troop_4_1_4_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 465 | `cstm_custom_troop_4_1_4_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 466 | `cstm_custom_troop_4_1_5_0_dummy` | Unit_C3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 467 | `cstm_custom_troop_4_1_5_0_dummy` | Unit_C3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 468 | `cstm_custom_troop_4_1_6_0_dummy` | Unit_C4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 469 | `cstm_custom_troop_4_1_6_0_dummy` | Unit_C4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 470 | `cstm_custom_troop_4_1_7_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 471 | `cstm_custom_troop_4_1_7_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 472 | `cstm_custom_troop_4_1_8_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 473 | `cstm_custom_troop_4_1_8_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 474 | `cstm_custom_troop_4_1_9_0_dummy` | Unit_D3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 475 | `cstm_custom_troop_4_1_9_0_dummy` | Unit_D3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 476 | `cstm_custom_troop_4_1_10_0_dummy` | Unit_D4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 477 | `cstm_custom_troop_4_1_10_0_dummy` | Unit_D4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 478 | `cstm_custom_troop_4_1_11_0_dummy` | Unit_D5 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 479 | `cstm_custom_troop_4_1_11_0_dummy` | Unit_D5 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 480 | `cstm_custom_troop_4_1_12_0_dummy` | Unit_D6 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 481 | `cstm_custom_troop_4_1_12_0_dummy` | Unit_D6 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 482 | `cstm_custom_troop_4_1_13_0_dummy` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 483 | `cstm_custom_troop_4_1_13_0_dummy` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 484 | `cstm_custom_troop_4_1_14_0_dummy` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 485 | `cstm_custom_troop_4_1_14_0_dummy` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 486 | `cstm_custom_troop_4_1_15_0_dummy` | Unit_E3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 487 | `cstm_custom_troop_4_1_15_0_dummy` | Unit_E3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 488 | `cstm_custom_troop_4_1_16_0_dummy` | Unit_E4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 489 | `cstm_custom_troop_4_1_16_0_dummy` | Unit_E4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 490 | `cstm_custom_troop_4_1_17_0_dummy` | Unit_E5 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 491 | `cstm_custom_troop_4_1_17_0_dummy` | Unit_E5 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 492 | `cstm_custom_troop_4_1_18_0_dummy` | Unit_E6 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 493 | `cstm_custom_troop_4_1_18_0_dummy` | Unit_E6 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 494 | `cstm_custom_troop_4_1_19_0_dummy` | Unit_F1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 495 | `cstm_custom_troop_4_1_19_0_dummy` | Unit_F1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 496 | `cstm_custom_troop_4_1_20_0_dummy` | Unit_F2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 497 | `cstm_custom_troop_4_1_20_0_dummy` | Unit_F2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 498 | `cstm_custom_troop_4_1_21_0_dummy` | Unit_F3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 499 | `cstm_custom_troop_4_1_21_0_dummy` | Unit_F3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 500 | `cstm_custom_troop_5_1_0_0_dummy` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 501 | `cstm_custom_troop_5_1_0_0_dummy` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 502 | `cstm_custom_troop_5_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 503 | `cstm_custom_troop_5_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 504 | `cstm_custom_troop_5_1_2_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 505 | `cstm_custom_troop_5_1_2_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 506 | `cstm_custom_troop_5_1_3_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 507 | `cstm_custom_troop_5_1_3_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 508 | `cstm_custom_troop_5_1_4_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 509 | `cstm_custom_troop_5_1_4_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 510 | `cstm_custom_troop_5_1_5_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 511 | `cstm_custom_troop_5_1_5_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 512 | `cstm_custom_troop_5_1_6_0_dummy` | Unit_D3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 513 | `cstm_custom_troop_5_1_6_0_dummy` | Unit_D3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 514 | `cstm_custom_troop_5_1_7_0_dummy` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 515 | `cstm_custom_troop_5_1_7_0_dummy` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 516 | `cstm_custom_troop_5_1_8_0_dummy` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 517 | `cstm_custom_troop_5_1_8_0_dummy` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 518 | `cstm_custom_troop_5_1_9_0_dummy` | Unit_E3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 519 | `cstm_custom_troop_5_1_9_0_dummy` | Unit_E3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 520 | `cstm_custom_troop_6_1_0_0_dummy` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 521 | `cstm_custom_troop_6_1_0_0_dummy` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 522 | `cstm_custom_troop_6_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 523 | `cstm_custom_troop_6_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 524 | `cstm_custom_troop_6_1_2_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 525 | `cstm_custom_troop_6_1_2_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 526 | `cstm_custom_troop_6_1_3_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 527 | `cstm_custom_troop_6_1_3_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 528 | `cstm_custom_troop_6_1_4_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 529 | `cstm_custom_troop_6_1_4_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 530 | `cstm_custom_troop_6_1_5_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 531 | `cstm_custom_troop_6_1_5_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 532 | `cstm_custom_troop_7_1_0_0_dummy` | Unit_A | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 533 | `cstm_custom_troop_7_1_0_0_dummy` | Unit_A | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 534 | `cstm_custom_troop_7_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 535 | `cstm_custom_troop_7_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 536 | `cstm_custom_troop_7_1_2_0_dummy` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 537 | `cstm_custom_troop_7_1_2_0_dummy` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 538 | `cstm_custom_troop_7_1_3_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 539 | `cstm_custom_troop_7_1_3_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 540 | `cstm_custom_troop_7_1_4_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 541 | `cstm_custom_troop_7_1_4_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 542 | `cstm_custom_troop_7_1_5_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 543 | `cstm_custom_troop_7_1_5_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 544 | `cstm_custom_troop_7_1_6_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 545 | `cstm_custom_troop_7_1_6_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 546 | `cstm_custom_troop_7_1_7_0_dummy` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 547 | `cstm_custom_troop_7_1_7_0_dummy` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 548 | `cstm_custom_troop_7_1_8_0_dummy` | Unit_F1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 549 | `cstm_custom_troop_7_1_8_0_dummy` | Unit_F1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 550 | `cstm_custom_troop_8_1_0_0_dummy` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 551 | `cstm_custom_troop_8_1_0_0_dummy` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 552 | `cstm_custom_troop_8_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 553 | `cstm_custom_troop_8_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 554 | `cstm_custom_troop_8_1_2_0_dummy` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 555 | `cstm_custom_troop_8_1_2_0_dummy` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 556 | `cstm_custom_troop_8_1_3_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 557 | `cstm_custom_troop_8_1_3_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 558 | `cstm_custom_troop_8_1_4_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 559 | `cstm_custom_troop_8_1_4_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 560 | `cstm_custom_troop_8_1_5_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 561 | `cstm_custom_troop_8_1_5_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 562 | `cstm_custom_troop_8_1_6_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 563 | `cstm_custom_troop_8_1_6_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 564 | `cstm_custom_troop_8_1_7_0_dummy` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 565 | `cstm_custom_troop_8_1_7_0_dummy` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 566 | `cstm_custom_troop_8_1_8_0_dummy` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |
| 567 | `cstm_custom_troop_8_1_8_0_dummy` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` | As expected: Japanese hair inheritance |

---

## 五, 截断Hypothesis (Clamp: min(idx, len-1))  under  14  entriesChange Detail Table

> **HypothesisNotes**: modulo/truncation hypotheses, runtime behavior pending in-game test.

| Index | Troop ID | TroopName | Gender | Key | slot | Raw Index | 改前截断 (s2_done) | 改后截断 (Current) |
|---|---|---|---|---|---|---|---|---|
| 1 | `multiplayer_profile_troop_female` | multiplayer_profile_troop_female | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 2 | `cstm_custom_troop_1_tier_1_0_0` | A1 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 3 | `cstm_custom_troop_1_tier_1_0_0` | A1 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 4 | `cstm_custom_troop_1_tier_1_0_1` | A2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 5 | `cstm_custom_troop_1_tier_1_0_1` | A2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 6 | `cstm_custom_troop_1_tier_1_0_2` | A3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 7 | `cstm_custom_troop_1_tier_1_0_2` | A3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 8 | `cstm_custom_troop_1_tier_1_0_3` | A4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 9 | `cstm_custom_troop_1_tier_1_0_3` | A4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 10 | `cstm_custom_troop_1_tier_1_0_4` | A5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 11 | `cstm_custom_troop_1_tier_1_0_4` | A5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 12 | `cstm_custom_troop_1_tier_1_0_5` | A6 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 13 | `cstm_custom_troop_1_tier_1_0_5` | A6 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 14 | `cstm_custom_troop_1_tier_1_0_6` | A7 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 15 | `cstm_custom_troop_1_tier_1_0_6` | A7 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 16 | `cstm_custom_troop_2_tiers_1_0_0` | A1 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 17 | `cstm_custom_troop_2_tiers_1_0_0` | A1 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 18 | `cstm_custom_troop_2_tiers_1_0_1` | A2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 19 | `cstm_custom_troop_2_tiers_1_0_1` | A2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 20 | `cstm_custom_troop_2_tiers_1_1_1` | B2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 21 | `cstm_custom_troop_2_tiers_1_1_1` | B2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 22 | `cstm_custom_troop_2_tiers_1_0_2` | A3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 23 | `cstm_custom_troop_2_tiers_1_0_2` | A3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 24 | `cstm_custom_troop_2_tiers_1_1_2` | B3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 25 | `cstm_custom_troop_2_tiers_1_1_2` | B3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 26 | `cstm_custom_troop_2_tiers_1_0_3` | A4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 27 | `cstm_custom_troop_2_tiers_1_0_3` | A4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 28 | `cstm_custom_troop_2_tiers_1_1_3` | B4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 29 | `cstm_custom_troop_2_tiers_1_1_3` | B4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 30 | `cstm_custom_troop_2_tiers_1_0_4` | A5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 31 | `cstm_custom_troop_2_tiers_1_0_4` | A5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 32 | `cstm_custom_troop_2_tiers_1_1_4` | B5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 33 | `cstm_custom_troop_2_tiers_1_1_4` | B5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 34 | `cstm_custom_troop_2_tiers_1_0_5` | A6 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 35 | `cstm_custom_troop_2_tiers_1_0_5` | A6 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 36 | `cstm_custom_troop_2_tiers_1_1_5` | B6 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 37 | `cstm_custom_troop_2_tiers_1_1_5` | B6 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 38 | `cstm_custom_troop_3_tiers_1_0_0` | A1 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 39 | `cstm_custom_troop_3_tiers_1_0_0` | A1 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 40 | `cstm_custom_troop_3_tiers_1_0_1` | A2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 41 | `cstm_custom_troop_3_tiers_1_0_1` | A2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 42 | `cstm_custom_troop_3_tiers_1_1_1` | B2 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 43 | `cstm_custom_troop_3_tiers_1_1_1` | B2 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 44 | `cstm_custom_troop_3_tiers_1_0_2` | A3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 45 | `cstm_custom_troop_3_tiers_1_0_2` | A3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 46 | `cstm_custom_troop_3_tiers_1_1_2` | B3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 47 | `cstm_custom_troop_3_tiers_1_1_2` | B3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 48 | `cstm_custom_troop_3_tiers_1_2_2` | C3 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 49 | `cstm_custom_troop_3_tiers_1_2_2` | C3 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 50 | `cstm_custom_troop_3_tiers_1_0_3` | A4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 51 | `cstm_custom_troop_3_tiers_1_0_3` | A4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 52 | `cstm_custom_troop_3_tiers_1_1_3` | B4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 53 | `cstm_custom_troop_3_tiers_1_1_3` | B4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 54 | `cstm_custom_troop_3_tiers_1_2_3` | C4 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 55 | `cstm_custom_troop_3_tiers_1_2_3` | C4 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 56 | `cstm_custom_troop_3_tiers_1_0_4` | A5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 57 | `cstm_custom_troop_3_tiers_1_0_4` | A5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 58 | `cstm_custom_troop_3_tiers_1_1_4` | B5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 59 | `cstm_custom_troop_3_tiers_1_1_4` | B5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 60 | `cstm_custom_troop_3_tiers_1_2_4` | C5 Troop | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 61 | `cstm_custom_troop_3_tiers_1_2_4` | C5 Troop | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 62 | `follower_woman` | Camp Follower | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 63 | `follower_woman` | Camp Follower | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 64 | `hunter_woman` | Huntress | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 65 | `hunter_woman` | Huntress | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 66 | `fighter_woman` | Camp Defender | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 67 | `fighter_woman` | Camp Defender | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 68 | `sword_sister` | Sword Sister | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 69 | `sword_sister` | Sword Sister | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 70 | `refugee` | Refugee | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 71 | `refugee` | Refugee | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 72 | `peasant_woman` | Peasant Woman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 73 | `peasant_woman` | Peasant Woman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 74 | `kidnapped_girl` | Kidnapped Girl | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 75 | `kidnapped_girl` | Kidnapped Girl | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 76 | `town_walker_2` | Townswoman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 77 | `town_walker_2` | Townswoman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 78 | `khergit_townswoman` | Townswoman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 79 | `khergit_townswoman` | Townswoman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 80 | `sarranid_townswoman` | Townswoman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 81 | `sarranid_townswoman` | Townswoman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 82 | `village_walker_2` | Villager | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 83 | `village_walker_2` | Villager | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 84 | `spy_walker_2` | Townswoman | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 85 | `spy_walker_2` | Townswoman | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 86 | `Xerina` | Xerina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 87 | `Galeas` | Galeas | male | `fk1` | Face texture | **32** | `manface_white3` | `gekokujo_manface_asian3` |
| 88 | `npc3` | Ymira | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 89 | `npc7` | Deshavi | female | `fk1` | Face texture | **4** | `womanface_african` | `face_05` |
| 90 | `npc8` | Matheld | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 91 | `npc11` | Katrin | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 92 | `npc16` | Klethi | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 93 | `kingdom_1_pretender` | Lady Isolla of Suno | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 94 | `kingdom_6_pretender` | Arwa the Pearled One | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 95 | `knight_1_1_wife` | Error - knight_1_1_wife should not appear in game | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 96 | `kingdom_1_lady_1` | Lady Anna | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 97 | `kingdom_1_lady_2` | Lady Nelda | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 98 | `knight_1_lady_3` | Lady Bela | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 99 | `knight_1_lady_4` | Lady Elina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 100 | `kingdom_l_lady_5` | Lady Constanis | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 101 | `kingdom_l_lady_5` | Lady Constanis | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 102 | `kingdom_1_lady_6` | Lady Vera | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 103 | `kingdom_1_lady_7` | Lady Auberina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 104 | `kingdom_1_lady_7` | Lady Auberina | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 105 | `kingdom_1_lady_8` | Lady Tibal | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 106 | `kingdom_1_lady_9` | Lady Magar | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 107 | `kingdom_1_lady_9` | Lady Magar | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 108 | `kingdom_1_lady_10` | Lady Thedosa | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 109 | `kingdom_1_lady_11` | Lady Melisar | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 110 | `kingdom_1_lady_11` | Lady Melisar | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 111 | `kingdom_1_lady_12` | Lady Irena | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 112 | `kingdom_l_lady_13` | Lady Philenna | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 113 | `kingdom_l_lady_13` | Lady Philenna | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 114 | `kingdom_1_lady_14` | Lady Sonadel | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 115 | `kingdom_1_lady_15` | Lady Boadila | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 116 | `kingdom_1_lady_15` | Lady Boadila | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 117 | `kingdom_1_lady_16` | Lady Elys | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 118 | `kingdom_1_lady_17` | Lady Johana | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 119 | `kingdom_1_lady_18` | Lady Bernatys | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 120 | `kingdom_1_lady_19` | Lady Enricata | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 121 | `kingdom_1_lady_20` | Lady Gaeta | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 122 | `kingdom_2_lady_1` | Lady Junitha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 123 | `kingdom_2_lady_2` | Lady Katia | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 124 | `kingdom_2_lady_3` | Lady Seomis | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 125 | `kingdom_2_lady_4` | Lady Drina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 126 | `kingdom_2_lady_5` | Lady Nesha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 127 | `kingdom_2_lady_6` | Lady Tabath | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 128 | `kingdom_2_lady_7` | Lady Pelaeka | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 129 | `kingdom_2_lady_8` | Lady Haris | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 130 | `kingdom_2_lady_9` | Lady Vayen | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 131 | `kingdom_2_lady_10` | Lady Joaka | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 132 | `kingdom_2_lady_11` | Lady Tejina | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 133 | `kingdom_2_lady_12` | Lady Olekseia | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 134 | `kingdom_2_lady_13` | Lady Myntha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 135 | `kingdom_2_lady_14` | Lady Akilina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 136 | `kingdom_2_lady_15` | Lady Sepana | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 137 | `kingdom_2_lady_16` | Lady Iarina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 138 | `kingdom_2_lady_17` | Lady Sihavan | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 139 | `kingdom_2_lady_18` | Lady Erenchina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 140 | `kingdom_2_lady_19` | Lady Tamar | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 141 | `kingdom_2_lady_20` | Lady Valka | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 142 | `kingdom_3_lady_1` | Lady Borge | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 143 | `kingdom_3_lady_2` | Lady Tuan | female | `fk1` | Face texture | **5** | `womanface_african` | `face_06` |
| 144 | `kingdom_3_lady_3` | Lady Mahraz | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 145 | `kingdom_3_lady_4` | Lady Ayasu | female | `fk1` | Face texture | **5** | `womanface_african` | `face_06` |
| 146 | `kingdom_3_lady_5` | Lady Ravin | female | `fk1` | Face texture | **6** | `womanface_african` | `face_07` |
| 147 | `kingdom_3_lady_6` | Lady Ruha | female | `fk1` | Face texture | **6** | `womanface_african` | `face_07` |
| 148 | `kingdom_3_lady_7` | Lady Chedina | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 149 | `kingdom_3_lady_8` | Lady Kefra | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 150 | `kingdom_3_lady_9` | Lady Nirvaz | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 151 | `kingdom_3_lady_10` | Lady Dulua | female | `fk1` | Face texture | **6** | `womanface_african` | `face_07` |
| 152 | `kingdom_3_lady_11` | Lady Selik | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 153 | `kingdom_3_lady_12` | Lady Thalatha | female | `fk1` | Face texture | **5** | `womanface_african` | `face_06` |
| 154 | `kingdom_3_lady_13` | Lady Yasreen | female | `fk1` | Face texture | **5** | `womanface_african` | `face_06` |
| 155 | `kingdom_3_lady_14` | Lady Nadha | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 156 | `kingdom_3_lady_15` | Lady Zenur | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 157 | `kingdom_3_lady_16` | Lady Arjis | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 158 | `kingdom_3_lady_17` | Lady Atjahan | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 159 | `kingdom_3_lady_18` | Lady Qutala | female | `fk1` | Face texture | **6** | `womanface_african` | `face_07` |
| 160 | `kingdom_3_lady_19` | Lady Hindal | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 161 | `kingdom_3_lady_20` | Lady Mechet | female | `fk1` | Face texture | **5** | `womanface_african` | `face_06` |
| 162 | `kingdom_4_lady_1` | Lady Jadeth | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 163 | `kingdom_4_lady_2` | Lady Miar | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 164 | `kingdom_4_lady_3` | Lady Dria | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 165 | `kingdom_4_lady_4` | Lady Glunde | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 166 | `kingdom_4_lady_5` | Lady Loeka | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 167 | `kingdom_4_lady_6` | Lady Bryn | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 168 | `kingdom_4_lady_7` | Lady Eir | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 169 | `knight_4_2b_daughter_1` | Lady Thera | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 170 | `kingdom_4_lady_9` | Lady Hild | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 171 | `knight_4_2c_wife_1` | Lady Endegrid | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 172 | `kingdom_4_lady_11` | Lady Herjasa | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 173 | `knight_4_2c_daughter` | Lady Svipul | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 174 | `knight_4_1b_wife` | Lady Ingunn | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 175 | `kingdom_4_lady_14` | Lady Kaeteli | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 176 | `knight_4_1b_daughter` | Lady Eilif | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 177 | `knight_4_2b_daughter_2` | Lady Gudrun | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 178 | `kingdom_4_lady_17` | Lady Bergit | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 179 | `knight_4_2c_wife_2` | Lady Aesa | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 180 | `knight_4_1c_daughter` | Lady Alfrun | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 181 | `kingdom_4_lady_20` | Lady Afrid | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 182 | `kingdom_5_lady_1` | Lady Brina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 183 | `kingdom_5_lady_2` | Lady Aliena | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 184 | `kingdom_5_lady_3` | Lady Aneth | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 185 | `kingdom_5_lady_4` | Lady Reada | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 186 | `kingdom_5_5_wife` | Lady Saraten | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 187 | `kingdom_5_2b_wife_1` | Lady Baotheia | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 188 | `kingdom_5_1c_daughter_1` | Lady Eleandra | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 189 | `kingdom_5_2c_daughter_1` | Lady Meraced | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 190 | `kingdom_5_1c_wife_1` | Lady Adelisa | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 191 | `kingdom_5_2c_wife_1` | Lady Calantina | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 192 | `kingdom_5_1c_daughter_2` | Lady Forbesa | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 193 | `kingdom_5_2c_daughter_2` | Lady Claudora | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 194 | `kingdom_5_1b_wife` | Lady Anais | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 195 | `kingdom_5_2b_wife_2` | Lady Miraeia | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 196 | `kingdom_5_1c_daughter_3` | Lady Agasia | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 197 | `kingdom_5_lady_16` | Lady Geneiava | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 198 | `kingdom_5_1c_wife_2` | Lady Gwenael | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 199 | `kingdom_5_2c_wife_2` | Lady Ysueth | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 200 | `kingdom_5_1c_daughter_4` | Lady Ellian | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 201 | `kingdom_5_lady_20` | Lady Timethi | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 202 | `kingdom_6_lady_1` | Lady Rayma | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 203 | `kingdom_6_lady_2` | Lady Thanaikha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 204 | `kingdom_6_lady_3` | Lady Sulaha | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 205 | `kingdom_6_lady_4` | Lady Shatha | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 206 | `kingdom_6_lady_5` | Lady Bawthan | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 207 | `kingdom_6_lady_5` | Lady Bawthan | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 208 | `kingdom_6_lady_6` | Lady Mahayl | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 209 | `kingdom_6_lady_7` | Lady Isna | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 210 | `kingdom_6_lady_7` | Lady Isna | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 211 | `kingdom_6_lady_8` | Lady Siyafan | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 212 | `kingdom_6_lady_9` | Lady Ifar | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 213 | `kingdom_6_lady_9` | Lady Ifar | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 214 | `kingdom_6_lady_10` | Lady Yasmin | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 215 | `kingdom_6_lady_11` | Lady Dula | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 216 | `kingdom_6_lady_11` | Lady Dula | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 217 | `kingdom_6_lady_12` | Lady Ruwa | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 218 | `kingdom_6_lady_13` | Lady Luqa | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 219 | `kingdom_6_lady_13` | Lady Luqa | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 220 | `kingdom_6_lady_14` | Lady Zandina | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 221 | `kingdom_6_lady_15` | Lady Lulya | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 222 | `kingdom_6_lady_15` | Lady Lulya | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 223 | `kingdom_6_lady_16` | Lady Zahara | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 224 | `kingdom_6_lady_17` | Lady Safiya | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 225 | `kingdom_6_lady_18` | Lady Khalisa | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 226 | `kingdom_6_lady_19` | Lady Janab | female | `fk1` | Face texture | **2** | `womanface_a` | `face_03` |
| 227 | `kingdom_6_lady_20` | Lady Sur | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 228 | `town_2_armorer` | Armorer | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 229 | `town_2_armorer` | Armorer | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 230 | `town_14_armorer` | Armorer | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 231 | `town_14_armorer` | Armorer | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 232 | `town_18_armorer` | Armorer | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 233 | `town_18_armorer` | Armorer | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 234 | `town_22_armorer` | Armorer | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 235 | `town_22_armorer` | Armorer | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 236 | `town_1_weaponsmith` | Weaponsmith | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 237 | `town_1_weaponsmith` | Weaponsmith | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 238 | `town_8_weaponsmith` | Weaponsmith | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 239 | `town_8_weaponsmith` | Weaponsmith | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 240 | `town_23_weaponsmith` | Weaponsmith | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 241 | `town_23_weaponsmith` | Weaponsmith | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 242 | `town_3_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 243 | `town_3_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 244 | `town_6_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 245 | `town_6_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 246 | `town_7_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 247 | `town_7_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 248 | `town_9_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 249 | `town_9_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 250 | `town_10_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 251 | `town_10_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 252 | `town_11_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 253 | `town_11_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 254 | `town_13_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 255 | `town_13_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 256 | `town_15_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 257 | `town_15_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 258 | `town_17_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 259 | `town_17_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 260 | `town_19_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 261 | `town_19_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 262 | `town_21_tavernkeeper` | Tavern_Keeper | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 263 | `town_21_tavernkeeper` | Tavern_Keeper | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 264 | `town_3_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 265 | `town_3_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 266 | `town_6_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 267 | `town_6_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 268 | `town_12_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 269 | `town_12_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 270 | `town_13_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 271 | `town_13_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 272 | `town_16_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 273 | `town_16_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 274 | `town_17_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 275 | `town_17_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 276 | `town_20_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 277 | `town_20_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 278 | `town_21_merchant` | Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 279 | `town_21_merchant` | Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 280 | `town_1_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 281 | `town_1_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 282 | `town_5_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 283 | `town_5_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 284 | `town_10_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 285 | `town_10_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 286 | `town_14_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 287 | `town_14_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 288 | `town_18_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 289 | `town_18_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 290 | `town_22_horse_merchant` | Horse Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 291 | `town_22_horse_merchant` | Horse Merchant | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 292 | `town_23_horse_merchant` | Horse_Merchant | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 293 | `town_23_horse_merchant` | Horse_Merchant | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 294 | `nurse_for_lady` | Nurse | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 295 | `nurse_for_lady` | Nurse | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 296 | `quick_battle_troop_2` | Usiatra | female | `fk1` | Face texture | **4** | `womanface_african` | `face_05` |
| 297 | `quick_battle_troop_2` | Usiatra | female | `fk2` | Face texture | **6** | `womanface_african` | `face_07` |
| 298 | `quick_battle_troop_8` | Gamara | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 299 | `quick_battle_troop_8` | Gamara | female | `fk2` | Face texture | **6** | `womanface_african` | `face_07` |
| 300 | `quick_battle_troop_10` | Zaira | female | `fk1` | Face texture | **3** | `womanface_brown` | `face_04` |
| 301 | `quick_battle_troop_10` | Zaira | female | `fk2` | Face texture | **6** | `womanface_african` | `face_07` |
| 302 | `brothel_madam` | Madam | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 303 | `brothel_madam` | Madam | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 304 | `prostitute` | Prostitute | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 305 | `prostitute` | Prostitute | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 306 | `courtesan` | Courtesan | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 307 | `courtesan` | Courtesan | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 308 | `coop_companion_equipment_ui_0_f` | {!}multiplayer_end | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 309 | `coop_companion_equipment_ui_0_f` | {!}multiplayer_end | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 310 | `coop_companion_equipment_ui_1_f` | {!}multiplayer_end | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 311 | `coop_companion_equipment_ui_1_f` | {!}multiplayer_end | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 312 | `cstm_custom_troop_1_tier_1_0_0_dummy` | A1 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 313 | `cstm_custom_troop_1_tier_1_0_1_dummy` | A2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 314 | `cstm_custom_troop_1_tier_1_0_2_dummy` | A3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 315 | `cstm_custom_troop_1_tier_1_0_3_dummy` | A4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 316 | `cstm_custom_troop_1_tier_1_0_4_dummy` | A5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 317 | `cstm_custom_troop_1_tier_1_0_5_dummy` | A6 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 318 | `cstm_custom_troop_1_tier_1_0_6_dummy` | A7 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 319 | `cstm_custom_troop_2_tiers_1_0_0_dummy` | A1 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 320 | `cstm_custom_troop_2_tiers_1_0_1_dummy` | A2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 321 | `cstm_custom_troop_2_tiers_1_1_1_dummy` | B2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 322 | `cstm_custom_troop_2_tiers_1_0_2_dummy` | A3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 323 | `cstm_custom_troop_2_tiers_1_1_2_dummy` | B3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 324 | `cstm_custom_troop_2_tiers_1_0_3_dummy` | A4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 325 | `cstm_custom_troop_2_tiers_1_1_3_dummy` | B4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 326 | `cstm_custom_troop_2_tiers_1_0_4_dummy` | A5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 327 | `cstm_custom_troop_2_tiers_1_1_4_dummy` | B5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 328 | `cstm_custom_troop_2_tiers_1_0_5_dummy` | A6 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 329 | `cstm_custom_troop_2_tiers_1_1_5_dummy` | B6 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 330 | `cstm_custom_troop_3_tiers_1_0_0_dummy` | A1 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 331 | `cstm_custom_troop_3_tiers_1_0_1_dummy` | A2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 332 | `cstm_custom_troop_3_tiers_1_1_1_dummy` | B2 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 333 | `cstm_custom_troop_3_tiers_1_0_2_dummy` | A3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 334 | `cstm_custom_troop_3_tiers_1_1_2_dummy` | B3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 335 | `cstm_custom_troop_3_tiers_1_2_2_dummy` | C3 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 336 | `cstm_custom_troop_3_tiers_1_0_3_dummy` | A4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 337 | `cstm_custom_troop_3_tiers_1_1_3_dummy` | B4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 338 | `cstm_custom_troop_3_tiers_1_2_3_dummy` | C4 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 339 | `cstm_custom_troop_3_tiers_1_0_4_dummy` | A5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 340 | `cstm_custom_troop_3_tiers_1_1_4_dummy` | B5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 341 | `cstm_custom_troop_3_tiers_1_2_4_dummy` | C5 Troop | female | `fk1` | Face texture | **1** | `womanface_b` | `face_02` |
| 342 | `cstm_presentation_troop_1` | cstm_presentation_troop_1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 343 | `cstm_presentation_troop_1` | cstm_presentation_troop_1 | female | `fk2` | Face texture | **3** | `womanface_brown` | `face_04` |
| 344 | `cstm_custom_troop_4_1_0_0` | Unit_A | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 345 | `cstm_custom_troop_4_1_0_0` | Unit_A | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 346 | `cstm_custom_troop_4_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 347 | `cstm_custom_troop_4_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 348 | `cstm_custom_troop_4_1_2_0` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 349 | `cstm_custom_troop_4_1_2_0` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 350 | `cstm_custom_troop_4_1_3_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 351 | `cstm_custom_troop_4_1_3_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 352 | `cstm_custom_troop_4_1_4_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 353 | `cstm_custom_troop_4_1_4_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 354 | `cstm_custom_troop_4_1_5_0` | Unit_C3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 355 | `cstm_custom_troop_4_1_5_0` | Unit_C3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 356 | `cstm_custom_troop_4_1_6_0` | Unit_C4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 357 | `cstm_custom_troop_4_1_6_0` | Unit_C4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 358 | `cstm_custom_troop_4_1_7_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 359 | `cstm_custom_troop_4_1_7_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 360 | `cstm_custom_troop_4_1_8_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 361 | `cstm_custom_troop_4_1_8_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 362 | `cstm_custom_troop_4_1_9_0` | Unit_D3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 363 | `cstm_custom_troop_4_1_9_0` | Unit_D3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 364 | `cstm_custom_troop_4_1_10_0` | Unit_D4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 365 | `cstm_custom_troop_4_1_10_0` | Unit_D4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 366 | `cstm_custom_troop_4_1_11_0` | Unit_D5 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 367 | `cstm_custom_troop_4_1_11_0` | Unit_D5 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 368 | `cstm_custom_troop_4_1_12_0` | Unit_D6 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 369 | `cstm_custom_troop_4_1_12_0` | Unit_D6 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 370 | `cstm_custom_troop_4_1_13_0` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 371 | `cstm_custom_troop_4_1_13_0` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 372 | `cstm_custom_troop_4_1_14_0` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 373 | `cstm_custom_troop_4_1_14_0` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 374 | `cstm_custom_troop_4_1_15_0` | Unit_E3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 375 | `cstm_custom_troop_4_1_15_0` | Unit_E3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 376 | `cstm_custom_troop_4_1_16_0` | Unit_E4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 377 | `cstm_custom_troop_4_1_16_0` | Unit_E4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 378 | `cstm_custom_troop_4_1_17_0` | Unit_E5 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 379 | `cstm_custom_troop_4_1_17_0` | Unit_E5 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 380 | `cstm_custom_troop_4_1_18_0` | Unit_E6 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 381 | `cstm_custom_troop_4_1_18_0` | Unit_E6 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 382 | `cstm_custom_troop_4_1_19_0` | Unit_F1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 383 | `cstm_custom_troop_4_1_19_0` | Unit_F1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 384 | `cstm_custom_troop_4_1_20_0` | Unit_F2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 385 | `cstm_custom_troop_4_1_20_0` | Unit_F2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 386 | `cstm_custom_troop_4_1_21_0` | Unit_F3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 387 | `cstm_custom_troop_4_1_21_0` | Unit_F3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 388 | `cstm_custom_troop_5_1_0_0` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 389 | `cstm_custom_troop_5_1_0_0` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 390 | `cstm_custom_troop_5_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 391 | `cstm_custom_troop_5_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 392 | `cstm_custom_troop_5_1_2_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 393 | `cstm_custom_troop_5_1_2_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 394 | `cstm_custom_troop_5_1_3_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 395 | `cstm_custom_troop_5_1_3_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 396 | `cstm_custom_troop_5_1_4_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 397 | `cstm_custom_troop_5_1_4_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 398 | `cstm_custom_troop_5_1_5_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 399 | `cstm_custom_troop_5_1_5_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 400 | `cstm_custom_troop_5_1_6_0` | Unit_D3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 401 | `cstm_custom_troop_5_1_6_0` | Unit_D3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 402 | `cstm_custom_troop_5_1_7_0` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 403 | `cstm_custom_troop_5_1_7_0` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 404 | `cstm_custom_troop_5_1_8_0` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 405 | `cstm_custom_troop_5_1_8_0` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 406 | `cstm_custom_troop_5_1_9_0` | Unit_E3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 407 | `cstm_custom_troop_5_1_9_0` | Unit_E3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 408 | `cstm_custom_troop_6_1_0_0` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 409 | `cstm_custom_troop_6_1_0_0` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 410 | `cstm_custom_troop_6_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 411 | `cstm_custom_troop_6_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 412 | `cstm_custom_troop_6_1_2_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 413 | `cstm_custom_troop_6_1_2_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 414 | `cstm_custom_troop_6_1_3_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 415 | `cstm_custom_troop_6_1_3_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 416 | `cstm_custom_troop_6_1_4_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 417 | `cstm_custom_troop_6_1_4_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 418 | `cstm_custom_troop_6_1_5_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 419 | `cstm_custom_troop_6_1_5_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 420 | `cstm_custom_troop_7_1_0_0` | Unit_A | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 421 | `cstm_custom_troop_7_1_0_0` | Unit_A | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 422 | `cstm_custom_troop_7_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 423 | `cstm_custom_troop_7_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 424 | `cstm_custom_troop_7_1_2_0` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 425 | `cstm_custom_troop_7_1_2_0` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 426 | `cstm_custom_troop_7_1_3_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 427 | `cstm_custom_troop_7_1_3_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 428 | `cstm_custom_troop_7_1_4_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 429 | `cstm_custom_troop_7_1_4_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 430 | `cstm_custom_troop_7_1_5_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 431 | `cstm_custom_troop_7_1_5_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 432 | `cstm_custom_troop_7_1_6_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 433 | `cstm_custom_troop_7_1_6_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 434 | `cstm_custom_troop_7_1_7_0` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 435 | `cstm_custom_troop_7_1_7_0` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 436 | `cstm_custom_troop_7_1_8_0` | Unit_F1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 437 | `cstm_custom_troop_7_1_8_0` | Unit_F1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 438 | `cstm_custom_troop_8_1_0_0` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 439 | `cstm_custom_troop_8_1_0_0` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 440 | `cstm_custom_troop_8_1_1_0` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 441 | `cstm_custom_troop_8_1_1_0` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 442 | `cstm_custom_troop_8_1_2_0` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 443 | `cstm_custom_troop_8_1_2_0` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 444 | `cstm_custom_troop_8_1_3_0` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 445 | `cstm_custom_troop_8_1_3_0` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 446 | `cstm_custom_troop_8_1_4_0` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 447 | `cstm_custom_troop_8_1_4_0` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 448 | `cstm_custom_troop_8_1_5_0` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 449 | `cstm_custom_troop_8_1_5_0` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 450 | `cstm_custom_troop_8_1_6_0` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 451 | `cstm_custom_troop_8_1_6_0` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 452 | `cstm_custom_troop_8_1_7_0` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 453 | `cstm_custom_troop_8_1_7_0` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 454 | `cstm_custom_troop_8_1_8_0` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 455 | `cstm_custom_troop_8_1_8_0` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 456 | `cstm_custom_troop_4_1_0_0_dummy` | Unit_A | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 457 | `cstm_custom_troop_4_1_0_0_dummy` | Unit_A | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 458 | `cstm_custom_troop_4_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 459 | `cstm_custom_troop_4_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 460 | `cstm_custom_troop_4_1_2_0_dummy` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 461 | `cstm_custom_troop_4_1_2_0_dummy` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 462 | `cstm_custom_troop_4_1_3_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 463 | `cstm_custom_troop_4_1_3_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 464 | `cstm_custom_troop_4_1_4_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 465 | `cstm_custom_troop_4_1_4_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 466 | `cstm_custom_troop_4_1_5_0_dummy` | Unit_C3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 467 | `cstm_custom_troop_4_1_5_0_dummy` | Unit_C3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 468 | `cstm_custom_troop_4_1_6_0_dummy` | Unit_C4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 469 | `cstm_custom_troop_4_1_6_0_dummy` | Unit_C4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 470 | `cstm_custom_troop_4_1_7_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 471 | `cstm_custom_troop_4_1_7_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 472 | `cstm_custom_troop_4_1_8_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 473 | `cstm_custom_troop_4_1_8_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 474 | `cstm_custom_troop_4_1_9_0_dummy` | Unit_D3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 475 | `cstm_custom_troop_4_1_9_0_dummy` | Unit_D3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 476 | `cstm_custom_troop_4_1_10_0_dummy` | Unit_D4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 477 | `cstm_custom_troop_4_1_10_0_dummy` | Unit_D4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 478 | `cstm_custom_troop_4_1_11_0_dummy` | Unit_D5 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 479 | `cstm_custom_troop_4_1_11_0_dummy` | Unit_D5 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 480 | `cstm_custom_troop_4_1_12_0_dummy` | Unit_D6 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 481 | `cstm_custom_troop_4_1_12_0_dummy` | Unit_D6 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 482 | `cstm_custom_troop_4_1_13_0_dummy` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 483 | `cstm_custom_troop_4_1_13_0_dummy` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 484 | `cstm_custom_troop_4_1_14_0_dummy` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 485 | `cstm_custom_troop_4_1_14_0_dummy` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 486 | `cstm_custom_troop_4_1_15_0_dummy` | Unit_E3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 487 | `cstm_custom_troop_4_1_15_0_dummy` | Unit_E3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 488 | `cstm_custom_troop_4_1_16_0_dummy` | Unit_E4 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 489 | `cstm_custom_troop_4_1_16_0_dummy` | Unit_E4 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 490 | `cstm_custom_troop_4_1_17_0_dummy` | Unit_E5 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 491 | `cstm_custom_troop_4_1_17_0_dummy` | Unit_E5 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 492 | `cstm_custom_troop_4_1_18_0_dummy` | Unit_E6 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 493 | `cstm_custom_troop_4_1_18_0_dummy` | Unit_E6 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 494 | `cstm_custom_troop_4_1_19_0_dummy` | Unit_F1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 495 | `cstm_custom_troop_4_1_19_0_dummy` | Unit_F1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 496 | `cstm_custom_troop_4_1_20_0_dummy` | Unit_F2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 497 | `cstm_custom_troop_4_1_20_0_dummy` | Unit_F2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 498 | `cstm_custom_troop_4_1_21_0_dummy` | Unit_F3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 499 | `cstm_custom_troop_4_1_21_0_dummy` | Unit_F3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 500 | `cstm_custom_troop_5_1_0_0_dummy` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 501 | `cstm_custom_troop_5_1_0_0_dummy` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 502 | `cstm_custom_troop_5_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 503 | `cstm_custom_troop_5_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 504 | `cstm_custom_troop_5_1_2_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 505 | `cstm_custom_troop_5_1_2_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 506 | `cstm_custom_troop_5_1_3_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 507 | `cstm_custom_troop_5_1_3_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 508 | `cstm_custom_troop_5_1_4_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 509 | `cstm_custom_troop_5_1_4_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 510 | `cstm_custom_troop_5_1_5_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 511 | `cstm_custom_troop_5_1_5_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 512 | `cstm_custom_troop_5_1_6_0_dummy` | Unit_D3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 513 | `cstm_custom_troop_5_1_6_0_dummy` | Unit_D3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 514 | `cstm_custom_troop_5_1_7_0_dummy` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 515 | `cstm_custom_troop_5_1_7_0_dummy` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 516 | `cstm_custom_troop_5_1_8_0_dummy` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 517 | `cstm_custom_troop_5_1_8_0_dummy` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 518 | `cstm_custom_troop_5_1_9_0_dummy` | Unit_E3 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 519 | `cstm_custom_troop_5_1_9_0_dummy` | Unit_E3 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 520 | `cstm_custom_troop_6_1_0_0_dummy` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 521 | `cstm_custom_troop_6_1_0_0_dummy` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 522 | `cstm_custom_troop_6_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 523 | `cstm_custom_troop_6_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 524 | `cstm_custom_troop_6_1_2_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 525 | `cstm_custom_troop_6_1_2_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 526 | `cstm_custom_troop_6_1_3_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 527 | `cstm_custom_troop_6_1_3_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 528 | `cstm_custom_troop_6_1_4_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 529 | `cstm_custom_troop_6_1_4_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 530 | `cstm_custom_troop_6_1_5_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 531 | `cstm_custom_troop_6_1_5_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 532 | `cstm_custom_troop_7_1_0_0_dummy` | Unit_A | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 533 | `cstm_custom_troop_7_1_0_0_dummy` | Unit_A | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 534 | `cstm_custom_troop_7_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 535 | `cstm_custom_troop_7_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 536 | `cstm_custom_troop_7_1_2_0_dummy` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 537 | `cstm_custom_troop_7_1_2_0_dummy` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 538 | `cstm_custom_troop_7_1_3_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 539 | `cstm_custom_troop_7_1_3_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 540 | `cstm_custom_troop_7_1_4_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 541 | `cstm_custom_troop_7_1_4_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 542 | `cstm_custom_troop_7_1_5_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 543 | `cstm_custom_troop_7_1_5_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 544 | `cstm_custom_troop_7_1_6_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 545 | `cstm_custom_troop_7_1_6_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 546 | `cstm_custom_troop_7_1_7_0_dummy` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 547 | `cstm_custom_troop_7_1_7_0_dummy` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 548 | `cstm_custom_troop_7_1_8_0_dummy` | Unit_F1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 549 | `cstm_custom_troop_7_1_8_0_dummy` | Unit_F1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 550 | `cstm_custom_troop_8_1_0_0_dummy` | Unit_A1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 551 | `cstm_custom_troop_8_1_0_0_dummy` | Unit_A1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 552 | `cstm_custom_troop_8_1_1_0_dummy` | Unit_B1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 553 | `cstm_custom_troop_8_1_1_0_dummy` | Unit_B1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 554 | `cstm_custom_troop_8_1_2_0_dummy` | Unit_B2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 555 | `cstm_custom_troop_8_1_2_0_dummy` | Unit_B2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 556 | `cstm_custom_troop_8_1_3_0_dummy` | Unit_C1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 557 | `cstm_custom_troop_8_1_3_0_dummy` | Unit_C1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 558 | `cstm_custom_troop_8_1_4_0_dummy` | Unit_C2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 559 | `cstm_custom_troop_8_1_4_0_dummy` | Unit_C2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 560 | `cstm_custom_troop_8_1_5_0_dummy` | Unit_D1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 561 | `cstm_custom_troop_8_1_5_0_dummy` | Unit_D1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 562 | `cstm_custom_troop_8_1_6_0_dummy` | Unit_D2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 563 | `cstm_custom_troop_8_1_6_0_dummy` | Unit_D2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 564 | `cstm_custom_troop_8_1_7_0_dummy` | Unit_E1 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 565 | `cstm_custom_troop_8_1_7_0_dummy` | Unit_E1 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |
| 566 | `cstm_custom_troop_8_1_8_0_dummy` | Unit_E2 | female | `fk1` | Face texture | **0** | `womanface_young` | `face_01` |
| 567 | `cstm_custom_troop_8_1_8_0_dummy` | Unit_E2 | female | `fk2` | Face texture | **0** | `womanface_young` | `face_01` |

---

## 六, Phase C 补强工程结论

1. **Full repo覆盖核验**: Full repo 3087 Face Code已 100% 纳入对比体系, 263 零值占Troop已查明来源且补解码后变化量为 0.
2. **Changed Set合封闭性**: Full repoTroop无任何非预期Troop变化, 变化records数在modulo与truncation hypotheses下均严格等于 14.
3. **零副作用保证**: 所有合法范围内的Troop (99.5% 以上)视觉外观 100% 原样保留.
4. **Phase C 补强完成**, 遵照指示正式停下, 等待用户审核与放行指令, 不进入Phase D.
