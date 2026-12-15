# -*- coding: utf-8 -*-
# ==============================================================================
# Meio1493: ONR Tier 3 战略大地图和风据点与部队图标 (共 15 项)
# 包含：
# - 7 项 据点/桥梁/阵屋图标 (`onr_map_icons.brf`)
# - 8 项 大地图武士/足轻/浪人部队小人图标 (`onr_map_icon_units.brf`，已重命名为 `onr_icon_*` 避免覆盖原版)
# ==============================================================================
from header_map_icons import *
from header_common import *
from ID_sounds import *

avatar_scale = 0.15
banner_scale = 0.3

onr_map_icons = [
  # --- 1. 战略大地图和风据点、寺院、幕府阵屋与桥梁图标 (7 项) ---
  ("onr_city_toshi", mcn_no_shadow, "Toshi", 0.9, 0),
  ("onr_castle", mcn_no_shadow, "Castle", 0.9, 0),
  ("onr_monastery", mcn_no_shadow, "Monastery", 0.9, 0),
  ("onr_village", mcn_no_shadow, "icon_village", 0.45, 0),
  ("onr_village_old", mcn_no_shadow, "Village_old", 0.45, 0),
  ("onr_camp_akunoya", mcn_no_shadow, "icon_camp", 0.3, 0),
  ("onr_bridge", mcn_no_shadow, "icon_bridge", 1.2, 0),
  ("na_shangjia", mcn_no_shadow, "shangjia", 0.45, 0), # 信长野望-商业町市
  ("na_renzheding", mcn_no_shadow, "renzheding", 0.45, 0), # 信长野望-忍者里
  ("na_cunzi", mcn_no_shadow, "cunzi", 0.45, 0), # 信长野望-农庄村
  ("na_yucun", mcn_no_shadow, "yucun", 0.45, 0), # 信长野望-渔村
  ("na_zhangmu", mcn_no_shadow, "zhangmu", 0.45, 0), # 信长野望-木障关卡
  ("jp_town_1", mcn_no_shadow, "map_jtown1", 0.35, 0), # 日本城市OSP町市

  # --- 2. 战略大地图和风武士/足轻/浪人行军小人图标 (8 项) ---
  ("onr_unit_horseman_a", 0, "onr_icon_horseman_a", avatar_scale, snd_gallop, 0.15, 0.173, 0),
  ("onr_unit_horseman_b", 0, "onr_icon_horseman_b", avatar_scale, snd_gallop, 0.15, 0.173, 0),
  ("onr_unit_samurai_a", 0, "onr_icon_samurai_a", avatar_scale, snd_footstep_grass, 0.15, 0.173, 0),
  ("onr_unit_samurai_b", 0, "onr_icon_samurai_b", avatar_scale, snd_footstep_grass, 0.15, 0.173, 0),
  ("onr_unit_bandit", 0, "onr_icon_bandit", avatar_scale, snd_footstep_grass, 0.15, 0.173, 0),
  ("onr_unit_peasant", 0, "onr_icon_peasant", avatar_scale, snd_footstep_grass, 0.15, 0.173, 0),
  ("onr_unit_woman", 0, "onr_icon_woman", avatar_scale, snd_footstep_grass, 0.15, 0.173, 0),
  ("onr_unit_player", 0, "onr_icon_player", avatar_scale, snd_footstep_grass, 0.15, 0.173, 0),
]
