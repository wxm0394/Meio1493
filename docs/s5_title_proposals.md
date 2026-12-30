# Nine-Faction Monarch & Vassal Title Proposals (docs/s5_title_proposals.md)

> Per R3-1: separate title strings for monarchs (`str_faction_leader_title_*`) vs. vassals (`str_faction_title_*`). Proposal only — awaiting user approval before editing code/CSV.

Engine dispatch (`module_scripts.py`, `script_troop_get_title_string`, lines 23520–23545):
- `faction_leader` -> `str_faction_leader_title_male_{1..9}` / `female_{1..9}`
- vassal (`knight`) -> `str_faction_title_male_{1..9}` / `female_{1..9}`

## Nine-Faction Title Proposals (1493 / Meio Year 2)

| # | Faction | Monarch | Monarch Title | Rating | Vassal Title | Rating | Historical Basis |
|---|---|---|---|---|---|---|---|
| 1 | **Rokkaku** | Rokkaku Takayori | **Omi Shugo** / Yakata-dono (`str_faction_leader_title_male_1`) | Reliable | **Hokoshu** / Samurai-dokoro (`str_faction_title_male_1`) | TBD verify | Sasaki main line; regained Omi shugo post-Magari campaign |
| 2 | **Akamatsu** | Akamatsu Masanori | **Samurai-dokoro Shoshi** / Harima Shugo (`_2`) | Reliable | **Karo** / Hokoshu (`_2`) | TBD verify | Shugo of Harima/Bizen/Mimasaka + one of Four Shiki |
| 3 | **Hatakeyama Bishu** | Hatakeyama Hisanobu | **Kii Shugo** / Bishu Yakata (`_3`) | Reliable | **Shitsuji** / Gundai (`_3`) | TBD verify | Son of Masanaga (d. 1493); resists Soshu from Kii |
| 4 | **Asakura** | Asakura Sadakage | **Echizen Shugodai** / Ichijodani-dono (`_4`) | Reliable | **Ichimon-shu** / Hokoshu (`_4`) | TBD verify | De facto lord of Echizen |
| 5 | **Ouchi** | Ouchi Masahiro | **Junior 3rd Rank Sakyo-daibu** / Saigoku Yakata (`_5`) | Reliable | **Shitsuji** / Hokoshu (`_5`) | TBD verify | Shugo of 4 provinces (Suo/Nagato/Buzen/Chikuzen) |
| 6 | **Yamana** | Yamana Masatoyo | **Tajima Shugo** / Yakata-dono (`_6`) | Reliable | **Kokujin-shu** / Jito (`_6`) | TBD verify | Heir of Sozen; holds Tajima & Inaba |
| 7 | **Hosokawa Keicho** | Hosokawa Masamoto | **Kanrei** / Ukyo-daibu (`_7`) | Reliable | **Naishu** / Shugodai (`_7`) | Reliable | Coup leader & "Half-Shogun"; retainers formally *Naishu* |
| 8 | **Hatakeyama Soshu** | Hatakeyama Yoshitoyo | **Kawachi Shugo** / Soshu Yakata (`_8`) | Reliable | **Senior Vassal** / Gundai (`_8`) | TBD verify | Allied with Masamoto against Masanaga |
| 9 | **Amago** | Amago Tsunehisa | **Izumo Shugodai** / Gassan-dono (`_9`) | Reliable | **Ichimon-shu** / Hokoshu (`_9`) | TBD verify | Retook Gassantoda (1486), Minbu Shoyu |

## Fallback Simplified Option
- Monarch generic: `Yakata {s0}` (reliable)
- Vassal generic: `Castellan {s0}` / `Hokoshu {s0}` / `Karo {s0}` (TBD verify)
