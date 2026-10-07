# -*- coding: utf-8 -*-
"""
S2 第一批核心资产注入脚本
包含：
1. Onin no Ran 大铠、腹卷、龟甲腹当、直垂、小袖、乌帽子、笠錣兜、笼手 (带 onr_ 前缀)
2. 下克上 太刀、野太刀、薙刀、长枪/素枪/袋枪、和弓/箭、町人服、阵笠 (带 gk_ 前缀)
全部设置 itp_merchandise 保证商店刷出
"""

import sys, os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from header_items import *
from header_common import *
from module_items import (
    imodbits_none, imodbits_cloth, imodbits_armor, imodbits_plate,
    imodbits_polearm, imodbits_shield, imodbits_sword, imodbits_bow,
    imodbits_missile
)

s2_items = []

# =========================================================================
# 1. Onin no Ran: 大铠 (O-Yoroi, 10 套)
# =========================================================================
for i, suffix in enumerate(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']):
    body_val = 58 + (i % 5) * 2
    leg_val = 18 + (i % 3) * 2
    weight_val = 26 + (i % 4)
    price = 2800 + i * 200
    s2_items.append([
        "onr_o_yoroi_" + suffix,
        "O-Yoroi",
        [("oyoroi_neutral_" + suffix, 0)],
        itp_type_body_armor | itp_merchandise | itp_covers_legs,
        0,
        price,
        weight(weight_val) | body_armor(body_val) | leg_armor(leg_val) | difficulty(11),
        imodbits_armor
    ])

# =========================================================================
# 2. Onin no Ran: 腹卷与腹当 (Haramaki & Haraate)
# =========================================================================
for i, suffix in enumerate(['a', 'b', 'c', 'd']):
    s2_items.append([
        "onr_haramaki_dou_" + suffix,
        "Haramaki Armor",
        [("haramaki_dou_" + suffix, 0)],
        itp_type_body_armor | itp_merchandise | itp_covers_legs,
        0,
        950 + i * 80,
        weight(14) | body_armor(38 + i * 2) | leg_armor(12) | difficulty(8),
        imodbits_armor
    ])

s2_items.append([
    "onr_haramaki_douo",
    "O-Sode Haramaki Armor",
    [("haramaki_douo", 0)],
    itp_type_body_armor | itp_merchandise | itp_covers_legs,
    0,
    1450,
    weight(18) | body_armor(46) | leg_armor(14) | difficulty(9),
    imodbits_armor
])

for suffix in ['a', 'b']:
    s2_items.append([
        "onr_haramaki_dout_" + suffix,
        "Tsubo-Sode Haramaki Armor",
        [("haramaki_dout_" + suffix, 0)],
        itp_type_body_armor | itp_merchandise | itp_covers_legs,
        0,
        1250,
        weight(16) | body_armor(44) | leg_armor(13) | difficulty(9),
        imodbits_armor
    ])

s2_items.append([
    "onr_kikko_haraate_1",
    "Kikko-Haraate",
    [("kikko_armor1", 0)],
    itp_type_body_armor | itp_merchandise,
    0,
    380,
    weight(9) | body_armor(28) | leg_armor(6) | difficulty(6),
    imodbits_armor
])

s2_items.append([
    "onr_kikko_haraate_2",
    "Kikko-Haraate",
    [("kikko_armor2", 0)],
    itp_type_body_armor | itp_merchandise,
    0,
    420,
    weight(10) | body_armor(30) | leg_armor(8) | difficulty(6),
    imodbits_armor
])

# =========================================================================
# 3. Onin no Ran: 直垂与小袖 (Hitatare & Kosode)
# =========================================================================
s2_items.append([
    "onr_hitatare",
    "Hitatare Outfit",
    [("hitatare5", 0), ("hitatare4", 0), ("hitatare3", 0)],
    itp_type_body_armor | itp_merchandise | itp_civilian | itp_covers_legs,
    0,
    320,
    weight(3) | body_armor(12) | leg_armor(6),
    imodbits_cloth
])

for i, suffix in enumerate(['a', 'b', 'c', 'd', 'e', 'f']):
    s2_items.append([
        "onr_kosode_" + suffix,
        "Kosode",
        [("kosode_" + suffix, 0)],
        itp_type_body_armor | itp_merchandise | itp_civilian | itp_covers_legs,
        0,
        180 + i * 20,
        weight(2) | body_armor(10 + (i % 3) * 2) | leg_armor(4),
        imodbits_cloth
    ])

for suffix in ['a', 'b']:
    s2_items.append([
        "onr_coarse_kosode_" + suffix,
        "Coarse Kosode",
        [("coarse_kosode_" + suffix, 0)],
        itp_type_body_armor | itp_merchandise | itp_civilian | itp_covers_legs,
        0,
        90,
        weight(2) | body_armor(8) | leg_armor(2),
        imodbits_cloth
    ])

# =========================================================================
# 4. Onin no Ran: 乌帽子与笠錣兜 (Eboshi & Kabuto)
# =========================================================================
s2_items.append([
    "onr_samurai_eboshi",
    "Samurai Eboshi",
    [("samurai_eboshi", 0)],
    itp_type_head_armor | itp_merchandise | itp_civilian,
    0,
    140,
    weight(0.5) | head_armor(8),
    imodbits_cloth
])

s2_items.append([
    "onr_ori_eboshi",
    "Ori-Eboshi",
    [("ori_eboshi", 0)],
    itp_type_head_armor | itp_merchandise | itp_civilian,
    0,
    160,
    weight(0.5) | head_armor(8),
    imodbits_cloth
])

s2_items.append([
    "onr_tateage_eboshi",
    "Tateage-Eboshi",
    [("tateage_eboshi", 0)],
    itp_type_head_armor | itp_merchandise | itp_civilian,
    0,
    220,
    weight(0.5) | head_armor(6),
    imodbits_cloth
])

s2_items.append([
    "onr_tachi_eboshi",
    "Tachi-Eboshi",
    [("tachi_eboshi", 0)],
    itp_type_head_armor | itp_merchandise | itp_civilian,
    0,
    180,
    weight(0.5) | head_armor(6),
    imodbits_cloth
])

s2_items.append([
    "onr_happuri_eboshi",
    "Happuri Eboshi",
    [("happuri_eboshi", 0)],
    itp_type_head_armor | itp_merchandise,
    0,
    450,
    weight(1.5) | head_armor(24),
    imodbits_armor
])

for i in range(1, 7):
    idx_str = "" if i == 1 else ("_%d" % i)
    s2_items.append([
        "onr_kasa_jikoro_kabuto_" + str(i),
        "Kasa-Jikoro Kabuto",
        [("kasa_jikoro_kabuto" + idx_str, 0)],
        itp_type_head_armor | itp_merchandise,
        0,
        1100 + i * 80,
        weight(3.5) | head_armor(44 + (i % 3) * 2) | difficulty(8),
        imodbits_armor
    ])

# =========================================================================
# 5. Onin no Ran: 笼手 (Kote)
# =========================================================================
s2_items.append([
    "onr_kote_a",
    "Kote",
    [("kote_a", 0)],
    itp_type_hand_armor | itp_merchandise,
    0,
    240,
    weight(1.0) | body_armor(6),
    imodbits_armor
])

s2_items.append([
    "onr_kote_b",
    "Iron Kote",
    [("kote_b", 0)],
    itp_type_hand_armor | itp_merchandise,
    0,
    420,
    weight(1.5) | body_armor(8),
    imodbits_armor
])

# =========================================================================
# 6. 下克上: 太刀与野太刀 (Tachi & Nodachi)
# =========================================================================
s2_items.append([
    "gk_tachi_1",
    "Tachi",
    [("gekokujo_tachi_1", 0), ("gekokujo_tachi_1_scabbard", ixmesh_carry)],
    itp_type_two_handed_wpn | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_sword | itcf_carry_sword_back,
    650,
    weight(1.8) | difficulty(8) | spd_rtng(98) | weapon_length(104) | swing_damage(34, cut) | thrust_damage(23, pierce),
    imodbits_sword
])

s2_items.append([
    "gk_tachi_yamato",
    "Yamato Tachi",
    [("gekokujo_tachi_2", 0), ("gekokujo_tachi_2_scabbard", ixmesh_carry)],
    itp_type_two_handed_wpn | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_sword | itcf_carry_sword_back,
    880,
    weight(1.8) | difficulty(9) | spd_rtng(99) | weapon_length(106) | swing_damage(36, cut) | thrust_damage(24, pierce),
    imodbits_sword
])

s2_items.append([
    "gk_tachi_bizen",
    "Bizen Tachi",
    [("gekokujo_tachi_3", 0), ("gekokujo_tachi_3_scabbard", ixmesh_carry)],
    itp_type_two_handed_wpn | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_sword | itcf_carry_sword_back,
    1150,
    weight(1.7) | difficulty(10) | spd_rtng(100) | weapon_length(107) | swing_damage(37, cut) | thrust_damage(25, pierce),
    imodbits_sword
])

s2_items.append([
    "gk_nodachi_1",
    "Nodachi",
    [("gekokujo_nodachi_1", 0), ("gekokujo_nodachi_1_scabbard", ixmesh_carry)],
    itp_type_two_handed_wpn | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_sword | itcf_carry_sword_back,
    1400,
    weight(2.6) | difficulty(12) | spd_rtng(92) | weapon_length(132) | swing_damage(43, cut) | thrust_damage(20, pierce),
    imodbits_sword
])

# =========================================================================
# 7. 下克上: 薙刀 (Naginata)
# =========================================================================
s2_items.append([
    "gk_naginata_1",
    "Naginata",
    [("gekokujo_naginata_1", 0)],
    itp_type_polearm | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_polearm | itcf_carry_polearm,
    580,
    weight(2.4) | difficulty(9) | spd_rtng(94) | weapon_length(152) | swing_damage(38, cut) | thrust_damage(26, pierce),
    imodbits_polearm
])

s2_items.append([
    "gk_naginata_heavy",
    "Heavy Naginata",
    [("gekokujo_naginata_2", 0)],
    itp_type_polearm | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_polearm | itcf_carry_polearm,
    850,
    weight(2.8) | difficulty(11) | spd_rtng(92) | weapon_length(158) | swing_damage(42, cut) | thrust_damage(28, pierce),
    imodbits_polearm
])

# =========================================================================
# 8. 下克上: 枪与长枪 (Yari)
# =========================================================================
s2_items.append([
    "gk_yari_bamboo",
    "Bamboo Spear",
    [("gekokujo_yari_bamboo_1", 0)],
    itp_type_polearm | itp_merchandise,
    itcf_shoot_spear | itcf_carry_spear,
    90,
    weight(1.8) | difficulty(5) | spd_rtng(102) | weapon_length(175) | thrust_damage(24, pierce),
    imodbits_polearm
])

s2_items.append([
    "gk_su_yari",
    "Su-Yari",
    [("gekokujo_su_yari_1", 0)],
    itp_type_polearm | itp_merchandise,
    itcf_shoot_spear | itcf_carry_spear,
    340,
    weight(2.2) | difficulty(8) | spd_rtng(97) | weapon_length(215) | thrust_damage(32, pierce),
    imodbits_polearm
])

s2_items.append([
    "gk_fukuro_yari",
    "Fukuro-Yari Pike",
    [("gekokujo_fukuro_yari_1", 0)],
    itp_type_polearm | itp_two_handed | itp_merchandise,
    itcf_shoot_pike | itcf_carry_spear,
    520,
    weight(2.8) | difficulty(10) | spd_rtng(90) | weapon_length(260) | thrust_damage(36, pierce),
    imodbits_polearm
])

# =========================================================================
# 9. 下克上: 和弓与箭矢 (Yumi & Arrows)
# =========================================================================
s2_items.append([
    "gk_yumi_bamboo",
    "Bamboo Yumi",
    [("gekokujo_yumi_2", 0)],
    itp_type_bow | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_bow | itcf_carry_bow_back,
    220,
    weight(1.2) | difficulty(1) | spd_rtng(90) | shoot_speed(52) | thrust_damage(22, cut),
    imodbits_bow
])

s2_items.append([
    "gk_yumi_simple",
    "Simple Yumi",
    [("gekokujo_yumi_3", 0)],
    itp_type_bow | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_bow | itcf_carry_bow_back,
    460,
    weight(1.3) | difficulty(2) | spd_rtng(88) | shoot_speed(55) | thrust_damage(25, cut),
    imodbits_bow
])

s2_items.append([
    "gk_yumi_heavy",
    "Heavy Yumi",
    [("gekokujo_yumi_4", 0)],
    itp_type_bow | itp_two_handed | itp_primary | itp_merchandise,
    itcf_shoot_bow | itcf_carry_bow_back,
    890,
    weight(1.5) | difficulty(4) | spd_rtng(85) | shoot_speed(60) | thrust_damage(30, cut),
    imodbits_bow
])

s2_items.append([
    "gk_yumi_arrows",
    "Yumi Arrows",
    [("gekokujo_arrows_1", 0), ("gekokujo_quiver_1", ixmesh_carry)],
    itp_type_arrows | itp_merchandise,
    itcf_carry_quiver_back,
    180,
    weight(2.5) | thrust_damage(3, pierce) | max_ammo(32),
    imodbits_missile
])

# =========================================================================
# 10. 下克上: 町人服与日常和服 (Civilian Clothes)
# =========================================================================
s2_items.append([
    "gk_kimono_men_1",
    "Men's Kimono",
    [("gekokujo_kimono_1_1", 0)],
    itp_type_body_armor | itp_merchandise | itp_civilian | itp_covers_legs,
    0,
    150,
    weight(2) | body_armor(12) | leg_armor(4),
    imodbits_cloth
])

s2_items.append([
    "gk_kimono_field_1",
    "Field Clothes",
    [("gekokujo_kimono_2_1", 0)],
    itp_type_body_armor | itp_merchandise | itp_civilian | itp_covers_legs,
    0,
    95,
    weight(2) | body_armor(10) | leg_armor(2),
    imodbits_cloth
])

s2_items.append([
    "gk_kimono_monk",
    "Monk's Robe",
    [("gekokujo_kimono_2_monk", 0)],
    itp_type_body_armor | itp_merchandise | itp_civilian | itp_covers_legs,
    0,
    280,
    weight(3) | body_armor(16) | leg_armor(6),
    imodbits_cloth
])

s2_items.append([
    "gk_kimono_women_1",
    "Women's Clothes",
    [("gekokujo_kimono_3_1", 0)],
    itp_type_body_armor | itp_merchandise | itp_civilian | itp_covers_legs,
    0,
    190,
    weight(2) | body_armor(10) | leg_armor(4),
    imodbits_cloth
])

# =========================================================================
# 11. 下克上: 阵笠与菅笠 (Jingasa & Sugegasa)
# =========================================================================
s2_items.append([
    "gk_jingasa_black",
    "Black Jingasa",
    [("gekokujo_jingasa_1", 0)],
    itp_type_head_armor | itp_merchandise,
    0,
    260,
    weight(1.5) | head_armor(18),
    imodbits_armor
])

s2_items.append([
    "gk_jingasa_iron",
    "Iron Jingasa",
    [("gekokujo_jingasa_2", 0)],
    itp_type_head_armor | itp_merchandise,
    0,
    380,
    weight(2.0) | head_armor(24),
    imodbits_armor
])

s2_items.append([
    "gk_sugegasa",
    "Sugegasa",
    [("gekokujo_sugegasa_1", 0)],
    itp_type_head_armor | itp_merchandise | itp_civilian,
    0,
    60,
    weight(0.5) | head_armor(8),
    imodbits_cloth
])

print "Generated %d S2 items successfully." % len(s2_items)
