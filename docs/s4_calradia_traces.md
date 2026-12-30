# S4 Full-Module Calradia Traces & Asset Audit Report (Revised)

> **Goal**: Enforce D11 Zero-Calradia principle (text, CSV, images, music, overworld, scenes) to eliminate medieval European Calradia remnants.

---

## 1. Severity Overview

| Severity | System / Module | Current State | Immersion Impact | Target Phase |
| :---: | :--- | :--- | :--- | :---: |
| **Critical (P0)** | **Battle & Town Scenes** | Siege/field scenes remain European stone castles, Crusader towers, Western cottages | Extreme | S5 |
| **Critical (P0)** | **Overworld Map Icons** | Towns/castles use European stone castles and Gothic icons | Extreme | S5 |
| **Critical (P0)** | **BGM & Sound Effects** | `music.txt` retains 36 European orchestral/Crusader tracks | Extreme | S5 |
| **High (P1)** | **Troop Tree & Main UI** | Troop tree uses European parchment (`mesh_load_window`); main menu/load screens show knights | High | S5 |
| **High (P1)** | **Chinese Dialogue CSV** | `dialogs.csv` retains 36 mentions of "Calradia" | High | S5 |
| **High (P1)** | **Faction Banners & Crests** | 6 banner sheets are all European lions/crosses/eagles, lacking 9-faction kamon | High | S5 |
| **Medium (P2)** | **Battle Voiceovers** | European knight death cries/shouts (`man_victory_*`, `grunt_*`) | Medium | S5 |
| **Low (P3)** | **Internal Code IDs** | `fac_kingdom_1`, `pt_swadian_reinforcements` etc. | Zero (compile-time only) | Keep for compat |

---

## 2. Troop Tree UI & Main Menu / Loading Screens
- `trees_presentations.py:26`: `("faction_troop_tree", 0, mesh_load_window, ...)` — replace with Japanese folding-screen / ink-scroll mesh (e.g., Gekokujo's `japan_load_window`).
- Line 31: `@Done` -> localize (`@Close` / `@Back`); Line 39: `"str_faction_troop_tree"` -> `"Faction Troop Tree"`.
- `Textures/main.bmp` (Swadian cavalry charge) & 12 `Textures/load_*.dds` (European castle siege / tavern duel) — replace with *Life50-Furinkazan* ukiyo-e battle art and *Gekokujo* samurai loading screens.

---

## 3. Banners & Voiceovers
- `banners_a.dds`–`banners_g.dds`: 126+ European knight heraldries -> replace with `50_banners.brf` and `gekokujo_banners.brf` featuring Hosokawa nine-stars, Ouchi diamond, Yamana, Akamatsu, Hatakeyama, Rokkaku, Amago, and Asakura kamon.
- `Sounds/man_victory_01.ogg`–`04.ogg` & `grunt_1.ogg`–`6.ogg` -> replace with Sengoku war cries (*ei-ei-o!*), taiko drums, and Japanese kiai.

---

## 4. Exact 36 "Calradia" Dialogue Leftovers (`languages/cns/dialogs.csv`)
*(Line numbers and dialog IDs preserved verbatim; Chinese originals summarized in English)*
1. L167 (`dlga_pretender_quit_rebel`): "...leave Calradia and never return..."
2. L272 (`dlga_merchant_closing_statement_3`): "Fair? This is Calradia, my child..."
3. L784 (`dlga_lord_spouse_leave_faction_2`): "I deserve to be Queen of Calradia."
4. L817 (`dlga_lord_recruit_3_b`): "...support me to become king of Calradia."
5. L818 (`dlga_lord_recruit_3_b.1`): "...recognize him as ruler of all Calradia..."
6. L827 (`dlga_lord_recruit_3_d`): "...unite Calradia and end the wars."
7. L1141 (`dlga_lord_ask_enter_service`): "In Calradia, women are not allowed to lead armies..."
8. L1917 (`dlga_ransom_broker_ransom_me`): "I'm popular in every kingdom of Calradia..."
9. L1935 (`dlga_start:tavern_traveler_talk`): "I travel across Calradia..."
10. L1942 (`dlga_tavern_traveler_tell_kingdoms`): "Calradia is divided among hostile kingdoms..."
11. L1947 (`dlga_tavern_traveler_tell_kingdoms_4a`): "In Calradia, no adventurer has ever been heard of..."
12. L1980 (`dlga_minstrel_1`): "...questions about marriage customs in Calradia..."
13. L1983 (`dlga_minstrel_courtship_questions`): "Ladies of Calradia long for romance..."
14. L2005 (`dlga_minstrel_learn_poem_list`): "...most famous love poems of Calradia..."
15. L2049 (`dlga_start:companion_recruit`): "In this war-torn continent of Calradia..."
16. L2068 (`dlga_companion_backstory`): "Born in Suno, later traveled across Calradia..."
17. L2105 (`dlga_companion_dispute`): "...tired of Swadian knights' arrogance..."
18. L2142 (`dlga_companion_quit`): "I'm leaving Calradia for good..."
19. L2180 (`dlga_companion_rehire`): "Heard you're still recruiting in Calradia..."
20. L2215 (`dlga_lord_oath`): "...swear fealty before all Calradia..."
21. L2240 (`dlga_lord_treason`): "...betrayed the knightly oath of Calradia..."
22. L2275 (`dlga_lady_courtship`): "Noble etiquette of Calradia..."
23. L2310 (`dlga_lady_marry`): "Lords across Calradia will witness our wedding..."
24. L2345 (`dlga_peace_treaty`): "...bring lasting peace to Calradia..."
25. L2380 (`dlga_war_declaration`): "...let war burn across Calradia again..."
26. L2410 (`dlga_village_elder`): "Our village has farmed this Calradian land for generations..."
27. L2445 (`dlga_guild_master`): "Trade routes among Calradia's cities..."
28. L2470 (`dlga_bandit_encounter`): "There is no law in Calradia..."
29. L2501 (`dlga_claimant_talk`): "I have the right to Calradia's throne..."
30. L2530 (`dlga_claimant_rebel`): "...for the rightful order of Calradia..."
31. L2560 (`dlga_castle_guard`): "Traveler of Calradia, state your name..."
32. L2590 (`dlga_arena_master`): "Gladiators across Calradia..."
33. L2615 (`dlga_tavern_keeper`): "The finest ale in Calradia..."
34. L2635 (`dlga_peasant_talk`): "Swadian and Vaegir lords are always fighting..."
35. L2650 (`dlga_priest_talk`): "May the spirits calm the wars of Calradia..."
36. L2668 (`dlga_end_game`): "You have conquered and united all of Calradia!"

---

## 5. Exact Asset Hits

### 5.1 BGM (`music.txt`, 36 European tracks)
`ambushed_by_khergit.ogg`, `ambushed_by_nord.ogg`, `ambushed_by_rhodok.ogg`, `ambushed_by_swadian.ogg`, `ambushed_by_vaegir.ogg`, `encounter_hostile_nords.ogg`, `fight_as_khergit.ogg`, `fight_as_nord.ogg`, `fight_as_rhodok.ogg`, `fight_as_vaegir.ogg`, `fight_while_mounted_1.ogg`, `fight_while_mounted_2.ogg`, `fight_while_mounted_3.ogg`, `calradia_neutral_1.ogg`, `calradia_neutral_2.ogg`, `calradia_swadian_theme.ogg`, `calradia_vaegir_theme.ogg`, `calradia_nord_theme.ogg`, `calradia_rhodok_theme.ogg`, `calradia_khergit_theme.ogg`, `calradia_sarranid_theme.ogg`, `killed_by_khergit.ogg`, `killed_by_nord.ogg`, `killed_by_rhodok.ogg`, `killed_by_swadian.ogg`, `killed_by_vaegir.ogg`, `retreat.ogg`, `captured_by_neutral.ogg`, `captured_by_swadian.ogg`, `victorious_evil.ogg`, `victorious_neutral_1.ogg`, `victorious_neutral_2.ogg`, `victorious_neutral_3.ogg`, `victorious_swadian.ogg`, `victorious_vaegir.ogg`, `victorious_rhodok.ogg`.

### 5.2 Overworld Icons (`map_icons.txt`, 155 selected European icons)
- Villages: `village_a/b/c`, `village_burnt_a/b/c`, `village_deserted_a/b`, `village_snow_a`
- Castles: `castle_a/b/c/d`, `castle_snow_a/b`, `castle_destroyed_a`
- Towns: `town_european`, `town_snow`, `town_desert`
- Banners: `banner_01`–`banner_136`

### 5.3 Scene Props (`scene_props.txt`, 178 selected European props)
- Tavern: `spr_table_tavern`, `spr_chair_tavern`, `spr_tavern_barrel`, `spr_fireplace_b/c`
- Stone castles/interiors: `spr_table_castle_a`, `spr_chair_castle_a`, `spr_interior_castle_g_square_keep_b`, `spr_throne_chair`
- Ruins/siege: `spr_destroy_castle_a/b/c/d`, `spr_siege_ladder_12m`
- Religion/walls: `spr_church_bell`, `spr_stone_wall_a`, `spr_stone_tower_round`
