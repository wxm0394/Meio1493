# -*- coding: utf-8 -*-
from header_music import *

####################################################################################################################
#  Each track record contains the following fields:
#  1) Track id: used for referencing tracks.
#  2) Track file: filename of the track
#  3) Track flags. See header_music.py for a list of available flags
#  4) Continue Track flags: Shows in which situations or cultures the track can continue playing. See header_music.py for a list of available flags
####################################################################################################################

# WARNING: You MUST add mtf_module_track flag to the flags of the tracks located under module directory

tracks = [
  ("bogus", "cant_find_this.ogg", 0, 0),
  ("captured", "korogi_ambushed_1.mp3", mtf_module_track|mtf_persist_until_finished, 0),
  ("defeated_by_neutral", "kuusuke_night.mp3", mtf_module_track|mtf_persist_until_finished|mtf_sit_killed, 0),
  ("defeated_by_neutral_2", "koya_takashi_night.mp3", mtf_module_track|mtf_persist_until_finished|mtf_sit_killed, 0),
  ("defeated_by_neutral_3", "kuusuke_night.mp3", mtf_module_track|mtf_persist_until_finished|mtf_sit_killed, 0),
  ("empty_village", "koya_takashi_night.mp3", mtf_module_track|mtf_persist_until_finished, 0),
  ("encounter_hostile_nords", "hmix_ambushed.mp3", mtf_module_track|mtf_persist_until_finished|mtf_sit_encounter_hostile, 0),
  ("escape", "korogi_infiltration.mp3", mtf_module_track|mtf_persist_until_finished, 0),

  ("victorious_evil", "shw_battle_1.mp3", mtf_module_track|mtf_persist_until_finished, 0),
  ("victorious_neutral_1", "onr03.mp3", mtf_module_track|mtf_persist_until_finished|mtf_sit_victorious, 0),
  ("victorious_neutral_2", "shw_battle_2.mp3", mtf_module_track|mtf_persist_until_finished|mtf_sit_victorious, 0),
  ("victorious_neutral_3", "onr05.mp3", mtf_module_track|mtf_persist_until_finished|mtf_sit_victorious, 0),
  ("victorious_swadian", "shw_battle_3.mp3", mtf_module_track|mtf_persist_until_finished|mtf_culture_2|mtf_sit_victorious, 0),
  ("victorious_vaegir", "rathmor_battle_2.ogg", mtf_module_track|mtf_persist_until_finished|mtf_culture_2|mtf_sit_victorious, 0),
  ("victorious_vaegir_2", "rathmor_battle_3.ogg", mtf_module_track|mtf_persist_until_finished|mtf_culture_2|mtf_sit_victorious, 0),
    
  ("wedding", "onr09.mp3", mtf_module_track|mtf_persist_until_finished, 0),
  ("coronation", "kagurazaka_genjiro_menu.mp3", mtf_module_track|mtf_persist_until_finished, 0),

  # === 主界面菜单音乐 (Main Menu) ===
  ("gekokujo_menu", "kagurazaka_genjiro_menu.mp3", mtf_module_track|mtf_sit_main_title|mtf_start_immediately, 0),
  ("onr_menu", "onr09.mp3", mtf_module_track|mtf_sit_main_title, 0),

  # === 遭遇与伏击 (Ambushed) ===
  ("gekokujo_ambushed_1", "korogi_ambushed_1.mp3", mtf_module_track|mtf_sit_ambushed|mtf_sit_siege, mtf_sit_fight|mtf_sit_multiplayer_fight),
  ("gekokujo_ambushed_2", "korogi_ambushed_2.mp3", mtf_module_track|mtf_sit_ambushed|mtf_sit_siege, mtf_sit_fight|mtf_sit_multiplayer_fight),
  ("gekokujo_ambushed_3", "hmix_ambushed.mp3", mtf_module_track|mtf_sit_ambushed|mtf_sit_siege, mtf_sit_fight|mtf_sit_multiplayer_fight),
  ("gekokujo_ambushed_4", "rathmor_ishiyama_honganji.ogg", mtf_module_track|mtf_sit_ambushed|mtf_sit_siege, mtf_sit_fight|mtf_sit_multiplayer_fight),

  # === 强盗/小规模战斗 (Bandits) ===
  ("gekokujo_bandit_1", "khamukkamu_bandit_1.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_travel, 0),
  ("gekokujo_bandit_2", "khamukkamu_bandit_2.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_travel, 0),

  # === 攻城战 (Siege) ===
  ("gekokujo_siege_1", "khamukkamu_siege_1.mp3", mtf_module_track|mtf_sit_siege, mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed),
  ("gekokujo_siege_2", "khamukkamu_siege_2.mp3", mtf_module_track|mtf_sit_siege, mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed),
  ("gekokujo_siege_3", "khamukkamu_siege_3.mp3", mtf_module_track|mtf_sit_siege, mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed),
  ("gekokujo_siege_4", "shw_siege.mp3", mtf_module_track|mtf_sit_siege, mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed),

  # === 野战 (Field Battle) ===
  ("gekokujo_fight_1", "rathmor_battle_2.ogg", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed, 0),
  ("gekokujo_fight_2", "rathmor_battle_3.ogg", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed, 0),
  ("gekokujo_fight_3", "teohui_battle.ogg", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed, 0),
  ("gekokujo_fight_4", "shw_battle_1.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed, 0),
  ("gekokujo_fight_5", "shw_battle_2.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed, 0),
  ("gekokujo_fight_6", "shw_battle_3.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed, 0),
  ("gekokujo_fight_7", "hmix_battle.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed, 0),
  ("gekokujo_fight_tokugawa", "rathmor_tokugawa.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_multiplayer_fight|mtf_sit_ambushed|mtf_culture_6, 0),

  # ONR 战役战斗曲
  ("onr_battle_1", "onr03.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_encounter_hostile, mtf_sit_fight|mtf_sit_encounter_hostile),
  ("onr_battle_2", "onr05.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_encounter_hostile, mtf_sit_fight|mtf_sit_encounter_hostile),
  ("onr_battle_3", "onr06.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_encounter_hostile, mtf_sit_fight|mtf_sit_encounter_hostile),
  ("onr_battle_mix_1", "onr01.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_travel|mtf_sit_encounter_hostile, mtf_sit_fight|mtf_sit_travel|mtf_sit_encounter_hostile|mtf_sit_night),
  ("onr_battle_mix_2", "onr02.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_travel|mtf_sit_encounter_hostile, mtf_sit_fight|mtf_sit_travel|mtf_sit_encounter_hostile|mtf_sit_night),
  ("onr_battle_mix_3", "onr07.mp3", mtf_module_track|mtf_sit_fight|mtf_sit_travel|mtf_sit_encounter_hostile, mtf_sit_fight|mtf_sit_travel|mtf_sit_encounter_hostile|mtf_sit_night),

  # === 潜入 (Infiltration) ===
  ("gekokujo_infiltration_1", "korogi_infiltration.mp3", mtf_module_track|mtf_sit_town_infiltrate, 0),
  ("gekokujo_infiltration_2", "hmix_infiltration.mp3", mtf_module_track|mtf_sit_town_infiltrate, 0),

  # === 夜间大地图旅行 (Night Travel) ===
  ("gekokujo_night_1", "koya_takashi_night.mp3", mtf_module_track|mtf_sit_night, mtf_sit_town|mtf_sit_tavern|mtf_sit_travel),
  ("gekokujo_night_2", "kuusuke_night.mp3", mtf_module_track|mtf_sit_night, mtf_sit_town|mtf_sit_tavern|mtf_sit_travel),

  # === 白天大地图旅行 (Day Travel) ===
  ("gekokujo_travel_1", "rathmor_travel_1.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_town|mtf_sit_night|mtf_sit_tavern),
  ("gekokujo_travel_2", "rathmor_travel_2.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_town|mtf_sit_night|mtf_sit_tavern),
  ("gekokujo_travel_3", "rathmor_travel_3.mp3", mtf_module_track|mtf_sit_travel, mtf_sit_town|mtf_sit_night|mtf_sit_tavern),
  ("gekokujo_travel_4", "ilodolly_travel.mp3", mtf_module_track|mtf_sit_travel, mtf_sit_town|mtf_sit_night|mtf_sit_tavern),
  ("gekokujo_travel_5", "hmix_travel.mp3", mtf_module_track|mtf_sit_travel, mtf_sit_town|mtf_sit_night|mtf_sit_tavern),
  ("onr_travel_1", "onr04.mp3", mtf_module_track|mtf_sit_travel, mtf_sit_travel|mtf_sit_night),
  ("onr_travel_2", "onr08.mp3", mtf_module_track|mtf_sit_travel, mtf_sit_travel|mtf_sit_night),

  # === 城镇/城郭 (Towns & Castles) ===
  ("gekokujo_town_1", "khamukkamu_town_1.mp3", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_tavern|mtf_sit_night),
  ("gekokujo_town_2", "tam_town.mp3", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_tavern|mtf_sit_night),
  ("gekokujo_town_3", "ug_town.mp3", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_tavern|mtf_sit_night),
  ("gekokujo_town_4", "kuusuke_town.mp3", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_tavern|mtf_sit_night),
  ("gekokujo_town_5", "shw_town_1.mp3", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_tavern|mtf_sit_night),
  ("gekokujo_town_6", "shw_town_2.mp3", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_tavern|mtf_sit_night),
  ("gekokujo_town_7", "shw_town_3.mp3", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_tavern|mtf_sit_night),
  ("gekokujo_town_8", "hmix_town.mp3", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_tavern|mtf_sit_night),

  # === 比武场 (Arena / Dojo) ===
  ("gekokujo_arena", "alaki_arena.mp3", mtf_module_track|mtf_sit_arena, 0),

  # === 居酒屋/酒馆/宴会 (Taverns & Feasts) ===
  ("gekokujo_tavern_1", "moetic_justice_tavern.mp3", mtf_module_track|mtf_sit_tavern|mtf_sit_feast, 0),
  ("gekokujo_tavern_2", "rauyo_tsuyoshi_tavern_1.mp3", mtf_module_track|mtf_sit_tavern|mtf_sit_feast, 0),
  ("gekokujo_tavern_3", "rauyo_tsuyoshi_tavern_2.mp3", mtf_module_track|mtf_sit_tavern|mtf_sit_feast, 0),

  # === Kengeki Gaiden 2.0 和风音乐包 (22首) ===
  # 野战与攻城 (Field & Siege)
  ("kg_kodoshake", "kodoshake.ogg", mtf_module_track|mtf_sit_fight|mtf_sit_siege, mtf_sit_fight|mtf_sit_siege),
  ("kg_battleofshinobue", "battleofshinobue.ogg", mtf_module_track|mtf_sit_fight|mtf_sit_ambushed, mtf_sit_fight|mtf_sit_ambushed),
  ("kg_wingdrums", "wingdrums.ogg", mtf_module_track|mtf_sit_fight|mtf_sit_ambushed, mtf_sit_fight),
  ("kg_ambushed", "ambushed.ogg", mtf_module_track|mtf_sit_ambushed|mtf_sit_siege, mtf_sit_fight),

  # 比武试合与道场 (Arena & Dojo)
  ("kg_kendo", "kendo.ogg", mtf_module_track|mtf_sit_arena, 0),

  # 天守评定、大殿与宴会 (Castles, Great Halls & Feasts)
  ("kg_thegreathall", "thegreathall.ogg", mtf_module_track|mtf_sit_town|mtf_sit_feast, mtf_sit_town|mtf_sit_night),

  # 城镇、酒馆与民间乐 (Towns, Taverns & Folk)
  ("kg_japanesefolkmusic", "japanesefolkmusic.ogg", mtf_module_track|mtf_sit_town|mtf_sit_tavern, mtf_sit_town|mtf_sit_night),
  ("kg_momentsofhappiness", "momentsofhappiness.ogg", mtf_module_track|mtf_sit_town|mtf_sit_travel, mtf_sit_town|mtf_sit_travel),

  # 潜入与夜行 (Infiltration & Night)
  ("kg_silentintruder", "silentintruder.ogg", mtf_module_track|mtf_sit_town_infiltrate, 0),
  ("kg_himalayanechos", "himalayanechos.ogg", mtf_module_track|mtf_sit_night, mtf_sit_town|mtf_sit_travel),
  ("kg_wearywanderers", "wearywanderers.ogg", mtf_module_track|mtf_sit_night|mtf_sit_travel, mtf_sit_night|mtf_sit_travel),

  # 大地图行军与漫游 (Travel & Campaign)
  ("kg_mainroadtowar", "mainroadtowar.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_travel|mtf_sit_night),
  ("kg_thepilgrimage", "thepilgrimage.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_travel|mtf_sit_night),
  ("kg_reluctanthero", "reluctanthero.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_travel|mtf_sit_night),
  ("kg_maintheme", "maintheme.ogg", mtf_module_track|mtf_sit_main_title, 0),

  # 战斗结算与生死 (Victory, Defeat & Death)
  ("kg_triumph", "triumph.ogg", mtf_module_track|mtf_persist_until_finished|mtf_sit_victorious, 0),
  ("kg_gooddeath", "gooddeath.ogg", mtf_module_track|mtf_persist_until_finished|mtf_sit_killed, 0),
  ("kg_alosingbattle", "alosingbattle.ogg", mtf_module_track|mtf_persist_until_finished|mtf_sit_killed, 0),

  # 远征与外域行军 (Expedition)
  ("kg_huunhuurtu1", "huunhuurtuIrikchuduk.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_travel),
  ("kg_huunhuurtu2", "huunhuurtuekiattar.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_travel),
  ("kg_huunhuurtu3", "huunhuurtuprayer.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_travel),
  ("kg_tuvaninternationale", "tuvaninternationale.ogg", mtf_module_track|mtf_sit_travel, mtf_sit_travel),
]

# modmerger_start version=201 type=4
try:
    component_name = "music"
    var_set = { "tracks":tracks, }
    from modmerger import modmerge
    modmerge(var_set, component_name)
except:
    raise
# modmerger_end
