# S2 Static Asset Verification Report (78 Japanese Items)

> **Checks**: Mesh existence, material linkage, native GLSL shader allowlist, `Textures/` DDS existence, and `0x40` residual flag check.

### Summary
- **Total items checked**: 78
- **Passed (PASS)**: 78
- **Mesh coverage**: 100.0%
- **Material coverage**: 100.0%
- **Texture coverage**: 100.0%
- **Shader compliance**: 100.0%
- **Residual `0x40` items**: 0 (all 5 kabuto cleared `itp_fit_to_head`, matching ONR `0x1000c`)

### 78-Item Detail Table

| # | Item ID | Display Name | Result | `0x40` Flag Status | Mesh / Material / Shader Chain |
|---|---|---|---|---|---|
| 1 | `onr_o_yoroi_a` | O-Yoroi A | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_neutral_a [oyoroi1 -> agent_shader] |
| 2 | `onr_o_yoroi_b` | O-Yoroi B | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_neutral_b [oyoroi1 -> agent_shader] |
| 3 | `onr_o_yoroi_c` | O-Yoroi C | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_hoso_a [oyoroi2 -> agent_shader] |
| 4 | `onr_o_yoroi_d` | O-Yoroi D | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_hoso_b [oyoroi2 -> agent_shader] |
| 5 | `onr_o_yoroi_e` | O-Yoroi E | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_hoso_c [oyoroi3 -> agent_shader] |
| 6 | `onr_o_yoroi_f` | O-Yoroi F | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_yama_a [oyoroi3 -> agent_shader] |
| 7 | `onr_o_yoroi_g` | O-Yoroi G | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_yama_b [oyoroi4 -> agent_shader] |
| 8 | `onr_o_yoroi_h` | O-Yoroi H | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_yama_c [oyoroi4 -> agent_shader] |
| 9 | `onr_o_yoroi_i` | O-Yoroi I | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_special [oyoroi5 -> agent_shader] |
| 10 | `onr_o_yoroi_j` | O-Yoroi J | **PASS** | ✅ OK (no 0x40, 0x101000d) | oyoroi_bandit [oyoroi5 -> agent_shader] |
| 11 | `onr_haramaki_dou_a` | Haramaki Dou A | **PASS** | ✅ OK (no 0x40, 0x101000d) | haramaki_hoso [samuraiTrig4 -> agent_shader] |
| 12 | `onr_haramaki_dou_b` | Haramaki Dou B | **PASS** | ✅ OK (no 0x40, 0x101000d) | haramaki_yama [samuraiTrig2 -> agent_shader] |
| 13 | `onr_haramaki_dou_c` | Haramaki Dou C | **PASS** | ✅ OK (no 0x40, 0x101000d) | haramaki_bandit [samuraiTrig3 -> agent_shader] |
| 14 | `onr_haramaki_dou_d` | Haramaki Dou D | **PASS** | ✅ OK (no 0x40, 0x101000d) | haramaki_neutral [samuraiTrig1 -> agent_shader] |
| 15 | `onr_haramaki_douo` | O-Sode Haramaki Dou | **PASS** | ✅ OK (no 0x40, 0x101000d) | haramaki_neutral [samuraiTrig1 -> agent_shader] |
| 16 | `onr_haramaki_dout_a` | Tsubo-Sode Haramaki Dou A | **PASS** | ✅ OK (no 0x40, 0x101000d) | haramaki_white [samuraiTrig1 -> agent_shader] |
| 17 | `onr_haramaki_dout_b` | Tsubo-Sode Haramaki Dou B | **PASS** | ✅ OK (no 0x40, 0x101000d) | haramaki_red [samuraiTrig2 -> agent_shader] |
| 18 | `onr_hitatare` | Hitatare | **PASS** | ✅ OK (no 0x40, 0x2101000d) | hitatare5 [costumesTrig6 -> agent_shader]; hitatare4 [costumesTrig2 -> agent_shader]; hitatare3 [costumesTrig1 -> agent_shader] |
| 19 | `onr_coarse_kosode_a` | Coarse Kosode A | **PASS** | ✅ OK (no 0x40, 0x2101000d) | cloth_tunic_a [costumesTrig7 -> agent_shader] |
| 20 | `onr_coarse_kosode_b` | Coarse Kosode B | **PASS** | ✅ OK (no 0x40, 0x2101000d) | cloth_tunic_b [costumesTrig7 -> agent_shader] |
| 21 | `onr_coarse_kosode_c` | Coarse Kosode C | **PASS** | ✅ OK (no 0x40, 0x2101000d) | cloth_tunic_c [costumesTrig7 -> agent_shader] |
| 22 | `onr_kosode_a` | Kosode A | **PASS** | ✅ OK (no 0x40, 0x2101000d) | simple_shirt_a [costumesTrig5 -> agent_shader] |
| 23 | `onr_kosode_b` | Kosode B | **PASS** | ✅ OK (no 0x40, 0x2101000d) | simple_shirt_b [costumesTrig5 -> agent_shader] |
| 24 | `onr_kosode_c` | Kosode C | **PASS** | ✅ OK (no 0x40, 0x2101000d) | simple_shirt_c [costumesTrig5 -> agent_shader] |
| 25 | `onr_kosode_d` | Kosode D | **PASS** | ✅ OK (no 0x40, 0x2101000d) | simple_shirt_d [costumesTrig5 -> agent_shader] |
| 26 | `onr_kosode_e` | Kosode E | **PASS** | ✅ OK (no 0x40, 0x2101000d) | simple_shirt_e [costumesTrig5 -> agent_shader] |
| 27 | `onr_samurai_eboshi` | Samurai Eboshi | **PASS** | ✅ OK (no 0x40, 0x2001000c) | samurai_eboshi [headgear_texture -> tex_mul_color_alpha] |
| 28 | `onr_ori_eboshi` | Ori-Eboshi | **PASS** | ✅ OK (no 0x40, 0x2001000c) | ori_eboshi [headgear_texture -> tex_mul_color_alpha] |
| 29 | `onr_tateage_eboshi` | Tateage-Eboshi | **PASS** | ✅ OK (no 0x40, 0x2001000c) | tateage_eboshi [headgear_texture -> tex_mul_color_alpha] |
| 30 | `onr_tachi_eboshi` | Tachi-Eboshi | **PASS** | ✅ OK (no 0x40, 0x2001000c) | tachi_eboshi [headgear_texture -> tex_mul_color_alpha] |
| 31 | `onr_happuri_eboshi` | Happuri Eboshi | **PASS** | ✅ OK (no 0x40, 0x2001000c) | happuri_eboshi [eboshi_texture -> agent_shader] |
| 32 | `onr_kasa_jikoro_kabuto` | Kasa-Jikoro Kabuto A | **PASS** | ✅ OK (no 0x40, 0x1000c) | kasa_jikoro_kabuto_neutral [kabuto_texture_2 -> agent_shader] |
| 33 | `onr_kasa_jikoro_kabuto_2` | Kasa-Jikoro Kabuto B | **PASS** | ✅ OK (no 0x40, 0x1000c) | kasa_jikoro_kabuto_hoso [kabuto_texture -> agent_shader] |
| 34 | `onr_kasa_jikoro_kabuto_3` | Kasa-Jikoro Kabuto C | **PASS** | ✅ OK (no 0x40, 0x1000c) | kasa_jikoro_kabuto_yama [kabuto_texture -> agent_shader] |
| 35 | `onr_kasa_jikoro_kabuto_4` | Kasa-Jikoro Kabuto D | **PASS** | ✅ OK (no 0x40, 0x1000c) | kabuto_hoso_a [helm -> iron_shader] |
| 36 | `onr_kasa_jikoro_kabuto_5` | Kasa-Jikoro Kabuto E | **PASS** | ✅ OK (no 0x40, 0x1000c) | kabuto_hoso_b [helm -> iron_shader] |
| 37 | `onr_waraji_a` | Waraji A | **PASS** | ✅ OK (no 0x40, 0x20010f0e) | waraji_a [costumesTrig3 -> agent_shader] |
| 38 | `onr_waraji_b` | Waraji B | **PASS** | ✅ OK (no 0x40, 0x20010f0e) | waraji_b [costumesTrig3 -> agent_shader] |
| 39 | `onr_kyahan` | Kyahan | **PASS** | ✅ OK (no 0x40, 0x10f0e) | ashigaru_suneate [costumesTrig7 -> agent_shader] |
| 40 | `onr_kegutsu` | Kegutsu | **PASS** | ✅ OK (no 0x40, 0x10f0e) | boot_samurai [costumesTrig3 -> agent_shader] |
| 41 | `onr_shino_suneate` | Shino Suneate A | **PASS** | ✅ OK (no 0x40, 0x10f0e) | suneate_a [costumesTrig1 -> agent_shader] |
| 42 | `onr_shino_suneate_b` | Shino Suneate B | **PASS** | ✅ OK (no 0x40, 0x10f0e) | light_suneate [costumesTrig3 -> agent_shader] |
| 43 | `onr_shino_suneate_c` | Shino Suneate C | **PASS** | ✅ OK (no 0x40, 0x10f0e) | suneate_c [costumesTrig6 -> agent_shader] |
| 44 | `onr_shino_suneate_d` | Shino Suneate D | **PASS** | ✅ OK (no 0x40, 0x10f0e) | suneate_b [costumesTrig2 -> agent_shader] |
| 45 | `gk_tachi_1` | Tachi | **PASS** | ✅ OK (no 0x40, 0x610003) | gekokujo_tachi_1 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_tachi_1_scabbard [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 46 | `gk_tachi_2` | Tachi | **PASS** | ✅ OK (no 0x40, 0x610003) | gekokujo_tachi_2 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_tachi_2_scabbard [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 47 | `gk_tachi_3` | Tachi | **PASS** | ✅ OK (no 0x40, 0xe10003) | gekokujo_tachi_3 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_tachi_3_scabbard [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 48 | `gk_tachi_4` | Soshu Tachi | **PASS** | ✅ OK (no 0x40, 0xe10003) | gekokujo_tachi_4 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_tachi_4_scabbard [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 49 | `gk_tachi_5` | Yamato Tachi | **PASS** | ✅ OK (no 0x40, 0xe10003) | gekokujo_tachi_5 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_tachi_5_scabbard [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 50 | `gk_nodachi_1` | Nodachi | **PASS** | ✅ OK (no 0x40, 0x610003) | gekokujo_nodachi_1 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_nodachi_1_scabbard [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 51 | `gk_nodachi_2` | Nodachi | **PASS** | ✅ OK (no 0x40, 0x610003) | gekokujo_nodachi_2 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_nodachi_2_scabbard [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 52 | `gk_naginata_1` | Naginata | **PASS** | ✅ OK (no 0x40, 0x8650004) | gekokujo_naginata_1 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 53 | `gk_naginata_2` | Naginata | **PASS** | ✅ OK (no 0x40, 0x8650004) | gekokujo_naginata_2 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 54 | `gk_naginata_3` | Naginata | **PASS** | ✅ OK (no 0x40, 0x8650004) | gekokujo_naginata_3 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 55 | `gk_naginata_4` | Soshu Naginata | **PASS** | ✅ OK (no 0x40, 0x8650004) | gekokujo_naginata_4 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 56 | `gk_yari_bamboo_1` | Bamboo Yari | **PASS** | ✅ OK (pike flag 0x40000000) | gf_bamboo_yari [gf_lances -> nospecular_shader_noskin_bump_high_Instanced] |
| 57 | `gk_fukuro_yari_1` | Fukuro Yari Pike | **PASS** | ✅ OK (pike flag 0x40000000) | gekokujo_fukuro_yari_1 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 58 | `gk_fukuro_yari_2` | Fukuro Yari Pike | **PASS** | ✅ OK (pike flag 0x40000000) | gekokujo_fukuro_yari_2 [gekokujo_weapons_1 -> specular_shader_noskin_bump_high_Instanced] |
| 59 | `gk_yumi_1` | Yumi | **PASS** | ✅ OK (no 0x40, 0x610008) | gekokujo_yumi_1 [gekokujo_weapons_2 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_yumi_1_carry [gekokujo_weapons_2 -> specular_shader_noskin_bump_high_Instanced] |
| 60 | `gk_yumi_2` | War Yumi | **PASS** | ✅ OK (no 0x40, 0x610008) | gekokujo_yumi_2 [gekokujo_weapons_2 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_yumi_2_carry [gekokujo_weapons_2 -> specular_shader_noskin_bump_high_Instanced] |
| 61 | `gk_yumi_3` | Simple Yumi | **PASS** | ✅ OK (no 0x40, 0x610008) | gekokujo_yumi_3 [gekokujo_weapons_2 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_yumi_3_carry [gekokujo_weapons_2 -> specular_shader_noskin_bump_high_Instanced] |
| 62 | `gk_yumi_4` | Short Yumi | **PASS** | ✅ OK (no 0x40, 0x610008) | gekokujo_yumi_4 [gekokujo_weapons_2 -> specular_shader_noskin_bump_high_Instanced]; gekokujo_yumi_4_carry [gekokujo_weapons_2 -> specular_shader_noskin_bump_high_Instanced] |
| 63 | `gk_arrows_1` | Target Arrows | **PASS** | ✅ OK (no 0x40, 0x18005) | gf_arrow_1 [gf_quiver_1 -> specular_shader_noskin_bump_high_Instanced]; gf_arrow_1_flying [gf_quiver_1 -> specular_shader_noskin_bump_high_Instanced]; gf_quiver_1 [gf_quiver_1 -> specular_shader_noskin_bump_high_Instanced] |
| 64 | `gk_arrows_2` | Arrows | **PASS** | ✅ OK (no 0x40, 0x10005) | gf_arrow_2 [gf_quiver_1 -> specular_shader_noskin_bump_high_Instanced]; gf_arrow_2_flying [gf_quiver_1 -> specular_shader_noskin_bump_high_Instanced]; gf_quiver_2 [gf_quiver_1 -> specular_shader_noskin_bump_high_Instanced] |
| 65 | `gk_jingasa_1` | Jingasa | **PASS** | ✅ OK (no 0x40, 0x1000c) | gekokujo_jingasa_1 [gekokujo_kasa_1 -> specular_shader_noskin_bump_high_Instanced] |
| 66 | `gk_jingasa_2` | Jingasa | **PASS** | ✅ OK (no 0x40, 0x1000c) | gekokujo_jingasa_2 [gekokujo_kasa_1 -> specular_shader_noskin_bump_high_Instanced] |
| 67 | `gk_jingasa_3` | Jingasa | **PASS** | ✅ OK (no 0x40, 0x1000c) | gekokujo_jingasa_3 [gekokujo_kasa_1 -> specular_shader_noskin_bump_high_Instanced] |
| 68 | `gk_sugegasa_1` | Sugegasa | **PASS** | ✅ OK (no 0x40, 0x1000c) | gekokujo_sugegasa [gekokujo_kasa_sugegasa -> standart_shader_bump_nospec_high_Instanced] |
| 69 | `gk_kimono_1_1` | Men's Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_1_1 [gekokujo_kimono_1_1 -> standart_shader_skin_bump_nospec_high] |
| 70 | `gk_kimono_1_2` | Men's Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_1_2 [gekokujo_kimono_1_2 -> standart_shader_skin_bump_nospec_high] |
| 71 | `gk_kimono_1_3` | Men's Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_1_3 [gekokujo_kimono_1_3 -> standart_shader_skin_bump_nospec_high] |
| 72 | `gk_kimono_2_1` | Field Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_2_1 [gekokujo_kimono_2_1 -> standart_shader_skin_bump_nospec_high] |
| 73 | `gk_kimono_2_2` | Field Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_2_2 [gekokujo_kimono_2_2 -> standart_shader_skin_bump_nospec_high] |
| 74 | `gk_kimono_2_3` | Field Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_2_3 [gekokujo_kimono_2_3 -> standart_shader_skin_bump_nospec_high] |
| 75 | `gk_kimono_2_monk` | Monk's Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_2_monk [gekokujo_kimono_2_monk -> standart_shader_skin_bump_nospec_high] |
| 76 | `gk_kimono_3_1` | Women's Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_3_1 [gekokujo_kimono_3_1 -> standart_shader_skin_bump_nospec_high] |
| 77 | `gk_kimono_3_2` | Women's Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_3_2 [gekokujo_kimono_3_2 -> standart_shader_skin_bump_nospec_high] |
| 78 | `gk_kimono_3_3` | Women's Clothes | **PASS** | ✅ OK (no 0x40, 0x2101000d) | gekokujo_kimono_3_3 [gekokujo_kimono_3_3 -> standart_shader_skin_bump_nospec_high] |
