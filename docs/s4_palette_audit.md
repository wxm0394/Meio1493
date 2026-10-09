# S4 服饰甲胄色彩空间与色相审计表 (Palette Audit)

> **规范依据**：D12 真实脚本测算原则；通过 PIL 读取贴图像素平均 RGB 与 HSV 色相度数计算得出。

## 1. 颜色分类统计分布

| 色系分类 | 包含装备数 | 推荐对应势力定位 |
| :--- | :---: | :--- |
| **红色/朱赤 (山名)** | 13 | 参见势力特色配色规划 |
| **灰色/鼠色** | 8 | 参见势力特色配色规划 |
| **橙色/柿色/茶褐 (六角)** | 6 | 参见势力特色配色规划 |
| **白色/素白** | 5 | 参见势力特色配色规划 |
| **紫色/紫紺/紫威 (细川专属)** | 3 | 参见势力特色配色规划 |

## 2. 细川高雅紫色装备清单 (Hosokawa Purple)

| 物品 ID | 显示名 | 类别 | 网格名 | 贴图文件 | 主色 Hex | 色相 (Hue) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `onr_o_yoroi_c` | O-Yoroi C | 身体甲胄/衣服 | `oyoroi_hoso_a` | `oyoroi2.dds` | `#8F8187` | 334.3° |
| `onr_o_yoroi_d` | O-Yoroi D | 身体甲胄/衣服 | `oyoroi_hoso_b` | `oyoroi2.dds` | `#8F8187` | 334.3° |
| `onr_o_yoroi_e` | O-Yoroi E | 身体甲胄/衣服 | `oyoroi_hoso_c` | `oyoroi3.dds` | `#948082` | 354.0° |
| `onr_haramaki_dou_a` | Haramaki Dou A | 身体甲胄/衣服 | `haramaki_hoso` | `samuraiTrig4.dds` | `#414457` | 231.8° |
| `onr_coarse_kosode_a` | Coarse Kosode A | 身体甲胄/衣服 | `cloth_tunic_a` | `costumesTrig7.dds` | `#B4A5A3` | 7.1° |
| `onr_kosode_a` | Kosode A | 身体甲胄/衣服 | `simple_shirt_a` | `costumesTrig5.dds` | `#D2CCCA` | 15.0° |
| `onr_kasa_jikoro_kabuto_2` | Kasa-Jikoro Kabuto B | 头盔/帽子 | `kasa_jikoro_kabuto_hoso` | `kabuto_texture.dds` | `#796B63` | 21.8° |
| `onr_kasa_jikoro_kabuto_4` | Kasa-Jikoro Kabuto D | 头盔/帽子 | `kabuto_hoso_a` | `helm.dds` | `#97898D` | 342.9° |
| `onr_kasa_jikoro_kabuto_5` | Kasa-Jikoro Kabuto E | 头盔/帽子 | `kabuto_hoso_b` | `helm.dds` | `#97898D` | 342.9° |

## 3. 全量服饰/头盔色彩审计明细

| 物品 ID | 显示名 | 类别 | 主色 Hex | 色相 | 色系判定 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `onr_o_yoroi_a` | O-Yoroi A | 身体甲胄/衣服 | `#908984` | 25.0° | 橙色/柿色/茶褐 (六角) |
| `onr_o_yoroi_b` | O-Yoroi B | 身体甲胄/衣服 | `#908984` | 25.0° | 橙色/柿色/茶褐 (六角) |
| `onr_o_yoroi_c` | O-Yoroi C | 身体甲胄/衣服 | `#8F8187` | 334.3° | 紫色/紫紺/紫威 (细川专属) |
| `onr_o_yoroi_d` | O-Yoroi D | 身体甲胄/衣服 | `#8F8187` | 334.3° | 紫色/紫紺/紫威 (细川专属) |
| `onr_o_yoroi_e` | O-Yoroi E | 身体甲胄/衣服 | `#948082` | 354.0° | 红色/朱赤 (山名) |
| `onr_o_yoroi_f` | O-Yoroi F | 身体甲胄/衣服 | `#948082` | 354.0° | 红色/朱赤 (山名) |
| `onr_o_yoroi_g` | O-Yoroi G | 身体甲胄/衣服 | `#866967` | 3.9° | 红色/朱赤 (山名) |
| `onr_o_yoroi_h` | O-Yoroi H | 身体甲胄/衣服 | `#866967` | 3.9° | 红色/朱赤 (山名) |
| `onr_o_yoroi_i` | O-Yoroi I | 身体甲胄/衣服 | `#9E8A7B` | 25.7° | 橙色/柿色/茶褐 (六角) |
| `onr_o_yoroi_j` | O-Yoroi J | 身体甲胄/衣服 | `#9E8A7B` | 25.7° | 橙色/柿色/茶褐 (六角) |
| `onr_haramaki_dou_a` | Haramaki Dou A | 身体甲胄/衣服 | `#414457` | 231.8° | 紫色/紫紺/紫威 (细川专属) |
| `onr_haramaki_dou_b` | Haramaki Dou B | 身体甲胄/衣服 | `#58282B` | 356.2° | 红色/朱赤 (山名) |
| `onr_haramaki_dou_c` | Haramaki Dou C | 身体甲胄/衣服 | `#544735` | 34.8° | 橙色/柿色/茶褐 (六角) |
| `onr_haramaki_dou_d` | Haramaki Dou D | 身体甲胄/衣服 | `#5E5C5D` | 330.0° | 灰色/鼠色 |
| `onr_haramaki_douo` | O-Sode Haramaki Dou | 身体甲胄/衣服 | `#5E5C5D` | 330.0° | 灰色/鼠色 |
| `onr_haramaki_dout_a` | Tsubo-Sode Haramaki Dou A | 身体甲胄/衣服 | `#5E5C5D` | 330.0° | 灰色/鼠色 |
| `onr_haramaki_dout_b` | Tsubo-Sode Haramaki Dou B | 身体甲胄/衣服 | `#58282B` | 356.2° | 红色/朱赤 (山名) |
| `onr_coarse_kosode_a` | Coarse Kosode A | 身体甲胄/衣服 | `#B4A5A3` | 7.1° | 红色/朱赤 (山名) |
| `onr_coarse_kosode_b` | Coarse Kosode B | 身体甲胄/衣服 | `#B4A5A3` | 7.1° | 红色/朱赤 (山名) |
| `onr_coarse_kosode_c` | Coarse Kosode C | 身体甲胄/衣服 | `#B4A5A3` | 7.1° | 红色/朱赤 (山名) |
| `onr_kosode_a` | Kosode A | 身体甲胄/衣服 | `#D2CCCA` | 15.0° | 白色/素白 |
| `onr_kosode_b` | Kosode B | 身体甲胄/衣服 | `#D2CCCA` | 15.0° | 白色/素白 |
| `onr_kosode_c` | Kosode C | 身体甲胄/衣服 | `#D2CCCA` | 15.0° | 白色/素白 |
| `onr_kosode_d` | Kosode D | 身体甲胄/衣服 | `#D2CCCA` | 15.0° | 白色/素白 |
| `onr_kosode_e` | Kosode E | 身体甲胄/衣服 | `#D2CCCA` | 15.0° | 白色/素白 |
| `onr_samurai_eboshi` | Samurai Eboshi | 头盔/帽子 | `#BBB9B4` | 42.9° | 灰色/鼠色 |
| `onr_ori_eboshi` | Ori-Eboshi | 头盔/帽子 | `#BBB9B4` | 42.9° | 灰色/鼠色 |
| `onr_tateage_eboshi` | Tateage-Eboshi | 头盔/帽子 | `#BBB9B4` | 42.9° | 灰色/鼠色 |
| `onr_tachi_eboshi` | Tachi-Eboshi | 头盔/帽子 | `#BBB9B4` | 42.9° | 灰色/鼠色 |
| `onr_happuri_eboshi` | Happuri Eboshi | 头盔/帽子 | `#424041` | 330.0° | 灰色/鼠色 |
| `onr_kasa_jikoro_kabuto` | Kasa-Jikoro Kabuto A | 头盔/帽子 | `#5C5545` | 41.7° | 橙色/柿色/茶褐 (六角) |
| `onr_kasa_jikoro_kabuto_2` | Kasa-Jikoro Kabuto B | 头盔/帽子 | `#796B63` | 21.8° | 红色/朱赤 (山名) |
| `onr_kasa_jikoro_kabuto_3` | Kasa-Jikoro Kabuto C | 头盔/帽子 | `#796B63` | 21.8° | 红色/朱赤 (山名) |
| `onr_kasa_jikoro_kabuto_4` | Kasa-Jikoro Kabuto D | 头盔/帽子 | `#97898D` | 342.9° | 红色/朱赤 (山名) |
| `onr_kasa_jikoro_kabuto_5` | Kasa-Jikoro Kabuto E | 头盔/帽子 | `#97898D` | 342.9° | 红色/朱赤 (山名) |
