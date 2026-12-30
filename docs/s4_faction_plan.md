# S4 Faction Expansion Planning Report (1493 Meio Incident Layout)

> **Note**: Design & historical research report only (no code edits or faction registration).

---

## 1. Engine Constraint: Why 9 Major Kingdoms?
- Dickplomacy Reloaded caps kingdom slots at `fac_kingdom_1`–`fac_kingdom_9` (9 total).
  - Slots 1–6: original 6 kingdoms.
  - Slot 7: `fac_kingdom_7 Hosokawa_Clan` (occupied in S4 Phase 1).
  - **Only 2 slots remain**: `fac_kingdom_8` and `fac_kingdom_9`.
- Minor factions cannot participate in `[kingdoms_begin, kingdoms_end)` loops (diplomacy/war/peace, fief tax/garrison, marshal campaigns); they behave only as wandering bandit/patrol parties. Full daimyo gameplay requires kingdom slots.

---

## 2. Two Kingdom Candidate Slots (1493 Historical Anchors)
1. **Candidate 1 — Etchu Kubo / Orthodox Shogunate (`fac_kingdom_8 Ashikaga_Exile`)**
   - Monarch: **Ashikaga Yoshiki** (later Yoshitane)
   - Core holdings: Hojozu Castle (Etchu), Imizu, parts of Echizen
   - Kamon: Ashikaga two-bar (*futatsuhikiryo*)
   - Role: Direct rival of Hosokawa Masamoto; escaped captivity to establish the Hojozu shogunate with Jinbo Nagakiyo and Hatakeyama Hisanobu.
2. **Candidate 2 — Suo Ouchi Clan (`fac_kingdom_9 Ouchi_Clan`)**
   - Monarch: **Ouchi Yoshioki** / regent father **Ouchi Masahiro**
   - Core holdings: Yamaguchi, Shizuki, Moji (Saigoku hegemon)
   - Kamon: Ouchi diamond (*Ouchi-bishi*)
   - Role: Controls Ming/Joseon trade and strong navy; strategic counterweight to Kyoto Hosokawa.

---

## 3. Historical Figure Verification (1493 Meio Year 2)

| Figure | 1493 Historical Role | Planned Faction | Reliability | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Ashikaga Yoshiki** | 10th Shogun (deposed/exiled) | Etchu Kubo (monarch) | Reliable | Captured Apr 1493, escaped leap-Apr to Etchu |
| **Hosokawa Masamoto** | Kanrei, coup mastermind | Hosokawa (monarch) | Reliable | Installed Yoshizumi, ruled as "Half-Shogun" |
| **Ashikaga Yoshizumi** | Puppet 11th Shogun | Hosokawa (ally/nominal) | Reliable (name TBD) | Named Yoshito in 1493, Yoshitaka 1494, Yoshizumi 1502 |
| **Hatakeyama Masanaga** | Former Kanrei, Bishu head | **Deceased (DO NOT USE)** | Very reliable | **Committed seppuku Apr 25, 1493 at Shokakuji!** |
| **Hatakeyama Hisanobu** | Masanaga's son & heir | Etchu Kubo (general) | Reliable | Fled to Kii, vowed vengeance vs. Hosokawa |
| **Jinbo Nagakiyo** | Etchu shugodai | Etchu Kubo (lord) | Reliable | Hosted Yoshiki at Hojozu |
| **Ouchi Masahiro** | 14th Ouchi head (ill) | Ouchi (retired/advisor) | Reliable | Stroke in 1493, handed power to Yoshioki; died 1495 |
| **Ouchi Yoshioki** | 15th Ouchi head (acting) | Ouchi (effective monarch) | Reliable | De facto ruler in 1493 |
| **Naito Hironori** | Senior vassal, Nagato | Ouchi (lord) | Reliable | Trade & admin official (killed 1495) |
| **Sue Takehiro** | Sue clan head | Ouchi (lord) | Reliable | Senior general active in Suo/Nagato |

---

## 4. Overflow Clan Handling
With only 3 Japan kingdom slots in this earlier plan, excess clans were assigned either as **vassal lords** (Hatakeyama Hisanobu vs. Motoie; Miyoshi Yukinaga, Kozai, Yakushiji) or **special party templates** (Ise Soun / Hojo guerrillas, Rokkaku/Koga remnants, Ikko-ikki rebels).

## 5. Required Assets Before Implementation
- Tableau banner textures (Ashikaga two-bar, Ouchi diamond).
- Coordinates for Hojozu/Takaoka/Toyama and Yamaguchi/Hofu/Shimonoseki.
- Historical title translations (Seii Taishogun / Etchu Kubo, Suo no Suke / Jibu Shoyu).
