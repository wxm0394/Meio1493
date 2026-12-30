# S4 Alpha Faction, Lord Roster & Geographic Mapping Plan

> **Phase Note**: Phase 0 read-only design table. Strictly follows D1–D10 and adult red lines.

---

## 1. Seven Japanese Factions Mapping (Relative to Original Geography)

| Original ID | Original Name | Calradia Region | 1493 Japan Faction | Japan Region | Kamon / Color | Culture ID |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `fac_kingdom_1` | Swadia | Central-East plains | **South Omi Rokkaku** | Kannonji, S. Omi | Rindo / `0xEE7744` | `fac_culture_1` |
| `fac_kingdom_2` | Vaegirs | NE snow & forests | **Etchu Kubo (Ashikaga Exile)** | Hojozu, Etchu | Two-bar / `0xCCBB99` | `fac_culture_2` |
| `fac_kingdom_3` | Khergits | SE steppe hills | **Kawachi/Kii Hatakeyama** | Takaya, Kawachi/Kii | Kanawa-biki / `0xCC99FF` | `fac_culture_3` |
| `fac_kingdom_4` | Nords | NW fjords/coast | **Echizen Asakura** | Ichijodani, Echizen | Mitsu-mokko / `0x33DDDD` | `fac_culture_4` |
| `fac_kingdom_5` | Rhodoks | SW highlands/ports | **Suo Ouchi** | Yamaguchi, Suo/Nagato | Ouchi-bishi / `0x33DD33` | `fac_culture_5` |
| `fac_kingdom_6` | Sarranids | South desert coast | **Tajima Yamana** | Konosumiyama, Tajima | Two-bar / `0xDDDD33` | `fac_culture_6` |
| `fac_kingdom_7` | Hosokawa Clan | Central-West hub | **Kyoto Hosokawa Keicho** | Kyoto / Settsu | Nine-stars / `0x2A52BE` | `fac_culture_1` |

---

## 2. Hosokawa (`fac_kingdom_7`) Stronghold Split Plan
Split original Swadia (`fac_kingdom_1`) into two Kinai powers:
- **Hosokawa (`fac_kingdom_7`)**: `p_town_6` (Praven -> Kyoto Muromachi), `p_town_4` (Suno -> Akutagawayama), 4 castles (`p_castle_20` Yodo, `p_castle_26` Koshimizu, `p_castle_27` Ibaraki, `p_castle_35` Itami), ~10 villages.
- **Rokkaku (`fac_kingdom_1`)**: `p_town_7` (Uxkhal -> Kannonji), `p_town_16` (Dhirim -> Minakuchi), 4 castles (`p_castle_6` Nagahara, `p_castle_13` Azai, `p_castle_24` Hachimanyama, `p_castle_25` Sasaki), ~11 villages.

In `module_scripts.py` (`game_start`), reassign `p_town_6`, `p_town_4`, and the 4 castles to `fac_kingdom_7`; assign `trp_kingdom_7_lord` (Hosokawa Masamoto) to `p_town_6` and move `knight_1_8`–`knight_1_14` into `fac_kingdom_7`.

---

## 3. Monarch & Lord Rosters with Historical Verification Tags

### Faction 1: South Omi Rokkaku (`fac_kingdom_1`, Kannonji)
| Slot ID | Name | Title | Verification | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_1_lord` | Rokkaku Takayori | Omi Shugo / Daimyo | Reliable | Twice resisted shogunate expeditions via guerrilla war |
| `trp_knight_1_1` | Yamauchi Naritsuna | Shugodai / Elder | Reliable | Key retainer |
| `trp_knight_1_2` | Gamo Sadahide | Lord of Hino | Reliable | Great-great-grandfather of Gamo Ujisato |
| `trp_knight_1_3` | Goto Takaharu | Senior Retainer | Reliable | One of the "Two Fujis" |
| `trp_knight_1_4` | Shindo Sadaharu | Elder | Reliable | Senior Rokkaku administrator |
| `trp_knight_1_5` | Tomo Naganobu | Koga Tomo Head | Reliable | Leader among 53 Koga families |
| `trp_knight_1_6` | Mochizuki Yoshimine | Koga Mochizuki Head | Reliable | Ambush/espionage specialist |
| `trp_knight_1_7` | Mikumo Sadamochi | Lord of Bodaiji | Reliable | Koga Mikumo leader |

### Faction 2: Etchu Kubo (`fac_kingdom_2`, Hojozu)
| Slot ID | Name | Title | Verification | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_2_lord` | Ashikaga Yoshiki | Exiled Shogun | Reliable | Deposed Apr 1493, fled to Etchu |
| `trp_knight_2_1` | Jinbo Nagakiyo | Etchu Shugodai | Reliable | Host of Hojozu shogunate |
| `trp_knight_2_2` | Shiina Yoshitane | Lord of Matsukura | Reliable | Loyal to Yoshiki |
| `trp_knight_2_3` | Ishiguro Mitsuyoshi | Tonami Kokujin | TBD verify | Jinbo ally |
| `trp_knight_2_4` | Hosokawa Masaharu | Bitchu Shugo | Reliable | Anti-Masamoto Yoshiki loyalist |
| `trp_knight_2_5` | Awaya Motozane | Gokoshu | TBD verify | Wakasa Takeda ally |
| `trp_knight_2_6` | Kurakawa Kiyofusa | Etchu Samurai | TBD verify | Local retainer |
| `trp_knight_2_7` | Sugihara Morishige | Hojozu Bugyo | Fictional/borrowed | Filler retainer |

### Faction 3: Kawachi/Kii Hatakeyama (`fac_kingdom_3`, Takaya)
| Slot ID | Name | Title | Verification | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_3_lord` | Hatakeyama Hisanobu | Bishu Head / Daimyo | Reliable | Son of Masanaga (who died Apr 25, 1493 — excluded!) |
| `trp_knight_3_1` | Yusa Naganao | Bishu Shugodai | Reliable | Chief commander |
| `trp_knight_3_2` | Yukawa Naoharu | Kii Kokujin Leader | Reliable | Loyal Kii magnate |
| `trp_knight_3_3` | Nobe Yoshimitsu | Kii Samurai | TBD verify | Local retainer |
| `trp_knight_3_4` | Negoroji Gen'i | Monk Commander | TBD verify | Negoro-ji leader |
| `trp_knight_3_5` | Suzuki Shigekatsu | Saika Head | TBD verify | Early Saika leader |
| `trp_knight_3_6` | Okazaki Masashige | Kii Jizamurai | Fictional | Representative local samurai |
| `trp_knight_3_7` | Shibayama Hideyoshi | Kawachi Ronin | Fictional | Displaced Kawachi leader |

### Faction 4: Echizen Asakura (`fac_kingdom_4`, Ichijodani)
| Slot ID | Name | Title | Verification | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_4_lord` | Asakura Sadakage | Echizen Shugodai | Reliable | 9th head (note: hosting Yoshiki occurred in 1499, early here for gameplay) |
| `trp_knight_4_1` | Asakura Norikage (Soteki) | Famous General | Reliable | ~17 yrs old at 1493 |
| `trp_knight_4_2` | Asakura Kagetoyo | Tsuruga Gunji | Reliable | Port defender |
| `trp_knight_4_3` | Maeba Kagesada | Senior Bugyo | Reliable | Chief official |
| `trp_knight_4_4` | Uozumi Kagefuyu | Fuchu Castellan | Reliable | Guards Fuchu |
| `trp_knight_4_5` | Aoki Kageyasu | Fudai Retainer | TBD verify | Hereditary vassal |
| `trp_knight_4_6` | Yamazaki Yoshinobu | Lord of Yamazaki | TBD verify | Local kokujin |
| `trp_knight_4_7` | Togano Kagemasa | Echizen Samurai | Fictional | Retainer representative |

### Faction 5: Suo Ouchi (`fac_kingdom_5`, Yamaguchi)
| Slot ID | Name | Title | Verification | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_5_lord` | Ouchi Masahiro | Ouchi Head | Reliable | Stroke in 1493, retired behind scenes (d. 1495) |
| `trp_knight_5_1` | Ouchi Yoshioki | Acting Head | Reliable | De facto ruler in 1493 |
| `trp_knight_5_2` | Sue Takehiro | Suo Elder | Reliable | Vanguard general |
| `trp_knight_5_3` | Naito Hironori | Nagato Shugodai | Reliable | Trade/admin official |
| `trp_knight_5_4` | Sugi Shigemasa | Buzen Daikan | Reliable | Senior vassal |
| `trp_knight_5_5` | Toida Hirotane | Iwami Shugodai | Reliable | Branch relative |
| `trp_knight_5_6` | Shirai Fusatane | Keigo-shu Head | Reliable | Naval commander |
| `trp_knight_5_7` | Hironaka Takeyoshi | Aki Daikan | TBD verify | Local official |

### Faction 6: Tajima Yamana (`fac_kingdom_6`, Konosumiyama)
| Slot ID | Name | Title | Verification | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_6_lord` | Yamana Masatoyo | Tajima Shugo | Reliable | Son of Yamana Sozen |
| `trp_knight_6_1` | Yamana Munetoyo | Heir | Reliable | Eldest son |
| `trp_knight_6_2` | Kakiya Tsugunari | Tajima Shugodai | Reliable | Key Tajima magnate |
| `trp_knight_6_3` | Otagaki Mitsukage | Lord of Takeda | Reliable | Castle defender |
| `trp_knight_6_4` | Yagi Toyonobu | Lord of Yagi | TBD verify | Local magnate |
| `trp_knight_6_5` | Shohara Hironori | Inaba Daikan | TBD verify | Inaba vassal |
| `trp_knight_6_6` | Isobe Shigekiyo | San'in Samurai | Fictional | Local vassal |
| `trp_knight_6_7` | Nasa Nihonosuke | Pirate Leader | Fictional/borrowed | Coastal pirate leader |

### Faction 7: Kyoto Hosokawa Keicho (`fac_kingdom_7`, Muromachi)
| Slot ID | Name | Title | Verification | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `trp_kingdom_7_lord` | Hosokawa Masamoto | Kanrei / "Half-Shogun" | Reliable | Age 28, coup mastermind |
| `trp_knight_1_8` | Kozai Motonaga | Yamashiro Shugodai | Reliable | One of Four Heavenly Kings |
| `trp_knight_1_9` | Yakushiji Motoichi | Settsu Shugodai | Reliable | One of Four Heavenly Kings |
| `trp_knight_1_10` | Miyoshi Yukinaga | Awa Miyoshi Head | Reliable | Key military pillar |
| `trp_knight_1_11` | Yasutomi Motoie | Sanuki Shugodai | Reliable | One of Four Heavenly Kings |
| `trp_knight_1_12` | Hosokawa Masakata | Tenkyu Head | Reliable | Branch family guard |
| `trp_knight_1_13` | Ashikaga Yoshizumi | Puppet Shogun | Reliable | Named Yoshito in 1493 |
| `trp_knight_1_14` | Ueno Naonaga | Gokoshu Head | Reliable | Muromachi-dono defense |

---

## 4. Town Place-Name Mapping Table (22 Towns)
| Original ID | Original | New Name | Faction | Historical Area |
| :--- | :--- | :--- | :--- | :--- |
| `p_town_1` | Sargoth | **Ichijodani** | Asakura (`k4`) | Echizen |
| `p_town_2` | Tihr | **Tsuruga** | Asakura (`k4`) | Wakasa Bay port |
| `p_town_3` | Veluca | **Moji** | Ouchi (`k5`) | Kanmon Strait |
| `p_town_4` | Suno | **Akutagawayama** | Hosokawa (`k7`) | Settsu hub |
| `p_town_5` | Jelkala | **Yamaguchi** | Ouchi (`k5`) | Suo capital |
| `p_town_6` | Praven | **Kyoto Muromachi** | Hosokawa (`k7`) | Shogunate capital |
| `p_town_7` | Uxkhal | **Kannonji** | Rokkaku (`k1`) | S. Omi capital |
| `p_town_8` | Reyvadin | **Hojozu** | Etchu Kubo (`k2`) | Exile shogunate |
| `p_town_9` | Khudan | **Toyama** | Etchu Kubo (`k2`) | Etchu |
| `p_town_10` | Tulga | **Wakayama** | Hatakeyama (`k3`) | Kii |
| `p_town_11` | Curaw | **Masuyama** | Etchu Kubo (`k2`) | Tonami |
| `p_town_12` | Wercheg | **Kanegasaki** | Asakura (`k4`) | Tsuruga fortress |
| `p_town_13` | Rivacheg | **Matsukura** | Etchu Kubo (`k2`) | Niikawa |
| `p_town_14` | Halmar | **Takaya** | Hatakeyama (`k3`) | Kawachi capital |
| `p_town_15` | Yalen | **Shimonoseki** | Ouchi (`k5`) | Nagato port |
| `p_town_16` | Dhirim | **Minakuchi** | Rokkaku (`k1`) | Koga hub |
| `p_town_17` | Ichamur | **Iimoriyama** | Hatakeyama (`k3`) | Kawachi fortress |
| `p_town_18` | Narra | **Negoroji** | Hatakeyama (`k3`) | Kii temple |
| `p_town_19` | Shariz | **Konosumiyama** | Yamana (`k6`) | Tajima capital |
| `p_town_20` | Durquba | **Izushi** | Yamana (`k6`) | Tajima |
| `p_town_21` | Ahmerrad | **Tottori** | Yamana (`k6`) | Inaba |
| `p_town_22` | Bariyye | **Yonago** | Yamana (`k6`) | Hoki port |
