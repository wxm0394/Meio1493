# S2 物品下标核对报告 (s2_item_index)

> **物品总数**：1008 (下标 0 ~ 1007)

## 1. 插入位置与前后邻接分析

- **78 件新资产下标范围**：875 ~ 952 (共 78 件)
- **插入形态**：**插在中间**（位于底座原生装备末尾与 modmerger 追加的 TPE 锦标赛装备之间）
- **紧邻前项物品**：下标 874 (`itm_future_ranged05`，底座占位符投掷刀)
- **紧邻后项物品**：下标 953 (`itm_red_tpe_tunic`，modmerger 追加的 TPE 锦标赛长袍)
- **被后移的物品总数**：55 件 (下标 953 ~ 1007，包含 54 件 `tpe_*` 物品及最终哨兵项 `itm_items_end`)

### 为什么汇报的 '875~952' 与总数 1008 不一致？
1. **875 ~ 952** 是 78 件新导入日式装备的起始与结束下标：`952 - 875 + 1 = 78`。
2. 底座原始物品数量为 875 件（下标 0 ~ 874，最后一项是 `itm_future_ranged05`）。
3. 紧接着在 `module_items.py` 中注入 78 件装备（下标 875 ~ 952）。
4. 在此之后，`modmerger` 执行合并逻辑，动态向 `items` 列表追加了 54 件锦标赛增强套件物品（`tpe_red_tpe_tunic` 等，下标 953 ~ 1006）。
5. 最终项为 `itm_items_end`（下标 1007）。因此总数为 `1007 + 1 = 1008` 件。

## 2. 78 件导入物品完整下标清单

| 序号 | 物品 ID (`ID_items.py`) | 下标 | 来源 |
|---|---|---|---|
| 1 | `itm_onr_o_yoroi_a` | 875 | Onin no Ran |
| 2 | `itm_onr_o_yoroi_b` | 876 | Onin no Ran |
| 3 | `itm_onr_o_yoroi_c` | 877 | Onin no Ran |
| 4 | `itm_onr_o_yoroi_d` | 878 | Onin no Ran |
| 5 | `itm_onr_o_yoroi_e` | 879 | Onin no Ran |
| 6 | `itm_onr_o_yoroi_f` | 880 | Onin no Ran |
| 7 | `itm_onr_o_yoroi_g` | 881 | Onin no Ran |
| 8 | `itm_onr_o_yoroi_h` | 882 | Onin no Ran |
| 9 | `itm_onr_o_yoroi_i` | 883 | Onin no Ran |
| 10 | `itm_onr_o_yoroi_j` | 884 | Onin no Ran |
| 11 | `itm_onr_haramaki_dou_a` | 885 | Onin no Ran |
| 12 | `itm_onr_haramaki_dou_b` | 886 | Onin no Ran |
| 13 | `itm_onr_haramaki_dou_c` | 887 | Onin no Ran |
| 14 | `itm_onr_haramaki_dou_d` | 888 | Onin no Ran |
| 15 | `itm_onr_haramaki_douo` | 889 | Onin no Ran |
| 16 | `itm_onr_haramaki_dout_a` | 890 | Onin no Ran |
| 17 | `itm_onr_haramaki_dout_b` | 891 | Onin no Ran |
| 18 | `itm_onr_hitatare` | 892 | Onin no Ran |
| 19 | `itm_onr_coarse_kosode_a` | 893 | Onin no Ran |
| 20 | `itm_onr_coarse_kosode_b` | 894 | Onin no Ran |
| 21 | `itm_onr_coarse_kosode_c` | 895 | Onin no Ran |
| 22 | `itm_onr_kosode_a` | 896 | Onin no Ran |
| 23 | `itm_onr_kosode_b` | 897 | Onin no Ran |
| 24 | `itm_onr_kosode_c` | 898 | Onin no Ran |
| 25 | `itm_onr_kosode_d` | 899 | Onin no Ran |
| 26 | `itm_onr_kosode_e` | 900 | Onin no Ran |
| 27 | `itm_onr_samurai_eboshi` | 901 | Onin no Ran |
| 28 | `itm_onr_ori_eboshi` | 902 | Onin no Ran |
| 29 | `itm_onr_tateage_eboshi` | 903 | Onin no Ran |
| 30 | `itm_onr_tachi_eboshi` | 904 | Onin no Ran |
| 31 | `itm_onr_happuri_eboshi` | 905 | Onin no Ran |
| 32 | `itm_onr_kasa_jikoro_kabuto` | 906 | Onin no Ran |
| 33 | `itm_onr_kasa_jikoro_kabuto_2` | 907 | Onin no Ran |
| 34 | `itm_onr_kasa_jikoro_kabuto_3` | 908 | Onin no Ran |
| 35 | `itm_onr_kasa_jikoro_kabuto_4` | 909 | Onin no Ran |
| 36 | `itm_onr_kasa_jikoro_kabuto_5` | 910 | Onin no Ran |
| 37 | `itm_onr_waraji_a` | 911 | Onin no Ran |
| 38 | `itm_onr_waraji_b` | 912 | Onin no Ran |
| 39 | `itm_onr_kyahan` | 913 | Onin no Ran |
| 40 | `itm_onr_kegutsu` | 914 | Onin no Ran |
| 41 | `itm_onr_shino_suneate` | 915 | Onin no Ran |
| 42 | `itm_onr_shino_suneate_b` | 916 | Onin no Ran |
| 43 | `itm_onr_shino_suneate_c` | 917 | Onin no Ran |
| 44 | `itm_onr_shino_suneate_d` | 918 | Onin no Ran |
| 45 | `itm_gk_tachi_1` | 919 | 下克上 (Gekokujo) |
| 46 | `itm_gk_tachi_2` | 920 | 下克上 (Gekokujo) |
| 47 | `itm_gk_tachi_3` | 921 | 下克上 (Gekokujo) |
| 48 | `itm_gk_tachi_4` | 922 | 下克上 (Gekokujo) |
| 49 | `itm_gk_tachi_5` | 923 | 下克上 (Gekokujo) |
| 50 | `itm_gk_nodachi_1` | 924 | 下克上 (Gekokujo) |
| 51 | `itm_gk_nodachi_2` | 925 | 下克上 (Gekokujo) |
| 52 | `itm_gk_naginata_1` | 926 | 下克上 (Gekokujo) |
| 53 | `itm_gk_naginata_2` | 927 | 下克上 (Gekokujo) |
| 54 | `itm_gk_naginata_3` | 928 | 下克上 (Gekokujo) |
| 55 | `itm_gk_naginata_4` | 929 | 下克上 (Gekokujo) |
| 56 | `itm_gk_yari_bamboo_1` | 930 | 下克上 (Gekokujo) |
| 57 | `itm_gk_fukuro_yari_1` | 931 | 下克上 (Gekokujo) |
| 58 | `itm_gk_fukuro_yari_2` | 932 | 下克上 (Gekokujo) |
| 59 | `itm_gk_yumi_1` | 933 | 下克上 (Gekokujo) |
| 60 | `itm_gk_yumi_2` | 934 | 下克上 (Gekokujo) |
| 61 | `itm_gk_yumi_3` | 935 | 下克上 (Gekokujo) |
| 62 | `itm_gk_yumi_4` | 936 | 下克上 (Gekokujo) |
| 63 | `itm_gk_arrows_1` | 937 | 下克上 (Gekokujo) |
| 64 | `itm_gk_arrows_2` | 938 | 下克上 (Gekokujo) |
| 65 | `itm_gk_jingasa_1` | 939 | 下克上 (Gekokujo) |
| 66 | `itm_gk_jingasa_2` | 940 | 下克上 (Gekokujo) |
| 67 | `itm_gk_jingasa_3` | 941 | 下克上 (Gekokujo) |
| 68 | `itm_gk_sugegasa_1` | 942 | 下克上 (Gekokujo) |
| 69 | `itm_gk_kimono_1_1` | 943 | 下克上 (Gekokujo) |
| 70 | `itm_gk_kimono_1_2` | 944 | 下克上 (Gekokujo) |
| 71 | `itm_gk_kimono_1_3` | 945 | 下克上 (Gekokujo) |
| 72 | `itm_gk_kimono_2_1` | 946 | 下克上 (Gekokujo) |
| 73 | `itm_gk_kimono_2_2` | 947 | 下克上 (Gekokujo) |
| 74 | `itm_gk_kimono_2_3` | 948 | 下克上 (Gekokujo) |
| 75 | `itm_gk_kimono_2_monk` | 949 | 下克上 (Gekokujo) |
| 76 | `itm_gk_kimono_3_1` | 950 | 下克上 (Gekokujo) |
| 77 | `itm_gk_kimono_3_2` | 951 | 下克上 (Gekokujo) |
| 78 | `itm_gk_kimono_3_3` | 952 | 下克上 (Gekokujo) |

## 3. 全局 1008 件物品区间总览

| 区间段 | 下标范围 | 数量 | 构成与说明 |
|---|---|---|---|
| 底座原生/Dickplomacy 物品 | 0 ~ 874 | 875 | 原生战马、武器、防具、商品、占位符 (`itm_future_ranged05`) |
| S2 新增和风装备池 | 875 ~ 952 | 78 | Onin no Ran (44) + 下克上 (34) |
| Modmerger TPE 锦标赛套件 | 953 ~ 1006 | 54 | 锦标赛专用长袍、头盔、盾牌、武器 |
| 哨兵终点标记 | 1007 | 1 | `itm_items_end` (用于遍历终止判断) |
| **全量合计** | **0 ~ 1007** | **1008** | **编译总数** |