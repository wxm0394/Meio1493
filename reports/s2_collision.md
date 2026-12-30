# S2 Asset Subset & Collision Audit Report (`s2_collision`)

Audits all meshes, materials, and textures extracted for the S2 pool against `Modules/Meio1493` and Native Warband `1.174` for naming collisions.
Format: `[name | source | collision | handling]`.

---

## 1. Extraction Rules & Anti-Pollution
1. **Referenced assets only**: Never bulk-copy `Textures/`.
2. **Never overwrite core base assets**: Exclude `interface/`, `ui/`, `*_window`, `hair_*`, `manface_*`, `womanface_*`.
3. **Linux native rules**:
   - Lowercase filenames on disk;
   - Strip Windows-only DirectX shaders (e.g., `cwe_shaders.fx`) and bind native Warband OpenGL shaders (`agent_shader`, `diffuse_shader`, `specular_shader`, etc.);
   - Remove invalid alpha-channel flags.

---

## 2. Texture Filename Collision Audit

| Texture | Source Mod | Collision (Meio/Native) | Handling |
|---|---|---|---|
| `oyoroi1.dds` | Onin no Ran | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `oyoroi2.dds` | Onin no Ran | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `oyoroi3.dds` | Onin no Ran | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `oyoroi4.dds` | Onin no Ran | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `oyoroi5.dds` | Onin no Ran | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `doumaru1.dds` | Onin no Ran | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `samuraitrig1.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `samuraitrig2.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `samuraitrig3.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `samuraitrig4.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig1.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig2.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig3.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig4.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig5.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig6.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig7.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig8.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `costumestrig9.dds` | Onin no Ran | No (0 collisions) | Keep name, lowercase filename |
| `kote.dds` | Onin no Ran | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_weapons_1.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_weapons_2.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_clothes_1.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_clothes_2.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_clothes_monk.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_clothes_female.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_kasa_1.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_kasa_2.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_kasa_3.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gekokujo_headwrap.dds` | Gekokujo | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gf_lances.dds` | Gekokujo (Bogmir) | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |
| `gf_arrows.dds` | Gekokujo (Bogmir) | No (0 collisions) | Keep name, extract to `Meio1493/Textures/` |

---

## 3. Material Name Collision Audit

| Material | Source BRF | Shader | Collision | Handling |
|---|---|---|---|---|
| `oyoroi1` ~ `oyoroi5` | `onr_armours.brf` | `agent_shader` | No | Keep name |
| `doumaru1` | `onr_armours.brf` | `agent_shader` | No | Keep name |
| `samuraiTrig1` ~ `4` | `onr_armours.brf` | `agent_shader` | No | Keep name |
| `costumesTrig1` ~ `9` | `onr_armours.brf` / `onr_costumesTrig1.brf` | `agent_shader` | No | Keep name |
| `headgear_texture` | `onr_items1.brf` | `diffuse_shader` | No | Keep name |
| `kabuto_texture_2` | `onr_items1.brf` | `diffuse_shader` | No | Keep name |
| `kote_black`, `kote_red` | `onr_kote.brf` | `diffuse_shader` | No | Keep name |
| `gekokujo_weapons_1/2` | `gk_gekokujo_weapons.brf` | `specular_shader_noskin_bump_high_Instanced` | No | Keep name |
| `gekokujo_clothes_1/2` | `gk_gekokujo_clothes.brf` | `agent_shader` | No | Keep name |
| `gekokujo_clothes_monk` | `gk_gekokujo_clothes.brf` | `agent_shader` | No | Keep name |
| `gekokujo_clothes_female` | `gk_gekokujo_clothes.brf` | `agent_shader` | No | Keep name |
| `gekokujo_kasa_1/2/3` | `gk_gekokujo_helmets.brf` | `specular_shader_noskin_bump_high_Instanced` | No | **Key fix**: Must load `gk_gekokujo_helmets.brf` for `gk_gekokujo_helmets_kasa.brf` |
| `gekokujo_kasa_sugegasa` | `gk_gekokujo_helmets.brf` | `standart_shader_bump_nospec_high_Instanced` | No | Same as above |
| `gf_lances`, `gf_arrows` | `gk_bogmir.brf` | `diffuse_shader` | No | Keep name |

---

## 4. Mesh Name Collision Audit

| 网格模型名 | 来源 mod | 是No撞名 (Native/底座) | 处理方式 |
|---|---|---|---|
| `oyoroi_neutral_a/b`, `oyoroi_hoso_*`, `oyoroi_yama_*`, `oyoroi_special`, `oyoroi_bandit` | Onin no Ran | No (0 collisions) | Keep name |
| `haramaki_hoso`, `haramaki_yama`, `haramaki_bandit`, `haramaki_neutral`, `haramaki_douo`, `haramaki_dout_a/b` | Onin no Ran | No (0 collisions) | Keep name |
| `hitatare3`, `hitatare4`, `hitatare5` | Onin no Ran | No (0 collisions) | Keep name |
| `cloth_tunic_a/b/c` | Onin no Ran | No (0 collisions) | Keep name |
| `simple_shirt_a/b/c/d/e` | Onin no Ran | No (0 collisions) | Keep name |
| `samurai_eboshi`, `ori_eboshi`, `tateage_eboshi`, `tachi_eboshi`, `happuri_eboshi` | Onin no Ran | No (0 collisions) | Keep name |
| `kasa_jikoro_kabuto_neutral/hoso/yama`, `kabuto_hoso_a/b` | Onin no Ran | No (0 collisions) | Keep name |
| `waraji_a/b`, `ashigaru_suneate`, `boot_samurai`, `suneate_a/b/c`, `light_suneate` | Onin no Ran | No (0 collisions) | Keep name |
| `gekokujo_tachi_1` ~ `5`, `gekokujo_nodachi_1/2`, `gekokujo_naginata_1` ~ `4` | Gekokujo | No (自带 gekokujo_ 前缀) | Keep name |
| `gekokujo_fukuro_yari_1/2`, `gf_bamboo_yari`, `gekokujo_yumi_1` ~ `4`, `gf_arrow_1/2` | Gekokujo | No (0 collisions) | Keep name |
| `gekokujo_jingasa_1/2/3`, `gekokujo_kasa_sugegasa` | Gekokujo | No (0 collisions) | Keep name |
| `gekokujo_kimono_1_1` ~ `1_3`, `gekokujo_kimono_2_1` ~ `2_3`, `gekokujo_kimono_3_1` ~ `3_3` | Gekokujo | No (0 collisions) | Keep name |

---

## 5. BRF Isolation Strategy
All external BRFs carry controlled prefixes and are registered explicitly in `module.ini`:
- `onr_armours.brf`
- `onr_hitatare.brf`
- `onr_costumesTrig1.brf`
- `onr_costumesTrig2.brf`
- `onr_kote.brf`
- `onr_items1.brf`
- `gk_gekokujo_weapons.brf`
- `gk_gekokujo_clothes.brf`
- `gk_gekokujo_helmets_kasa.brf`
- `gk_gekokujo_helmets.brf` (critical dependency fixing white jingasa/sugegasa meshes)
- `gk_bogmir.brf`

---

## 6. Linux Case-Sensitivity & Orphan Audit
- **Result**:
  - Checked all extracted textures against BRF internal references case-insensitively.
  - All filenames match BRF references strictly.
  - Scan result: **0 Missing textures**, **0 Case conflicts**.
