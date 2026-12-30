# S4 All-Faction Troop Specialty & Historical Identity Design (v2)

> **Baseline & Era Constraints**:
> 1. Year: **1493 (Meio Year 2)**.
> 2. **No firearms (teppo)** (introduced 1543). **No anachronistic red-armor (*akazonae*)** (Takeda/Sanada/Ii military systems came later; Yamana's vermilion stems from Yamana Sozen's banner & red lacquer only).
> 3. Each faction includes at least 2 non-sword/non-spear specialty troops.
> 4. Two-handed nodachi restricted to elite units only.
> 5. Palettes tied to `docs/s4_palette_audit.md`.

---

## 1. Hosokawa Keicho (`wisteria purple / dark violet`, Hue 230°–340°)
- T1 Ashigaru Recruit -> T2 Ashigaru -> T3 Dark-Violet Yari Ashigaru / Yumi Ashigaru (`non-blade/spear #1`) -> T4 Samurai Retainer / Yumi Samurai (`non-blade/spear #2`) -> T5 Violet-Laced Samurai / Master Bowman -> T6 Hatamoto Cavalry.

## 2. South Omi Rokkaku (`persimmon / tea brown / earth yellow`, Hue 22°–50°)
- T1 Omi Recruit -> T2 Nobushi Jizamurai (`#1`) -> T3 Bamboo Pike Phalanx / Koga Skirmisher -> T4 Kannonji Spearman / Koga Jonin Assassin (`#2`) -> T5 Bastion Samurai / Nodachi Daredevil (`2H elite`) -> T6 Omi Hatamoto Cavalry.

## 3. Etchu Jinbo (`dark indigo / pale blue`, Hue 170°–230°)
- T1 Etchu Peasant -> T2 Snowland Footman -> T3 Boatman Hook-Spear / Nagamaki Monk (`#1`) -> T4 Jinbo Retainer / Mountain Strong-Bow (`#2`) -> T5 Armored Samurai / Hida Axe Infantry -> T6 Etchu Horse-Archer Elite.

## 4. Noto/Echizen Hatakeyama (`iron black / mouse gray`, low sat.)
- T1 Noto Fisherman -> T2 Naval Marine -> T3 Great-Spear Infantry / Nanao Heavy Bowman (`#1`) -> T4 Seven-Elders Samurai / Great-Mallet Armor-Breaker (`#2`) -> T5 Black-Lacquer O-Yoroi Samurai / Nodachi Breachers (`2H elite`) -> T6 Heavy Hatamoto Cavalry.

## 5. Echizen Asakura (`golden yellow / plant-dyed`, Hue 50°–75°)
- T1 Echizen Farmer -> T2 Ichijodani Smith Apprentice -> T3 Yari Ashigaru / Kanabo Armor-Breaker (`#1`) -> T4 Asakura Samurai / Ichijodani Strong-Bow (`#2`) -> T5 Senior O-Yoroi Samurai / Magara-ryu Odachi Master (`2H elite`) -> T6 Mounted Bugyo.

## 6. Suo/Nagato Ouchi (`young grass / emerald green`, Hue 75°–170°)
- T1 Suo Recruit -> T2 Seto Pirate -> T3 Trade Guard / Ming-Style Light Crossbow (`#1`) -> T4 Yamaguchi Samurai / Hakata Mercenary Shield-Guard (`#2`) -> T5 Kudara-Lineage Cavalry / Nagamaki Raiders (`2H elite`) -> T6 Saigoku Total Cavalry.

## 7. Tajima/Inaba Yamana (`vermilion / crimson`, Hue 340°–22°, NOT later akazonae)
- T1 Tajima Recruit -> T2 Ikuno Silver-Mine Miner (`#1`, pick/hammer) -> T3 Vermilion Yari Ashigaru / Inaba Heavy-Wood Bowman -> T4 Sozen-Lineage Samurai / Great-Hammer Daredevil (`#2`) -> T5 Crimson Armored Samurai / Wild-Storm Nodachi (`2H elite`) -> T6 Tajima Mounted Bugyo.

## 8. Implementation Notes
Design document only — no edits to `module_troops.py`. Preserve all female codes and adult red lines; maintain acyclic 5–6 tier trees; use only audited BRF/DDS assets.
