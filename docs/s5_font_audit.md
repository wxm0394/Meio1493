# In-Game Chinese Font Source & Missing Glyph Audit (docs/s5_font_audit.md)

## 1. Font Source & Architecture
- Character map: `/home/wxm/GOG Games/Mount Blade Warband/game/Data/languages/cns/font_data.xml`
- Glyph atlas: `/home/wxm/GOG Games/Mount Blade Warband/game/Textures/font.dds` (2.8MB, 2048x3660)
- `Modules/Meio1493/` has no private override; engine falls back to root CNS font.
- Total glyphs: **6,991** (GB2312 6,763 chars + ASCII/punctuation).

## 2. Priority Kanji Verification
| Glyph | Unicode | Decimal | In `font_data.xml`? | Verdict |
|---|---|---|---|---|
| **畠** | U+7560 | 30048 | **False (missing)** | Kokuji, outside GB2312 |
| **畑** | U+7551 | 30033 | **False (missing)** | Kokuji, outside GB2312 |
| **栂** | U+6802 | 26626 | **False (missing)** | Kokuji, outside GB2312 |
| **轡** | U+8F61 | 36705 | **False (missing)** | Traditional/Japanese (Simplified `辔` U+8F94 supported) |

Per user rule ("if 畠 missing and 畑 exists, substitute; if both missing, report only"), both `畠` and `畑` are missing — **no substitution performed**.

## 3. Full CSV Missing-Glyph Checklist (9,550 lines, 13 missing non-ASCII glyphs)
*(Verbatim missing characters retained as audit keys)*
| # | Char | Unicode | File & Line | ID | Sample | Suggested Fix |
|---|---|---|---|---|---|---|
| 1 | **劵** | U+52B5 | `game_menus.csv:305` | `menu_cannot_enter_court` | typo for ticket | Replace with `券` (U+5238, supported) |
| 2 | **咲** | U+54B2 | `troops.csv:752, 753` | `trp_kingdom_2_lady_18` | Lady Saki | TBD |
| 3 | **堺** | U+583A | `parties.csv:79` | `p_village_7` | Sakai port | TBD |
| 4 | **尓** | U+5C13 | `game_strings.csv:919, 949` | `str_npc6_kingsupport_objection` | Rolf typo | Replace with `尔` (U+5C14, supported) |
| 5 | **杣** | U+6763 | `parties.csv:36` | `p_castle_12` | Somayama Castle | TBD |
| 6 | **栂** | U+6802 | `troops.csv:556, 557` | `trp_knight_4_7` | Togano surname | TBD |
| 7 | **畑** | U+7551 | `parties.csv:171` | `p_village_99` | Tobata village | TBD |
| 8 | **畠** | U+7560 | `factions.csv:12, 23` | `fac_kingdom_3`, `fac_culture_3` | Hatakeyama | TBD |
| 9 | **瞭** | U+77AD | `game_strings.csv:2742` | `str_journey_to_jelkala` | lookout | TBD |
| 10 | **苅** | U+82C5 | `parties.csv:175` | `p_village_103` | Kanda village | TBD |
| 11 | **萩** | U+8429 | `parties.csv:45, 168` | `p_castle_21`, `p_village_96` | Hagi Castle/Village | TBD |
| 12 | **訚** | U+8A1A | `troops.csv:710, 711` | `trp_kingdom_1_lady_17` | Lady Ginchiyo | TBD |
| 13 | **轡** | U+8F61 | `troops.csv:488, 489` | `trp_knight_2_13` | Kutsuwada | Replace with `辔` (U+8F94, supported) |
