# S2 Item Index Verification Report (`s2_item_index`)

> **Total items**: 1008 (indices `0–1007`)

## 1. Insertion Point & Neighbors

- **78 new items range**: `875–952` (78 items)
- **Placement**: Between base items and ModMerger-appended TPE tournament items
- **Previous item**: `874` (`itm_future_ranged05`)
- **Next item**: `953` (`itm_red_tpe_tunic`)
- **Shifted items**: 55 (`953–1007`: 54 `tpe_*` items + `itm_items_end`)

### Why `875–952` vs Total `1008`?
1. `875–952` is the 78 new items (`952 - 875 + 1 = 78`).
2. Base items occupy `0–874` (875 items).
3. `module_items.py` injects 78 items (`875–952`).
4. ModMerger then appends 54 TPE items (`953–1006`).
5. Sentinel `itm_items_end` sits at `1007`, so total = `1008`.

## 2. Full Index List (78 Imported Items)

| # | Item ID (`ID_items.py`) | Index | Source |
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
| 45 | `itm_gk_tachi_1` | 919 | Gekokujo |
| 46 | `itm_gk_tachi_2` | 920 | Gekokujo |
| 47 | `itm_gk_tachi_3` | 921 | Gekokujo |
| 48 | `itm_gk_tachi_4` | 922 | Gekokujo |
| 49 | `itm_gk_tachi_5` | 923 | Gekokujo |
| 50 | `itm_gk_nodachi_1` | 924 | Gekokujo |
| 51 | `itm_gk_nodachi_2` | 925 | Gekokujo |
| 52 | `itm_gk_naginata_1` | 926 | Gekokujo |
| 53 | `itm_gk_naginata_2` | 927 | Gekokujo |
| 54 | `itm_gk_naginata_3` | 928 | Gekokujo |
| 55 | `itm_gk_naginata_4` | 929 | Gekokujo |
| 56 | `itm_gk_yari_bamboo_1` | 930 | Gekokujo |
| 57 | `itm_gk_fukuro_yari_1` | 931 | Gekokujo |
| 58 | `itm_gk_fukuro_yari_2` | 932 | Gekokujo |
| 59 | `itm_gk_yumi_1` | 933 | Gekokujo |
| 60 | `itm_gk_yumi_2` | 934 | Gekokujo |
| 61 | `itm_gk_yumi_3` | 935 | Gekokujo |
| 62 | `itm_gk_yumi_4` | 936 | Gekokujo |
| 63 | `itm_gk_arrows_1` | 937 | Gekokujo |
| 64 | `itm_gk_arrows_2` | 938 | Gekokujo |
| 65 | `itm_gk_jingasa_1` | 939 | Gekokujo |
| 66 | `itm_gk_jingasa_2` | 940 | Gekokujo |
| 67 | `itm_gk_jingasa_3` | 941 | Gekokujo |
| 68 | `itm_gk_sugegasa_1` | 942 | Gekokujo |
| 69 | `itm_gk_kimono_1_1` | 943 | Gekokujo |
| 70 | `itm_gk_kimono_1_2` | 944 | Gekokujo |
| 71 | `itm_gk_kimono_1_3` | 945 | Gekokujo |
| 72 | `itm_gk_kimono_2_1` | 946 | Gekokujo |
| 73 | `itm_gk_kimono_2_2` | 947 | Gekokujo |
| 74 | `itm_gk_kimono_2_3` | 948 | Gekokujo |
| 75 | `itm_gk_kimono_2_monk` | 949 | Gekokujo |
| 76 | `itm_gk_kimono_3_1` | 950 | Gekokujo |
| 77 | `itm_gk_kimono_3_2` | 951 | Gekokujo |
| 78 | `itm_gk_kimono_3_3` | 952 | Gekokujo |

## 3. Global 1008-Item Range Summary

| Segment | Index Range | Count | Description |
|---|---|---|---|
| Base / Dickplomacy items | 0 ~ 874 | 875 | Base horses, weapons, armor, goods, placeholder |
| S2 Japanese equipment pool | 875 ~ 952 | 78 | Onin no Ran (44) + Gekokujo (34) |
| ModMerger TPE tournament kit | 953 ~ 1006 | 54 | Tournament tunics, helms, shields, weapons |
| Sentinel end marker | 1007 | 1 | `itm_items_end` (loop terminator) |
| **Total** | **0 ~ 1007** | **1008** | **Compiled total** |