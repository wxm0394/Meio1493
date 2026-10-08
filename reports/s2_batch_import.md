# S2 阶段 4：批量导入装备全量清单 (s2_batch_import)

> **编译状态**：WRECK 1.0.0 编译通过（0 错误，0 警告阻断）。
> **底座版本**：Meio1493 (基于 Dickplomacy Reloaded)。
> **导入总计**：78 款室町/战国时代和式核心装备资产（44 款 Onin no Ran 护甲足具头饰，34 款 下克上 冷兵器服饰阵笠）。
> **阵营归属**：全 78 件装备均已绑定 `all_kingdoms` (`fac_kingdom_1` ~ `fac_kingdom_6`) 与 `abundance(100)`、`itp_merchandise`，支持全图城镇武器/防具商人自然刷出。

---

## 1. 大铠 (O-Yoroi) - 10 款
重型武士具足，高防护（身防 68~74，腿防 58~62），力量需求 11~13。

| 序号 | 物品 ID (`itm_`) | 游戏显示名 | 模型网格 (Mesh) | 所在 BRF | 价格 | 防护 (身/腿) |
|---|---|---|---|---|---|---|
| 1 | `onr_o_yoroi_a` | O-Yoroi (Kuro-Ito Red) | oyoroi_neutral_a | onr_armours.brf | 12500 | 70 / 60 |
| 2 | `onr_o_yoroi_b` | O-Yoroi (Kuro-Ito White) | oyoroi_neutral_b | onr_armours.brf | 12500 | 70 / 60 |
| 3 | `onr_o_yoroi_c` | O-Yoroi (Hosokawa Blue) | oyoroi_hoso_a | onr_armours.brf | 13200 | 71 / 60 |
| 4 | `onr_o_yoroi_d` | O-Yoroi (Hosokawa Red) | oyoroi_hoso_b | onr_armours.brf | 13200 | 71 / 60 |
| 5 | `onr_o_yoroi_e` | O-Yoroi (Hosokawa Green) | oyoroi_hoso_c | onr_armours.brf | 13200 | 71 / 60 |
| 6 | `onr_o_yoroi_f` | O-Yoroi (Yamana Red) | oyoroi_yama_a | onr_armours.brf | 13200 | 71 / 60 |
| 7 | `onr_o_yoroi_g` | O-Yoroi (Yamana Black) | oyoroi_yama_b | onr_armours.brf | 13200 | 71 / 60 |
| 8 | `onr_o_yoroi_h` | O-Yoroi (Yamana White) | oyoroi_yama_c | onr_armours.brf | 13200 | 71 / 60 |
| 9 | `onr_o_yoroi_i` | O-Yoroi (Kin-Kozane Special) | oyoroi_special | onr_armours.brf | 14500 | 74 / 62 |
| 10 | `onr_o_yoroi_j` | O-Yoroi (Sabitsuke Iron) | oyoroi_bandit | onr_armours.brf | 11800 | 68 / 58 |

---

## 2. 腹卷 (Haramaki) - 7 款
中型武士防护甲，机动与防护兼备（身防 38~46，腿防 36~42），力量需求 6~8。

| 序号 | 物品 ID (`itm_`) | 游戏显示名 | 模型网格 (Mesh) | 所在 BRF | 价格 | 防护 (身/腿) |
|---|---|---|---|---|---|---|
| 11 | `onr_haramaki_dou_a` | Haramaki Dou (Hosokawa) | haramaki_hoso | onr_armours.brf | 4800 | 44 / 40 |
| 12 | `onr_haramaki_dou_b` | Haramaki Dou (Yamana) | haramaki_yama | onr_armours.brf | 4800 | 44 / 40 |
| 13 | `onr_haramaki_dou_c` | Haramaki Dou (Bandit) | haramaki_bandit | onr_armours.brf | 3600 | 38 / 36 |
| 14 | `onr_haramaki_dou_d` | Haramaki Dou (Neutral) | haramaki_neutral | onr_armours.brf | 4200 | 40 / 38 |
| 15 | `onr_haramaki_douo` | Haramaki Dou-O | haramaki_douo | onr_armours.brf | 5200 | 46 / 42 |
| 16 | `onr_haramaki_dout_a` | Haramaki Dou-T A | haramaki_dout_a | onr_armours.brf | 5400 | 46 / 42 |
| 17 | `onr_haramaki_dout_b` | Haramaki Dou-T B | haramaki_dout_b | onr_armours.brf | 5400 | 46 / 42 |

---

## 3. 直垂与小袖 (Hitatare & Kosode) - 9 款
室町武家正装与平民小袖，平民/便服标识 (`itp_civilian`)。

| 序号 | 物品 ID (`itm_`) | 游戏显示名 | 模型网格 (Mesh) | 所在 BRF | 价格 | 防护 (身/腿) |
|---|---|---|---|---|---|---|
| 18 | `onr_hitatare` | Hitatare Formal Robe | hitatare5/4/3 | onr_hitatare.brf | 380 | 12 / 6 |
| 19 | `onr_coarse_kosode_a` | Coarse Kosode A | cloth_tunic_a | onr_costumesTrig1.brf | 55 | 7 / 2 |
| 20 | `onr_coarse_kosode_b` | Coarse Kosode B | cloth_tunic_b | onr_costumesTrig1.brf | 55 | 7 / 2 |
| 21 | `onr_coarse_kosode_c` | Coarse Kosode C | cloth_tunic_c | onr_costumesTrig1.brf | 55 | 7 / 2 |
| 22 | `onr_kosode_a` | Common Kosode A | simple_shirt_a | onr_costumesTrig1.brf | 120 | 10 / 4 |
| 23 | `onr_kosode_b` | Common Kosode B | simple_shirt_b | onr_costumesTrig1.brf | 120 | 10 / 4 |
| 24 | `onr_kosode_c` | Common Kosode C | simple_shirt_c | onr_costumesTrig1.brf | 120 | 10 / 4 |
| 25 | `onr_kosode_d` | Common Kosode D | simple_shirt_d | onr_costumesTrig1.brf | 120 | 10 / 4 |
| 26 | `onr_kosode_e` | Common Kosode E | simple_shirt_e | onr_costumesTrig1.brf | 120 | 10 / 4 |

---

## 4. 室町乌帽子与兜 (Eboshi & Kabuto) - 10 款
室町经典武士头饰（折乌帽子、立乌帽子、半首）与笠錣兜。

| 序号 | 物品 ID (`itm_`) | 游戏显示名 | 模型网格 (Mesh) | 所在 BRF | 价格 | 头防 |
|---|---|---|---|---|---|---|
| 27 | `onr_samurai_eboshi` | Samurai Eboshi | samurai_eboshi | onr_items1.brf | 180 | 15 |
| 28 | `onr_ori_eboshi` | Ori-Eboshi | ori_eboshi | onr_items1.brf | 160 | 14 |
| 29 | `onr_tateage_eboshi` | Tateage-Eboshi | tateage_eboshi | onr_items1.brf | 200 | 16 |
| 30 | `onr_tachi_eboshi` | Tachi-Eboshi | tachi_eboshi | onr_items1.brf | 220 | 16 |
| 31 | `onr_happuri_eboshi` | Happuri Eboshi | happuri_eboshi | onr_items1.brf | 320 | 22 |
| 32 | `onr_kasa_jikoro_kabuto` | Kasa-Jikoro Kabuto | kasa_jikoro_kabuto_neutral | onr_items1.brf | 2800 | 44 |
| 33 | `onr_kasa_jikoro_kabuto_2` | Kasa-Jikoro Kabuto (Hosokawa) | kasa_jikoro_kabuto_hoso | onr_items1.brf | 3100 | 46 |
| 34 | `onr_kasa_jikoro_kabuto_3` | Kasa-Jikoro Kabuto (Yamana) | kasa_jikoro_kabuto_yama | onr_items1.brf | 3100 | 46 |
| 35 | `onr_kasa_jikoro_kabuto_4` | Kasa-Jikoro Kabuto A | kabuto_hoso_a | onr_items1.brf | 2900 | 45 |
| 36 | `onr_kasa_jikoro_kabuto_5` | Kasa-Jikoro Kabuto B | kabuto_hoso_b | onr_items1.brf | 2900 | 45 |

---

## 5. 足具/草鞋与胫当 (Footwear) - 8 款
彻底解决原版赤脚与脚踝透明悬空问题，全带骨骼附着标志 (`itp_attach_armature`)。

| 序号 | 物品 ID (`itm_`) | 游戏显示名 | 模型网格 (Mesh) | 所在 BRF | 价格 | 腿防 |
|---|---|---|---|---|---|---|
| 37 | `onr_waraji_a` | Waraji Straw Sandals A | waraji_a | onr_armours.brf | 30 | 4 |
| 38 | `onr_waraji_b` | Waraji Straw Sandals B | waraji_b | onr_armours.brf | 30 | 4 |
| 39 | `onr_kyahan` | Kyahan Leg Wraps | ashigaru_suneate | onr_armours.brf | 95 | 10 |
| 40 | `onr_kegutsu` | Kegutsu Fur Boots | boot_samurai | onr_armours.brf | 280 | 16 |
| 41 | `onr_shino_suneate` | Shino Suneate Greaves A | suneate_a | onr_armours.brf | 520 | 24 |
| 42 | `onr_shino_suneate_b` | Shino Suneate Greaves B | light_suneate | onr_armours.brf | 580 | 25 |
| 43 | `onr_shino_suneate_c` | Shino Suneate Greaves C | suneate_c | onr_armours.brf | 620 | 26 |
| 44 | `onr_shino_suneate_d` | Shino Suneate Greaves D | suneate_b | onr_armours.brf | 680 | 27 |

---

## 6. 和式冷兵器 (Weapons) - 20 款 (零铁炮)
涵盖太刀、野太刀、薙刀、竹枪、袋枪方阵长枪、和弓与竹箭，全带专用刀鞘与箭袋网格。

| 序号 | 物品 ID (`itm_`) | 游戏显示名 | 类型 | 模型网格 (Mesh) | 所在 BRF | 价格 | 核心性能 (长/速/伤) |
|---|---|---|---|---|---|---|---|
| 45 | `gk_tachi_1` | Tachi | 太刀 | gekokujo_tachi_1 | gk_gekokujo_weapons.brf | 729 | 89 / 105 / 30c |
| 46 | `gk_tachi_2` | Tachi | 太刀 | gekokujo_tachi_2 | gk_gekokujo_weapons.brf | 750 | 89 / 105 / 30c |
| 47 | `gk_tachi_3` | Tachi | 太刀 | gekokujo_tachi_3 | gk_gekokujo_weapons.brf | 800 | 89 / 105 / 31c |
| 48 | `gk_tachi_4` | Soshu Tachi | 相州太刀 | gekokujo_tachi_4 | gk_gekokujo_weapons.brf | 1450 | 89 / 105 / 33c |
| 49 | `gk_tachi_5` | Yamato Tachi | 大和太刀 | gekokujo_tachi_5 | gk_gekokujo_weapons.brf | 1550 | 89 / 105 / 33c |
| 50 | `gk_nodachi_1` | Nodachi | 野太刀 | gekokujo_nodachi_1 | gk_gekokujo_weapons.brf | 920 | 123 / 92 / 38c |
| 51 | `gk_nodachi_2` | Nodachi | 野太刀 | gekokujo_nodachi_2 | gk_gekokujo_weapons.brf | 960 | 123 / 92 / 38c |
| 52 | `gk_naginata_1` | Naginata | 薙刀 | gekokujo_naginata_1 | gk_gekokujo_weapons.brf | 850 | 165 / 92 / 38c/20p |
| 53 | `gk_naginata_2` | Naginata | 薙刀 | gekokujo_naginata_2 | gk_gekokujo_weapons.brf | 880 | 165 / 92 / 38c/20p |
| 54 | `gk_naginata_3` | Naginata | 薙刀 | gekokujo_naginata_3 | gk_gekokujo_weapons.brf | 920 | 165 / 92 / 39c/21p |
| 55 | `gk_naginata_4` | Soshu Naginata | 相州薙刀 | gekokujo_naginata_4 | gk_gekokujo_weapons.brf | 1650 | 165 / 94 / 41c/22p |
| 56 | `gk_yari_bamboo_1` | Bamboo Yari | 竹枪 | gf_bamboo_yari | gk_bogmir.brf | 80 | 170 / 88 / 20p |
| 57 | `gk_fukuro_yari_1` | Fukuro Yari Pike | 袋枪长枪 | gekokujo_fukuro_yari_1 | gk_gekokujo_weapons.brf | 380 | 240 / 75 / 24p |
| 58 | `gk_fukuro_yari_2` | Fukuro Yari Pike | 袋枪长枪 | gekokujo_fukuro_yari_2 | gk_gekokujo_weapons.brf | 420 | 245 / 75 / 25p |
| 59 | `gk_yumi_1` | Yumi | 和弓 | gekokujo_yumi_1 | gk_gekokujo_weapons.brf | 150 | 97 速 / 48 弹速 / 15p |
| 60 | `gk_yumi_2` | Bamboo Yumi | 竹和弓 | gekokujo_yumi_2 | gk_gekokujo_weapons.brf | 192 | 97 速 / 53 弹速 / 17p |
| 61 | `gk_yumi_3` | War Yumi | 战和弓 | gekokujo_yumi_3 | gk_gekokujo_weapons.brf | 360 | 94 速 / 57 弹速 / 21p |
| 62 | `gk_yumi_4` | Short Yumi | 半弓/短和弓 | gekokujo_yumi_4 | gk_gekokujo_weapons.brf | 240 | 99 速 / 51 弹速 / 18p |
| 63 | `gk_arrows_1` | Target Arrows | 练习竹箭 | gf_arrow_1 | gk_bogmir.brf | 72 | 30 支 / +1 伤 |
| 64 | `gk_arrows_2` | Bamboo Arrows | 实战竹箭 | gf_arrow_2 | gk_bogmir.brf | 124 | 30 支 / +2 伤 |

---

## 7. 下克上阵笠与町人和服 (Hats & Clothes) - 14 款
包含多种素色阵笠、菅笠、町人日常小袖、野良着工作服、僧侣袈裟、女性振袖和服。

| 序号 | 物品 ID (`itm_`) | 游戏显示名 | 类型 | 模型网格 (Mesh) | 所在 BRF | 价格 | 防护 |
|---|---|---|---|---|---|---|---|
| 65 | `gk_jingasa_1` | Jingasa | 素色阵笠 | gekokujo_jingasa_1 | gk_gekokujo_helmets_kasa.brf | 65 | 头防 14 |
| 66 | `gk_jingasa_2` | Jingasa | 素色阵笠 | gekokujo_jingasa_2 | gk_gekokujo_helmets_kasa.brf | 65 | 头防 14 |
| 67 | `gk_jingasa_3` | Jingasa | 素色阵笠 | gekokujo_jingasa_3 | gk_gekokujo_helmets_kasa.brf | 65 | 头防 14 |
| 68 | `gk_sugegasa_1` | Sugegasa | 菅笠 | gekokujo_kasa_sugegasa | gk_gekokujo_helmets_kasa.brf | 45 | 头防 10 |
| 69 | `gk_kimono_1_1` | Men's Clothes A | 町人和服 | gekokujo_kimono_1_1 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 70 | `gk_kimono_1_2` | Men's Clothes B | 町人和服 | gekokujo_kimono_1_2 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 71 | `gk_kimono_1_3` | Men's Clothes C | 町人和服 | gekokujo_kimono_1_3 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 72 | `gk_kimono_2_1` | Field Clothes A | 野良着/工作服 | gekokujo_kimono_2_1 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 73 | `gk_kimono_2_2` | Field Clothes B | 野良着/工作服 | gekokujo_kimono_2_2 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 74 | `gk_kimono_2_3` | Field Clothes C | 野良着/工作服 | gekokujo_kimono_2_3 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 75 | `gk_kimono_2_monk` | Monk's Clothes | 僧侣僧服 | gekokujo_kimono_2_monk | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 76 | `gk_kimono_3_1` | Women's Clothes A | 女性和服 | gekokujo_kimono_3_1 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 77 | `gk_kimono_3_2` | Women's Clothes B | 女性和服 | gekokujo_kimono_3_2 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |
| 78 | `gk_kimono_3_3` | Women's Clothes C | 女性和服 | gekokujo_kimono_3_3 | gk_gekokujo_clothes.brf | 65 | 身防 10 / 腿防 2 |

---

## 8. 测试调用方法
1. **一键获取全套测试装**：
   大地图点击 **营地 -> 干点事情** 或 **营地 -> 作弊菜单** -> 点击 **【1493测试】直接获取和风全套小样**，即可一键将大铠、乌帽子、阵笠、草鞋、太刀、薙刀、和弓、竹箭 8 件套直接塞入物品栏。
2. **作弊全量挑选**：
   大地图点击 **营地 -> 作弊菜单 -> 寻找物品** -> 点击 **【明应1493】直达新增日式装备范围**，即可直接在货架上任意取用这 78 件装备中的任何一件。
3. **商店自然刷新**：
   进入任意城镇集市，点击 **【明应1493测试】立即刷新本镇武器店与防具店库存**，商人货架将按权重自然刷出这 78 件日式装备。
