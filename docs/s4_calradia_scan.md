# S4 Calradia Leftover Terms Full-Module Scan Report

> **Basis**: D11 Zero-Calradia principle, D12 Script-verified measurement principle.

## 1. Core Entity Files Scan (Factions / Troops / Lords / Strongholds)

| Checked File | Faction Leftovers | Troop Leftovers | Lord Leftovers | Stronghold Leftovers | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `factions.csv` | 0 | 0 | 0 | 0 | **✅ PASS (0 leftovers)** |
| `parties.csv` | 0 | 0 | 0 | 0 | **✅ PASS (0 leftovers)** |
| `troops.csv` | 0 | 0 | 0 | 0 | **✅ PASS (0 leftovers)** |
| `party_templates.csv` | 0 | 0 | 0 | 0 | **✅ PASS (0 leftovers)** |

**Conclusion**: Faction, troop, lord, and stronghold names have **strictly 0 leftovers** in core mapping files!

## 2. Story / Dialogue / Quest Cleanup Backlog (Subsequent Phases)

| File | Faction Refs | Lord Refs | Stronghold Refs | "Calradia" Refs | Total Pending | Priority |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `game_strings.csv` | 121 | 11 | 58 | 95 | 285 | High (UI / Overworld) |
| `dialogs.csv` | 1 | 0 | 6 | 36 | 43 | Medium (Quests / Dialogue) |
| `game_menus.csv` | 6 | 0 | 6 | 3 | 15 | High (UI / Overworld) |
| `quests.csv` | 0 | 0 | 0 | 0 | 0 | Medium (Quests / Dialogue) |
| `quick_strings.csv` | 0 | 0 | 0 | 1 | 1 | Medium (Quests / Dialogue) |
