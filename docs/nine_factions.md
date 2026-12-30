# Nine Factions Finalized Table (Revised)

## Revision Log
- Moved Inji-shu out of Ouchi to ikki-type wild/bandit gear;
- Horoku-hiya (incendiary grenades) sourced from another mod's grenade implementation (exact source TBD in R3-5);
- No mounted archery allowed, except for one special companion (companion TBD by user);
- Soldier identification relies on equipment/clothing color palettes, NOT face/hair presets or sashimono flags.

Troop lines, weaknesses, and camps come from finalized design; color palettes reference the Gemini proposal. The two Hatakeyama palettes are split by brightness (TBD confirmation).

## Latest Revisions
- Lifted the "no throwing troops" restriction.
- Added two Ouchi units: Horoku-hiya-shu and Inji-shu.
- Reverted soldier visual distinction to equipment/clothing colors plus tactical systems rather than face/hair.
- Documented Asakura's kanabo unit source: inspired by Koei's *Nobunaga's Ambition* (game fiction, not historical fact).

## Nine Factions Master Table

| Faction | Camp | Strongholds (Ref) | Signature Type | Weakness | Gear & Silhouette | Color Palette |
|---|---|---|---|---|---|---|
| Hosokawa / Shogunate | A | Settsu, Tanba, Tosa, Sanuki; Kyoto | Heavy mounted samurai (inner retainers: Yasutomi, Uehara, Kozai, etc.) | Weak infantry | Full o-yoroi + kabuto, uniform | Wisteria purple, dark violet |
| Ouchi | B | Suo, Nagato; shugo of Buzen, Chikuzen, Aki, Iwami; N. Kyushu enclave | Naval troops, boarding, archers; added Horoku-hiya-shu | Average field battle | Haramaki + jingasa, light | Emerald green, young grass |
| Yamana | B | Tajima, Inaba (TBD verify) | Two-handed heavy infantry (nodachi) | Weak ranged, no cavalry | Helmetless or headband, large weapons | Vermilion, crimson |
| Akamatsu | A | Harima, Bizen (TBD verify) | Elite one-handed tachi, small numbers, high quality | Low numbers, expensive | Hitatare + eboshi, neat | Pure white, silver gray |
| Hatakeyama Soshu | A | Kawachi | Long-spear defense (fukuro-yari, bamboo spears), siege defense | No cavalry, weak offense | Black-lacquer haramaki, dense pike wall | Iron black (TBD confirm) |
| Hatakeyama Bishu | B | Kii | Yamabushi, warrior-monk naginata (mobile polearm infantry) | Light armor, no cavalry | Headscarf & hat, naginata silhouette | Mouse gray (TBD confirm) |
| Rokkaku | A | Omi (TBD verify) | Precision archers (Hioki-ryu) + light skirmishers | Poor melee durability | Tea-brown cloth, light | Tea brown, earth yellow |
| Amago | Swing | Izumo, Gassantoda Castle | Light-armor ambush melee | Weak in pitched battle | Indigo light armor, forehead band | Dark indigo, pale blue |
| Asakura | B | Echizen, Ichijodani | Armor-piercing blunt infantry (kanabo unit) | No cavalry | Golden yellow, large blunt weapons | Golden yellow, plant-dyed |

## Rules
- Each faction gets one specialty line capped at Lv 22 and one weakness line capped at Lv 16.
- No mounted archery troop line; however, 1 of the 16 NPC companions is an overpowered horse archer with the sole horse bow. All other Japanese troops and the player are prohibited from drawing bows on horseback.
- Soldier appearance is distinguished by armor/clothing color palettes plus tactical systems. Colors apply to armor, textiles, and banners.

## Camps & Diplomacy
- Camp A: Hosokawa, Akamatsu, Hatakeyama Soshu, Rokkaku.
- Camp B: Ouchi, Yamana, Hatakeyama Bishu, Asakura.
- Swing: Amago (side determined by events).
- Rival pairings: Akamatsu vs. Yamana, Soshu vs. Bishu, Hosokawa vs. Ouchi, Rokkaku vs. Asakura.
- Implementation: startup script sets diplomacy; events drive alliances/wars; daily trigger reopens wars between paired rivals when truces expire. AI can still drift—this is a tendency, not a guarantee.

## Map
- Main axis: Hokuriku line.
- Kyushu: retain only Ouchi's N. Kyushu enclave (Chikuzen, Buzen, Hakata, plus 2–3 castles and a few villages; counts are draft).
- All 9 kingdom slots are full; enclave holdings must belong to Ouchi. Shoni and Otomo are represented via raiding events and dialogue NPCs.

## Ouchi Naval Combat Scene
First have an agent inspect code to verify naval scene files, entry point assignment, and which side is defender. Then tune one parameter at a time (fixed 10v10 with side swap): spawn layout, obstacles, gangplank width, deck/bulwark height delta, triggers, troop mix (adding Horoku-hiya-shu and Inji-shu). Target win rates: home waters 60–65%, neutral ~50%, field battle ~45%.

## Pending Confirmation
- Hatakeyama pair palettes (Soshu iron black, Bishu mouse gray).
- Amago taking the indigo/pale-blue slot.
- Strongholds marked "TBD verify".
