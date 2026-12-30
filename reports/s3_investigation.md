# S3 Race & Face System Read-Only Investigation (`s3_investigation`)

> **Scope**: Read-only baseline audit of base skins/adult system, Gekokujo vs Jouraku assets, and Linux OpenGL shaders.

## 1. Summary Comparison
| Dimension | Base (Meio1493 / Dickplomacy) | Gekokujo | Jouraku | Constraint |
|---|---|---|---|---|
| Skins count | 6 (`0–5`) | 2 (`0–1`) | 2 (`0–1`) | Both target mods extend in-place |
| Engine max | 16 (`0x0F` mask) | 16 | 16 | 6 used, 10 theoretical free |
| Gender check | `troop_type % 2` | `0=M, 1=F` | `0=M, 1=F` | **Red line**: even=M, odd=F |
| Adult undress | `type < 2 -> += 2` | None | None | **Fatal red line**: hardcoded `0/1` |
| Adult restore | `type >= 2 -> -= 2` | None | None | **Fatal red line**: `>=6` turns into zombie/mutant |
| Male head/body | `malebody_u`, `male_head` | `man_body`, `male_head` | `man_body`, `male_head` | Compatible |
| Female head/body | `woman_body_nude`, `corprus_female_head` | `woman_body`, `female_head` | `woman_body`, `FCO_corprus_female_head` | Base & Jouraku share `corprus_female_head` |
| Hair M / F | 21 / 16 | 24 / 17 | 34 / 31 | Standard meshes, `hair_blonde` |
| Shaders | `faceshader_high_specular`, `faceshader_simple` | Same | Same | Native GLSL, Linux safe |
| Textures | DXT1/DXT5 DDS | DXT1 DDS (49) | DXT1/3/5 DDS | Standard S3TC |

## 2. Adult-System Red-Line Traps
1. **Parity gender check** (`module_scripts.py:62654, 62678`): `val_mod :is_female, 2`.
2. **Undress `+= 2`** (`module_scripts.py:70627`, `script_start_fucking`): requires `type < 2`.
3. **Exit restore `-= 2`** (`module_mission_templates.py:18763, 19037`): `6 - 2 = 4` (`undead`), `7 - 2 = 5` (`calfwoman`) — permanent save corruption if adding skins `6/7`.
4. **Hardcoded brothel types** (`module_game_menus.py:12885–12887`): forces `2`/`3`.

## 3. Recommended Safe Path: In-Place Extension
Do **not** add new races; append Japanese hairs and East Asian face textures to existing `skins[0]`/`skins[2]`/`skins[4]` (male) and `skins[1]`/`skins[3]`/`skins[5]` (female). Existing troop face indices stay valid with zero adult-system edits.
