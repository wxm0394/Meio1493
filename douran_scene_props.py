# -*- coding: utf-8 -*-
# Kantou Douran 1.0 Scene Props Import (75 props)
from header_common import *
from header_scene_props import *
from header_operations import *
from header_triggers import *
from ID_sounds import *
from ID_particle_systems import *

douran_scene_props = [
("dou_morituti_t_small",0,"dou_morituti_t_small","bo_dou_morituti_t_small", []),
("dou_morituti_t_large",0,"dou_morituti_t_large","bo_dou_morituti_t_large", []),
("dou_morituti_k_small",0,"dou_morituti_k_small","bo_dou_morituti_k_small", []),
("dou_morituti_k_large",0,"dou_morituti_k_large","bo_dou_morituti_k_large", []),
("dou_morituti_s_small",0,"dou_morituti_s_small","bo_dou_morituti_s_small", []),
("dou_morituti_s_large",0,"dou_morituti_s_large","bo_dou_morituti_s_large", []),
("dou_ishigaki_t_small",0,"dou_ishigaki_t_small","bo_dou_ishigaki_t_small", []),
("dou_ishigaki_t_large",0,"dou_ishigaki_t_large","bo_dou_ishigaki_t_large", []),
("dou_ishigaki_k_small",0,"dou_ishigaki_k_small","bo_dou_ishigaki_k_small", []),
("dou_ishigaki_k_large",0,"dou_ishigaki_k_large","bo_dou_ishigaki_k_large", []),
("dou_ishigaki_s_small",0,"dou_ishigaki_s_small","bo_dou_ishigaki_s_small", []),
("dou_ishigaki_s_large",0,"dou_ishigaki_s_large","bo_dou_ishigaki_s_large", []),
("dou_kiwaku",0,"dou_kiwaku","bo_dou_kiwaku", []),
("dou_gate1",0,"dou_gate1","bo_dou_gate1", []),
("dou_gate1y",0,"dou_gate1y","bo_dou_gate1y", []),
("dou_saku_t",0,"dou_saku_t","bo_dou_saku_t", []),
("dou_saku_k",0,"dou_saku_k","bo_dou_saku_k", []),
("dou_saku_s",0,"dou_saku_s","bo_dou_saku_s", []),
("dou_hei",0,"dou_hei","bo_dou_hei", []),
("dou_hei_long",0,"dou_hei_long","bo_dou_hei_long", []),
("dou_hei_machi",0,"dou_hei_machi","bo_dou_hei_machi", []),
("dou_hei_machi_long",0,"dou_hei_machi_long","bo_dou_hei_machi_long", []),
("dou_gorintou",0,"dou_gorintou","bo_dou_gorintou", []),
("dou_mogari_long",0,"dou_mogari_long","bo_dou_mogari_long", []),
("dou_mogari",0,"dou_mogari","bo_dou_mogari", []),
("dou_shibagaki_long",0,"dou_shibagaki_long","bo_dou_shibagaki_long", []),
("dou_shibagaki",0,"dou_shibagaki","bo_dou_shibagaki", []),
("dou_hei2",0,"dou_hei2","bo_dou_hei", []),
("dou_taketaba",sokf_moveable|sokf_destructible,"dou_taketaba1m_setti","bo_dou_taketaba1m_setti", [
    #check_castle_door_use_trigger,
  
   (ti_on_init_scene_prop, [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 120),
    ]),
     
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (position_move_z, pos1, -90000),
        (prop_instance_set_position, ":instance_no", pos1),
      (try_end),
    ]),      
    
   (ti_on_scene_prop_hit,[
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),
        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
  ]),
("dou_kidatel1",sokf_moveable|sokf_destructible,"kidatel1_setti","bo_kidatel1_setti", [
    #check_castle_door_use_trigger,

   (ti_on_init_scene_prop,[
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 80),
    ]), 
    
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (position_move_z, pos1, -90000),
        (prop_instance_set_position, ":instance_no", pos1),
      (try_end),
    ]),  
   (ti_on_scene_prop_hit,[
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),
        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
  ]),
("dou_taketaba1m",sokf_moveable|sokf_destructible,"dou_taketaba1m","bo_dou_taketaba1m", [
   (ti_on_init_scene_prop,
    [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 80),
    ]),
     
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (assign, ":rotate_side", 86),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      
        (store_trigger_param_2, ":attacker_agent_no"),

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (try_begin),
          (ge, ":attacker_agent_no", 0),
          (agent_get_position, pos2, ":attacker_agent_no"),
          (try_begin),
            (position_is_behind_position, pos2, pos1),
            (val_mul, ":rotate_side", -1),
          (try_end),
        (try_end),
      
        (init_position, pos3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (position_move_y, pos3, -100),
        (else_try),
          (position_move_y, pos3, 100),
        (try_end),
      
        (position_move_x, pos3, -50),
        (position_transform_position_to_parent, pos4, pos1, pos3),
        (position_move_z, pos4, 100),
        (position_get_distance_to_ground_level, ":height_to_terrain", pos4),
        (val_sub, ":height_to_terrain", 100),
        (assign, ":z_difference", ":height_to_terrain"),
        #(assign, reg0, ":z_difference"),
        #(display_message, "@{!}z dif : {reg0}"),
        (val_div, ":z_difference", 3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (val_add, ":rotate_side", ":z_difference"),
        (else_try),
          (val_sub, ":rotate_side", ":z_difference"),
        (try_end),

        (position_rotate_x, pos1, ":rotate_side"),
        (prop_instance_animate_to_position, ":instance_no", pos1, 70), #animate to position 1 in 0.7 second
      (try_end),
	  
    ]),       
  
    (ti_on_scene_prop_hit,
    [
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),

      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
 ]),
("dou_taketaba2m",sokf_moveable|sokf_destructible,"dou_taketaba2m","bo_dou_taketaba2m", [
   (ti_on_init_scene_prop,
    [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 160),
    ]),
     
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (assign, ":rotate_side", 86),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      
        (store_trigger_param_2, ":attacker_agent_no"),

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (try_begin),
          (ge, ":attacker_agent_no", 0),
          (agent_get_position, pos2, ":attacker_agent_no"),
          (try_begin),
            (position_is_behind_position, pos2, pos1),
            (val_mul, ":rotate_side", -1),
          (try_end),
        (try_end),
      
        (init_position, pos3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (position_move_y, pos3, -100),
        (else_try),
          (position_move_y, pos3, 100),
        (try_end),
      
        (position_move_x, pos3, -50),
        (position_transform_position_to_parent, pos4, pos1, pos3),
        (position_move_z, pos4, 100),
        (position_get_distance_to_ground_level, ":height_to_terrain", pos4),
        (val_sub, ":height_to_terrain", 100),
        (assign, ":z_difference", ":height_to_terrain"),
        #(assign, reg0, ":z_difference"),
        #(display_message, "@{!}z dif : {reg0}"),
        (val_div, ":z_difference", 3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (val_add, ":rotate_side", ":z_difference"),
        (else_try),
          (val_sub, ":rotate_side", ":z_difference"),
        (try_end),

        (position_rotate_x, pos1, ":rotate_side"),
        (prop_instance_animate_to_position, ":instance_no", pos1, 70), #animate to position 1 in 0.7 second
      (try_end),
	  
    ]),       
  
    (ti_on_scene_prop_hit,
    [
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),

      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
 ]),
("dou_taketaba1mx5",sokf_moveable|sokf_destructible,"dou_taketaba1mx5","bo_dou_taketaba1mx5", [
   (ti_on_init_scene_prop,
    [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 400),
    ]),
     
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (assign, ":rotate_side", 86),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      
        (store_trigger_param_2, ":attacker_agent_no"),

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (try_begin),
          (ge, ":attacker_agent_no", 0),
          (agent_get_position, pos2, ":attacker_agent_no"),
          (try_begin),
            (position_is_behind_position, pos2, pos1),
            (val_mul, ":rotate_side", -1),
          (try_end),
        (try_end),
      
        (init_position, pos3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (position_move_y, pos3, -100),
        (else_try),
          (position_move_y, pos3, 100),
        (try_end),
      
        (position_move_x, pos3, -50),
        (position_transform_position_to_parent, pos4, pos1, pos3),
        (position_move_z, pos4, 100),
        (position_get_distance_to_ground_level, ":height_to_terrain", pos4),
        (val_sub, ":height_to_terrain", 100),
        (assign, ":z_difference", ":height_to_terrain"),
        #(assign, reg0, ":z_difference"),
        #(display_message, "@{!}z dif : {reg0}"),
        (val_div, ":z_difference", 3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (val_add, ":rotate_side", ":z_difference"),
        (else_try),
          (val_sub, ":rotate_side", ":z_difference"),
        (try_end),

        (position_rotate_x, pos1, ":rotate_side"),
        (prop_instance_animate_to_position, ":instance_no", pos1, 70), #animate to position 1 in 0.7 second
      (try_end),
	  
    ]),       
  
    (ti_on_scene_prop_hit,
    [
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),

      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
 ]),
("dou_taketaba_ushi",sokf_moveable|sokf_destructible,"dou_taketaba_ushi","bo_dou_taketaba_ushi", [
   (ti_on_init_scene_prop,
    [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 560),
    ]),
     
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (assign, ":rotate_side", 86),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      
        (store_trigger_param_2, ":attacker_agent_no"),

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (try_begin),
          (ge, ":attacker_agent_no", 0),
          (agent_get_position, pos2, ":attacker_agent_no"),
          (try_begin),
            (position_is_behind_position, pos2, pos1),
            (val_mul, ":rotate_side", -1),
          (try_end),
        (try_end),
      
        (init_position, pos3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (position_move_y, pos3, -100),
        (else_try),
          (position_move_y, pos3, 100),
        (try_end),
      
        (position_move_x, pos3, -50),
        (position_transform_position_to_parent, pos4, pos1, pos3),
        (position_move_z, pos4, 100),
        (position_get_distance_to_ground_level, ":height_to_terrain", pos4),
        (val_sub, ":height_to_terrain", 100),
        (assign, ":z_difference", ":height_to_terrain"),
        #(assign, reg0, ":z_difference"),
        #(display_message, "@{!}z dif : {reg0}"),
        (val_div, ":z_difference", 3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (val_add, ":rotate_side", ":z_difference"),
        (else_try),
          (val_sub, ":rotate_side", ":z_difference"),
        (try_end),

        (position_rotate_x, pos1, ":rotate_side"),
        (prop_instance_animate_to_position, ":instance_no", pos1, 70), #animate to position 1 in 0.7 second
      (try_end),
	  
    ]),       
  
    (ti_on_scene_prop_hit,
    [
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),

      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
 ]),
("dou_gate1m",sokf_moveable|sokf_destructible,"dou_gate1m","bo_dou_gate1m", [
   (ti_on_init_scene_prop,
    [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 1500),
    ]),
     
    (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (position_move_z, pos1, -90000, 0),
        (prop_instance_set_position, ":instance_no", pos1),
      (try_end),
    ]), 
  
    (ti_on_scene_prop_hit,
    [
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),

      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
 ]),
("dou_take_dstr",sokf_moveable|sokf_destructible,"dou_take_dstr","bo_dou_take_dstr", [
   (ti_on_init_scene_prop,
    [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 75),
    ]),
     
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (assign, ":rotate_side", 86),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      
        (store_trigger_param_2, ":attacker_agent_no"),

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (try_begin),
          (ge, ":attacker_agent_no", 0),
          (agent_get_position, pos2, ":attacker_agent_no"),
          (try_begin),
            (position_is_behind_position, pos2, pos1),
            (val_mul, ":rotate_side", -1),
          (try_end),
        (try_end),
      
        (init_position, pos3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (position_move_y, pos3, -100),
        (else_try),
          (position_move_y, pos3, 100),
        (try_end),
      
        (position_move_x, pos3, -50),
        (position_transform_position_to_parent, pos4, pos1, pos3),
        (position_move_z, pos4, 100),
        (position_get_distance_to_ground_level, ":height_to_terrain", pos4),
        (val_sub, ":height_to_terrain", 100),
        (assign, ":z_difference", ":height_to_terrain"),
        (val_div, ":z_difference", 3),

        (try_begin),
          (ge, ":rotate_side", 0),
          (val_add, ":rotate_side", ":z_difference"),
        (else_try),
          (val_sub, ":rotate_side", ":z_difference"),
        (try_end),

        (position_rotate_x, pos1, ":rotate_side"),
        (prop_instance_animate_to_position, ":instance_no", pos1, 210), #animate to position 1 in 2.1 second
      (try_end),
	  
    ]),       
  
    (ti_on_scene_prop_hit,
    [
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),

      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
 ]),
("dou_bridge1",0,"dou_bridge1","bo_dou_bridge1", []),
("dou_add_firepoint",0,"dou_add_firepoint","0", []),
("dou_ido",0,"dou_ido","bo_dou_ido", []),
("dou_sotoba",0,"dou_sotoba","bo_dou_sotoba", []),
("dou_tsubo",0,"dou_tsubo","bo_dou_tsubo", []),
("dou_shikki",0,"dou_shikki","bo_dou_shikki", []),
("dou_sakura",0,"dou_sakura","bo_dou_sakura", []),
("dou_takenoko",0,"dou_takenoko","0", []),
("dou_book_genkou",0,"dou_book_genkou","0", []),
("dou_book_sigiyama",0,"dou_book_sigiyama","0", []),
("dou_book_heiji",0,"dou_book_heiji","0", []),
("dou_book_ninpi",0,"dou_book_ninpi","0", []),
("dou_book_genji",0,"dou_book_genji","0", []),
("dou_book_nankyou",0,"dou_book_nankyou","0", []),
("dou_book_obusuma",0,"dou_book_obusuma","0", []),
("dou_book_chikujou",0,"dou_book_chikujou","0", []),
("dou_book_heihou",0,"dou_book_heihou","0", []),
("dou_book_kunizu",0,"dou_book_kunizu","0", []),
("dou_sansuiga",0,"dou_sansuiga","0", []),
("dou_daikon1",0,"dou_daikon1","0", []),
("dou_tawara1",0,"dou_tawara1","bo_dou_tawara1", []),
("dou_sake",0,"dou_hyoutan","0", []),
("dou_misoshiru",0,"dou_misoshiru","0", []),
("dou_nigirimeshi",0,"dou_nigirimeshi","0", []),
("dou_umeboshi",0,"dou_umeboshi","0", []),
("dou_miso",0,"dou_miso","bo_dou_miso", []),
("dou_wakame",0,"dou_wakame","0", []),
("dou_hoshiii",0,"dou_hoshiii","0", []),
("dou_mikan",0,"dou_mikan","0", []),
("dou_satou",0,"dou_satou","bo_dou_satou", []),
("dou_zaimoku1",0,"dou_zaimoku1","bo_dou_zaimoku1", []),
("dou_zaimoku2",0,"dou_zaimoku2","bo_dou_zaimoku2", []),
("dou_takezai1",0,"dou_takezai1","bo_dou_takezai1", []),
("dou_takezaiku1",0,"dou_takezaiku1","bo_dou_takezaiku1", []),
("dou_kinu",0,"dou_kinu","0", []),
("dou_suiren1",0,"dou_suiren1","0", []),
("dou_take_gohan",0,"dou_take_gohan","0", []),
("dou_saku_s_dstr",sokf_moveable|sokf_destructible,"dou_saku_s","bo_dou_saku_s", [
    #check_castle_door_use_trigger,

   (ti_on_init_scene_prop,
    [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 200),
    ]),
     
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (position_move_z, pos1, -90000),
        (prop_instance_set_position, ":instance_no", pos1),
      (try_end),
    ]),       
  
    (ti_on_scene_prop_hit,
    [
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),

      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
  ]),
("dou_hei2_dstr",sokf_moveable|sokf_destructible,"dou_hei2","bo_dou_hei", [
    #check_castle_door_use_trigger,

   (ti_on_init_scene_prop,
    [
      (store_trigger_param_1, ":instance_no"),
      (scene_prop_set_hit_points, ":instance_no", 1500),
    ]),
     
   (ti_on_scene_prop_destroy,
    [
      (play_sound, "snd_dummy_destroyed"),
      
      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (store_trigger_param_1, ":instance_no"),      

        (set_fixed_point_multiplier, 100),
        (prop_instance_get_position, pos1, ":instance_no"),

        (position_move_z, pos1, -90000),
        (prop_instance_set_position, ":instance_no", pos1),
      (try_end),
    ]),
  
    (ti_on_scene_prop_hit,
    [
      (store_trigger_param_1, ":instance_no"),       
      (store_trigger_param_2, ":damage"),
      
      (try_begin),
        (scene_prop_get_hit_points, ":hit_points", ":instance_no"),
        (val_sub, ":hit_points", ":damage"),
        (gt, ":hit_points", 0),
        (play_sound, "snd_dummy_hit"),
      (else_try),
        (neg|multiplayer_is_server),
        (play_sound, "snd_dummy_destroyed"),
      (try_end),

      (try_begin),
        (this_or_next|multiplayer_is_server),
		(neg|game_in_multiplayer_mode),

        (particle_system_burst, "psys_dummy_smoke", pos1, 3),
        (particle_system_burst, "psys_dummy_straw", pos1, 10),
      (try_end),      
    ]),
  ]),
  # Additional scene props for Kantou Douran scenes (41 props)
  ("bell_tent",sokf_type_barrier|sokf_type_ai_limiter,"bell_tent","bo_bell_tent", []),
  ("bell_tent_inventory",sokf_type_container,"bell_tent","bo_bell_tent", []),
  ("bell_tent_noinventory",0,"bell_tent","bo_bell_tent", []),
  ("gekokujo_interior_palace",0,"gekokujo_interior_palace","bo_gekokujo_interior_palace", []),
  ("gekokujo_bridge_24m",0,"gekokujo_bridge_24m","bo_gekokujo_bridge_24m", []),
  ("gekokujo_c1_barracks2",0,"gekokujo_c1_barracks2","bo_gekokujo_c1_barracks2", []),
  ("gekokujo_c1_gate1",0,"gekokujo_c1_gate1","bo_gekokujo_c1_gate1", []),
  ("gekokujo_c1_gate2",0,"gekokujo_c1_gate2","bo_gekokujo_c1_gate2", []),
  ("gekokujo_c1_gate3",0,"gekokujo_c1_gate3","bo_gekokujo_c1_gate3", []),
  ("gekokujo_c1_tower1",0,"gekokujo_c1_tower1","bo_gekokujo_c1_tower1", []),
  ("gekokujo_c1_tower2",0,"gekokujo_c1_tower2","bo_gekokujo_c1_tower2", []),
  ("gekokujo_c1_tower3",0,"gekokujo_c1_tower3","bo_gekokujo_c1_tower3", []),
  ("gekokujo_c1_wall_4m",0,"gekokujo_c1_wall_4m","bo_gekokujo_c1_wall_4m", []),
  ("gekokujo_c2_gatehouse_small",0,"gekokujo_c2_gatehouse_small","bo_gekokujo_c2_gatehouse_small", []),
  ("gekokujo_c2_tower_1",0,"gekokujo_c2_tower_1","bo_gekokujo_c2_tower_1", []),
  ("gekokujo_c2_wall_bare_16m",0,"gekokujo_c2_wall_bare_16m","bo_gekokujo_c2_wall_bare_16m", []),
  ("gekokujo_c4_gate1",0,"gekokujo_c4_gate1","bo_gekokujo_c4_gate1", []),
  ("gekokujo_c4_gate1_simple",0,"gekokujo_c4_gate1_simple","bo_gekokujo_c4_gate1_simple", []),
  ("gekokujo_c4_shortgate",0,"gekokujo_c4_shortgate","bo_gekokujo_c4_shortgate", []),
  ("gekokujo_c4_shortwall",0,"gekokujo_c4_shortwall","bo_gekokujo_c4_shortwall", []),
  ("gekokujo_c4_tower1",0,"gekokujo_c4_tower1","bo_gekokujo_c4_tower1", []),
  ("gekokujo_c4_tower1_fake",0,"gekokujo_c4_tower1_fake","bo_gekokujo_c4_tower1_fake", []),
  ("gekokujo_c4_tower3",0,"gekokujo_c4_tower3","bo_gekokujo_c4_tower3", []),
  ("gekokujo_c4_tower3_fake",0,"gekokujo_c4_tower3_fake","bo_gekokujo_c4_tower3_fake", []),
  ("gekokujo_t_mansion_1",0,"gekokujo_t_mansion_1","bo_gekokujo_t_mansion_1", []),
  ("gekokujo_t_mansion_3",0,"gekokujo_t_mansion_3","bo_gekokujo_t_mansion_3", []),
  ("gekokujo_t_shop_3",0,"gekokujo_t_shop_3","bo_gekokujo_t_shop_3", []),
  ("gekokujo_t_shop_4",0,"gekokujo_t_shop_4","bo_gekokujo_t_shop_4", []),
  ("gekokujo_t_shop_5",0,"gekokujo_t_shop_5","bo_gekokujo_t_shop_5", []),
  ("gekokujo_t_shop_6",0,"gekokujo_t_shop_6","bo_gekokujo_t_shop_6", []),
  ("gekokujo_t_storehouse_2",0,"gekokujo_t_storehouse_2","bo_gekokujo_t_storehouse_2", []),
  ("gekokujo_t_storehouse_3",0,"gekokujo_t_storehouse_3","bo_gekokujo_t_storehouse_3", []),
  ("gekokujo_t_tenement_1",0,"gekokujo_t_tenement_1","bo_gekokujo_t_tenement_1", []),
  ("gekokujo_t_tenement_2",0,"gekokujo_t_tenement_2","bo_gekokujo_t_tenement_2", []),
  ("gekokujo_v_house_1",0,"gekokujo_v_house_1","bo_gekokujo_v_house_1", []),
  ("gekokujo_v_house_2",0,"gekokujo_v_house_2","bo_gekokujo_v_house_2", []),
  ("gekokujo_v_house_3",0,"gekokujo_v_house_3","bo_gekokujo_v_house_3", []),
  ("gekokujo_v_house_4",0,"gekokujo_v_house_4","bo_gekokujo_v_house_4", []),
  ("gekokujo_v_mansion_1",0,"gekokujo_v_mansion_1","bo_gekokujo_v_mansion_1", []),
  ("gekokujo_v_storehouse_1",0,"gekokujo_v_storehouse_1","bo_gekokujo_v_storehouse_1", []),
  ("gekokujo_v_storehouse_2",0,"gekokujo_v_storehouse_2","bo_gekokujo_v_storehouse_2", []),

  # === GEKOKUJO KYOTO & CASTLE SCENE PROPS ===
  ("gekokujo_c1_courtyard1", 0, "gekokujo_c1_courtyard1", "bo_gekokujo_c1_courtyard1", []),
  ("gekokujo_c1_courtyard2", 0, "gekokujo_c1_courtyard2", "bo_gekokujo_c1_courtyard2", []),
  ("gekokujo_c1_wall_16m_plain", 0, "gekokujo_c1_wall_16m_plain", "bo_gekokujo_c1_wall_16m_plain", []),
  ("gekokujo_c1_wall_48m", 0, "gekokujo_c1_wall_48m", "bo_gekokujo_c1_wall_48m", []),
  ("gekokujo_c1_wall_corner", 0, "gekokujo_c1_wall_corner", "bo_gekokujo_c1_wall_corner", []),
  ("gekokujo_c1_gate4", 0, "gekokujo_c1_gate4", "bo_gekokujo_c1_gate4", []),
  ("gekokujo_c2_gate_large", 0, "gekokujo_c2_gate_large", "bo_gekokujo_c2_gate_large", []),
  ("gekokujo_c2_wall2_16m", 0, "gekokujo_c2_wall2_16m", "bo_gekokujo_c2_wall2_16m", []),
  ("gekokujo_c2_wall_bare_32m", 0, "gekokujo_c2_wall_bare_32m", "bo_gekokujo_c2_wall_bare_32m", []),
  ("gekokujo_c4_shortwall_corner", 0, "gekokujo_c4_shortwall_corner", "bo_gekokujo_c4_shortwall_corner", []),
  ("gekokujo_c4_shortwall_piece", 0, "gekokujo_c4_shortwall_piece", "bo_gekokujo_c4_shortwall_piece", []),
  ("gekokujo_c4_tower2", 0, "gekokujo_c4_tower2", "bo_gekokujo_c4_tower2", []),
  ("gekokujo_c4_tower2_fake", 0, "gekokujo_c4_tower2_fake", "bo_gekokujo_c4_tower2_fake", []),
  ("gekokujo_c4_wall", 0, "gekokujo_c4_wall", "bo_gekokujo_c4_wall", []),
  ("gekokujo_c4_wall_corner1", 0, "gekokujo_c4_wall_corner1", "bo_gekokujo_c4_wall_corner1", []),
  ("gekokujo_c4_wall_corner2", 0, "gekokujo_c4_wall_corner2", "bo_gekokujo_c4_wall_corner2", []),
  ("gekokujo_c5_keep1", 0, "gekokujo_c5_keep1", "bo_gekokujo_c5_keep1", []),
  ("gekokujo_c5_keep2", 0, "gekokujo_c5_keep2", "bo_gekokujo_c5_keep2", []),
  ("gekokujo_c5_keep3", 0, "gekokujo_c5_keep3", "bo_gekokujo_c5_keep3", []),
  ("gekokujo_c5_keep4", 0, "gekokujo_c5_keep4", "bo_gekokujo_c5_keep4", []),
  ("gekokujo_c5_keep5", 0, "gekokujo_c5_keep5", "bo_gekokujo_c5_keep5", []),
  ("gekokujo_c5_keep6", 0, "gekokujo_c5_keep6", "bo_gekokujo_c5_keep6", []),
]
