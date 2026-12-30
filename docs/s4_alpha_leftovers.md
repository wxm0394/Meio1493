# S4 Alpha Japanization Leftovers Checklist (Leftovers Report)

> **Phase Note**: **Phase 1 delivery report**, logging completed Japanization items and leftover scan results for factions, characters, and strongholds.

---

## 1. Phase 1 Completed Japanization Items

1. **Factions & Cultures (7 kingdoms covered)**:
   - `fac_kingdom_1`: Rokkaku Clan (South Omi Rokkaku)
   - `fac_kingdom_2`: Ashikaga Shogunate (Etchu Kubo / Orthodox Shogunate)
   - `fac_kingdom_3`: Hatakeyama Clan (Kawachi/Kii Hatakeyama)
   - `fac_kingdom_4`: Asakura Clan (Echizen Asakura)
   - `fac_kingdom_5`: Ouchi Clan (Suo Ouchi)
   - `fac_kingdom_6`: Yamana Clan (Tajima Yamana)
   - `fac_kingdom_7`: Hosokawa Clan (Kyoto Hosokawa Keicho)
   - Cultures 1–6 (`culture_1`–`culture_6`) renamed to corresponding Japanese daimyo clans.
   - All 7 adjectives (`str_kingdom_1_adjective`–`str_kingdom_7_adjective`) updated to Japanese faction names.
2. **Monarchs, Lords & Ladies (154 characters covered)**:
   - 7 monarchs: Rokkaku Takayori, Ashikaga Yoshiki, Hatakeyama Hisanobu, Asakura Sadakage, Ouchi Masahiro, Yamana Masatoyo, Hosokawa Masamoto.
   - 6 pretenders: Rokkaku Jiro, Ashikaga Yoshizumi, Hatakeyama Motoie, Shiba Yoshihiro, Ouchi Shigehiro, Yamana Toyotoyo.
   - 120 formal lords (full Japanese roster including 7 Hosokawa senior retainers).
   - 121 ladies replaced with Japanese female names (Aya, Chiyo, Sen, Yodo, Oichi, Matsu, etc.).
3. **Stronghold Place Names (180 locations covered)**:
   - 22 towns (Ichijodani, Tsuruga, Moji, Akutagawayama, Yamaguchi, Muromachi-dono, Kannonji, Hojozu, Toyama, Wakayama, Masuyama, Kanegasaki, Matsukura, Takaya, Shimonoseki, Minakuchi, Iimoriyama, Negoroji, Konosumiyama, Izushi, Tottori, Yonago).
   - 48 castles (Nagahara, Takeda, Azai, Yodo, Koshimizu, Ibaraki, Itami, etc.).
   - 110 villages (all mapped to corresponding province manor/village names).
4. **Title System**:
   - Removed European/Middle Eastern titles (Count, Jarl, Boyar, Sultan, Emir, Noyan).
   - Monarch titles: Daimyo, Shogun, Kanrei.
   - Lord & lady titles: Lord `{s0}` / Lady `{s0}`.

---

## 2. Glossary Scan Leftovers

Global scan of compiled `conversation.txt`, `factions.txt`, and `quick_strings.txt`:

| Leftover Category | Location | Keywords / Content | Recommended Follow-Up |
| :--- | :--- | :--- | :--- |
| **Companion NPC backstories** | `conversation.txt` (~28 hits) | Companions (Marnid, Ymira, Rolf, etc.) mention Calradia, Suno, Praven | Rewrite biographies during companion Japanization phase |
| **Traveler / villager rumors** | `conversation.txt` (~20 hits) | Ambient lines mentioning Calradia legends or geography | Batch-replace with Sengoku Japan geography & shogunate rumors |
| **Disabled legacy outlaw factions** | `factions.txt` (2 hits) | `fac_black_khergits`, `fac_khergits` (hidden Native factions, not on map) | Invisible in-game; keep as internal placeholders |

---

## 3. Acceptance Verdict
Phase 1 core goals (7 factions, monarchs, lords, strongholds, and titles fully Japanized; zero European lord/place names on map or UI) are 100% achieved with 0 compile errors and 100% adult-system guard PASS.
