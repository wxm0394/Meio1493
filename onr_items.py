# -*- coding: utf-8 -*-
from header_items import *
from ID_factions import fac_kingdom_1, fac_kingdom_2, fac_kingdom_3, fac_kingdom_4, fac_kingdom_5, fac_kingdom_6

all_kingdoms = [fac_kingdom_1, fac_kingdom_2, fac_kingdom_3, fac_kingdom_4, fac_kingdom_5, fac_kingdom_6]

imodbits_cloth = imodbit_tattered | imodbit_ragged | imodbit_sturdy | imodbit_thick | imodbit_hardened
imodbits_armor = imodbit_rusty | imodbit_battered | imodbit_crude | imodbit_thick | imodbit_reinforced | imodbit_lordly
imodbits_polearm = imodbit_cracked | imodbit_bent | imodbit_balanced

# S2 小样试验：3件核心装备（大铠、乌帽子、薙刀）
onr_items = [
  # 1. 大铠 (O-Yoroi)
  ["onr_o_yoroi_a", "O-Yoroi", [("oyoroi_neutral_a", 0)], itp_type_body_armor | itp_covers_legs | itp_merchandise, 0, 12500, weight(28) | abundance(100) | body_armor(70) | leg_armor(60) | difficulty(12), imodbits_armor, [], all_kingdoms],

  # 2. 头盔/乌帽子 (Samurai Eboshi)
  ["onr_samurai_eboshi", "Samurai Eboshi", [("samurai_eboshi", 0)], itp_type_head_armor | itp_merchandise, 0, 180, weight(1) | abundance(100) | head_armor(15), imodbits_cloth, [], all_kingdoms],

  # 3. 长柄武器 (Naginata)
  ["gk_naginata_1", "Naginata", [("gekokujo_naginata_1", 0)], itp_type_polearm | itp_two_handed | itp_primary | itp_merchandise, itc_nodachi | itcf_carry_spear, 850, weight(3.5) | abundance(100) | difficulty(10) | spd_rtng(92) | weapon_length(165) | swing_damage(38, cut) | thrust_damage(20, pierce), imodbits_polearm, [], all_kingdoms],
]
