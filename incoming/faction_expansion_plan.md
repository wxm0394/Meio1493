# Nine-Faction Expansion Plan: Adding K8/K9 & Replacing K2

**Date**: 2026-10-11  
**Basis**: D2' + `docs/nine_factions.md` finalized table  
**Current state**: Code has K1–K7 (7 factions); K8/K9 missing; K2 is currently Ashikaga Shogunate and must become Akamatsu.

---

## 1. Faction Mapping Table

| Slot | Current | Finalized | Action |
|------|------|------|------|
| K1 | Rokkaku | Rokkaku | ✅ Keep |
| K2 | Ashikaga Shogunate | **Akamatsu** | 🔄 Replace |
| K3 | Hatakeyama | **Hatakeyama Soshu** | ✏️ Clarify branch |
| K4 | Asakura | Asakura | ✅ Keep |
| K5 | Ouchi | Ouchi | ✅ Keep |
| K6 | Yamana | Yamana | ✅ Keep |
| K7 | Hosokawa | Hosokawa · Shogunate | ✅ Keep |
| K8 | *(empty)* | **Hatakeyama Bishu** | ➕ Add |
| K9 | *(empty)* | **Amago** | ➕ Add |

## 2. K8 Hatakeyama Bishu
- **Base**: Kii (1 town around Wakayama/Negoro-ji, 2 castles Mt. Koya/Kumano, 4–6 villages).
- **Bloc**: B (opposing Soshu in Bloc A).
- **Specialty**: Yamabushi / monk-soldier naginata (mobile polearm infantry); **weakness**: light armor, no cavalry.
- **Palette**: Mouse grey (pending confirmation).
- **Lords (12–15)**: Hatakeyama Hisayoshi/Naonori, Yukawa Naoharu, Tamaki Naokazu + retainers.
- **Troops**: Specialty line (Lv22 cap, naginata) + weakness line (Lv16 cap, bamboo-spear levies).

## 3. K9 Amago
- **Base**: Izumo, Gassan Toda Castle (1 town, 3 castles, 6–8 villages).
- **Bloc**: Swing faction (event-driven alignment).
- **Specialty**: Light-armor skirmish/ambush melee; **weakness**: weak frontal line.
- **Palette**: Dark navy (`konjo`) & pale cyan (`asagi`).
- **Lords (15–18)**: Amago Tsunehisa, Amago Kunihisa, Uyama Hisakane, Tachihara Hisatsuna, Ushio Yukikiyo + retainers.

## 4. K2 Replacement: Ashikaga → Akamatsu
- **Base**: Harima & Bizen (1 town Himeji, 2 castles, 3–4 villages).
- **Bloc**: A.
- **Specialty**: Elite one-handed tachi samurai (few, expensive, high quality); **weakness**: low numbers.
- **Palette**: Pure white & silver grey (`hitatare` + `eboshi`).
- **Lords (10–12)**: Akamatsu Masanori, Uragami Norimune, Bessho Nariharu + retainers. Replace all 80 legacy `vaegir_*` troops.

## 5. K3 Clarification: Hatakeyama Soshu
- Kawachi pike/spear wall defense, dark-iron palette to visually distinguish from K8 Bishu mouse-grey monk gear.

## 6. Implementation Phases & Effort
1. **Phase 1**: K8/K9 skeleton (`module_factions.py`, `module_parties.py`, `d2026_troops.py`, `d2026_party_templates.py`).
2. **Phase 2**: Replace K2 Ashikaga → Akamatsu.
3. **Phase 3**: Troop trees & D15 color-unified gear.
4. **Phase 4**: Bloc A vs B diplomacy & Amago swing event.

| Item | Lords | Troops | Settlements | Notes |
|------|------|------|------|------|
| K8 Bishu | 12–15 | ~25 | 7–9 | New |
| K9 Amago | 15–18 | ~30 | 10–12 | New |
| K2 Akamatsu | 10–12 | ~25 | 6–7 | Replace 80 `vaegir_*` |
| K3 Soshu | 0 | Adjust | 0 | Rename + gear tweak |
| **Total** | **37–45** | **~80** | **23–28** | |
