# -*- coding: utf-8 -*-
"""
P1/P2 兵种装备覆盖字典（2026-10-11）

来源：
- incoming/troop_review_k1k2k3.md（P1/P2章节）
- incoming/troop_review_k4k5k6k7.md（P1/P2章节）
- incoming/item_categories.md（288件新装备）

用法：合并到 d2026_troops.py 的 troop_equipment_overrides dict
     （modmerger 在编译时改写 troop index 7 装备列表，不碰红线 module_troops.py）

设计规则：
- P1 Native占位武器 → 日式新装备替换（D11零卡拉迪亚）
- P1 缺头盔 → 补充日式兜/阵笠
- P2 差异化：T4+长枪按势力分特色枪，弓兵换新弓
- 所有引用的 itm_ ID 已验证存在于 incoming_items.py
"""

p1p2_equipment_overrides = {
    # ========== P1: Native占位武器替换 ==========

    # P1-1: swadian_recruit（K1 T1新兵）- itm_stones → itm_szbiao（手里剑）
    # 依据：troop_review_k1k2k3.md P0-1，新兵投掷石头违和，手里剑合理
    "trp_swadian_recruit": ["itm_gk_yari_bamboo_1", "itm_szbiao", "itm_onr_coarse_kosode_a", "itm_onr_coarse_kosode_b", "itm_gk_sugegasa_1", "itm_onr_waraji_a", "itm_onr_waraji_b"],

    # P1-2: swadian_crossbowman（K1 T3甲贺投掷手）- 双Native武器 → 日式
    # 依据：P0-3，itm_throwing_daggers→itm_szbiao，itm_dagger→itm_duantidao
    "trp_swadian_crossbowman": ["itm_szbiao", "itm_szbiao", "itm_gk_tachi_1", "itm_duantidao", "itm_onr_kosode_e", "itm_onr_ori_eboshi", "itm_onr_waraji_b", "itm_onr_kyahan"],

    # P1-3: swadian_sharpshooter（K1 T4甲贺上忍）- itm_throwing_daggers → itm_szbiao
    # 依据：P2-9，甲贺众投掷武器日本化
    "trp_swadian_sharpshooter": ["itm_szbiao", "itm_szbiao", "itm_gk_tachi_3", "itm_gk_tachi_4", "itm_onr_hitatare", "itm_onr_tateage_eboshi", "itm_onr_kyahan", "itm_onr_shino_suneate"],

    # P1-4: vaegir_recruit（K2 T1新兵）- itm_hatchet → itm_duantidao（短刀）
    # 依据：P0-3，手斧违和，短刀合理
    "trp_vaegir_recruit": ["itm_gk_yari_bamboo_1", "itm_duantidao", "itm_onr_coarse_kosode_b", "itm_onr_coarse_kosode_c", "itm_gk_sugegasa_1", "itm_onr_waraji_a"],

    # P1-5: khergit_tribesman（K3 T1新兵）- itm_club → itm_dadao（大刀）
    # 依据：P0-3，木棒违和，大刀适合新兵
    "trp_khergit_tribesman": ["itm_gk_yari_bamboo_1", "itm_dadao", "itm_onr_coarse_kosode_a", "itm_gk_sugegasa_1", "itm_onr_waraji_a"],

    # P1-6: khergit_horse_archer（K3 T3铁棒僧兵）- 双Native钝器 → 日式重刀
    # 依据：P0-3，itm_spiked_club/itm_mace_3违和，换大刀/武士刀
    "trp_khergit_horse_archer": ["itm_dadao", "itm_wushidao", "itm_gk_tachi_1", "itm_gk_kimono_2_monk", "itm_onr_haramaki_dou_d", "itm_onr_samurai_eboshi", "itm_onr_shino_suneate_b"],

    # ========== P1: 缺头盔补充 ==========

    # P1-7: swadian_footman（K1 T3野伏）- 只有乌帽子，加兜
    # 依据：P1-4，eboshi→kabuto升级，保留一顶乌帽子做搭配
    "trp_swadian_footman": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_2", "itm_onr_haramaki_dou_c", "itm_onr_haramaki_dou_d", "itm_onr_samurai_eboshi", "itm_brown_samuraiheikui", "itm_onr_shino_suneate"],

    # P1-8: khergit_horseman（K3 T3突击武士）- 半首乌帽子→兜，补马
    # 依据：P1-4（缺正经头盔）+ P0-2（骑兵无马）
    "trp_khergit_horseman": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_2", "itm_onr_haramaki_dou_a", "itm_brown_samuraiheiyuankuia", "itm_onr_shino_suneate", "itm_onr_samurai_horse"],

    # P1-9: khergit_lancer（K3 T5先锋大师）- 补马
    # 依据：P0-2，T5骑兵无马
    "trp_khergit_lancer": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_3", "itm_onr_o_yoroi_b", "itm_onr_kasa_jikoro_kabuto_2", "itm_onr_shino_suneate_c", "itm_onr_samurai_horse"],

    # P1-10/11/12: 三势力传令兵加头盔
    # 依据：P1-6，传令兵无头盔，加阵笠
    "trp_swadian_messenger": ["itm_gk_tachi_1", "itm_onr_kosode_a", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],
    "trp_vaegir_messenger": ["itm_gk_tachi_1", "itm_onr_kosode_b", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],
    "trp_khergit_messenger": ["itm_gk_tachi_1", "itm_onr_kosode_d", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],

    # ========== P1: T5装备 enrich ==========

    # P1-13: swadian_man_at_arms（K1 T5老练武士）- 5件偏少，腹卷→具足
    # 依据：P1-5，T5排面不足，换 brown_samurai 甲
    "trp_swadian_man_at_arms": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_3", "itm_brown_samurai", "itm_onr_kasa_jikoro_kabuto_3", "itm_onr_shino_suneate_b"],

    # P1-14: vaegir_veteran（K2 T3雪国步兵）- 5件偏少，加一件甲
    # 依据：P1-5，可补新增 body armor，加 samurai_armor1c 做搭配
    "trp_vaegir_veteran": ["itm_gk_fukuro_yari_2", "itm_gk_tachi_2", "itm_onr_haramaki_dou_c", "itm_samurai_armor1c", "itm_onr_kasa_jikoro_kabuto", "itm_onr_shino_suneate"],

    # ========== P2: 长枪差异化（T4+按势力分特色枪） ==========

    # P2-1: K1 T4观音寺枪兵 - fukuro_yari_2 → 十文字枪
    # 依据：P2-7，各势力长枪兵都用 fukuro_yari_2，换特色枪做差异化
    "trp_swadian_infantry": ["itm_jumonji_yari1", "itm_gk_tachi_2", "itm_onr_haramaki_dou_a", "itm_onr_haramaki_dou_b", "itm_gk_jingasa_3", "itm_onr_kasa_jikoro_kabuto", "itm_onr_shino_suneate_b"],

    # P2-2: K1 T4长枪方阵大师 - fukuro_yari_2 → 十文字枪2
    "trp_swadian_sergeant": ["itm_jumonji_yari2", "itm_gk_tachi_3", "itm_onr_haramaki_dout_a", "itm_onr_haramaki_dout_b", "itm_onr_kasa_jikoro_kabuto_2", "itm_onr_shino_suneate_c"],

    # P2-3: K2 T4老练武士 - fukuro_yari_2 → 钩枪
    # 注：vaegir_guard 装备需查，暂按报告结构推断（报告未列详细，保守起见暂不改）
    # 已注释掉，待确认装备后再启用
    # "trp_vaegir_guard": ["itm_kagiyari1", ...],

    # ========== P2: 弓兵换新弓 ==========

    # P2-4: K1 T2弓足轻 - yumi_1 → mtgong
    # 依据：P2-8，弓兵升级新弓
    "trp_swadian_skirmisher": ["itm_mtgong", "itm_gk_arrows_1", "itm_gk_tachi_1", "itm_onr_kosode_c", "itm_onr_kosode_d", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],

    # P2-5: K2 T2弓兵 - yumi_1 → tgong
    "trp_vaegir_skirmisher": ["itm_tgong", "itm_gk_arrows_1", "itm_gk_tachi_1", "itm_onr_kosode_b", "itm_gk_jingasa_2", "itm_onr_kyahan", "itm_onr_waraji_b"],

    # P2-6: K3 T2弓足轻 - yumi_1 → ztgong
    "trp_khergit_skirmisher": ["itm_ztgong", "itm_gk_arrows_1", "itm_gk_tachi_1", "itm_onr_kosode_d", "itm_gk_jingasa_1", "itm_onr_kyahan", "itm_onr_waraji_b"],

    # P2-7: K2 T3熟练弓兵 - yumi_3 → yingong（高阶弓）
    "trp_vaegir_archer": ["itm_yingong", "itm_gk_arrows_1", "itm_gk_tachi_1", "itm_onr_kosode_e", "itm_gk_jingasa_3", "itm_onr_shino_suneate"],
}
