#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/update_troops_and_scripts.py
更新 module_troops.py (君主、领主、贵妇、觊觎者) 与 module_scripts.py (game_start 中的据点与细川分配)
"""

import os
import re

SOURCE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 君主配置
KINGS_DATA = {
    "kingdom_1_lord": ("Rokkaku Takayori", "Takayori", "fac_kingdom_1"),
    "kingdom_2_lord": ("Ashikaga Yoshiki", "Yoshiki", "fac_kingdom_2"),
    "kingdom_3_lord": ("Hatakeyama Hisanobu", "Hisanobu", "fac_kingdom_3"),
    "kingdom_4_lord": ("Asakura Sadakage", "Sadakage", "fac_kingdom_4"),
    "kingdom_5_lord": ("Ouchi Masahiro", "Masahiro", "fac_kingdom_5"),
    "kingdom_6_lord": ("Yamana Masatoyo", "Masatoyo", "fac_kingdom_6"),
}

PRETENDERS_DATA = {
    "kingdom_1_pretender": ("Rokkaku Jiro", "Jiro"),
    "kingdom_2_pretender": ("Ashikaga Yoshizumi", "Yoshizumi"),
    "kingdom_3_pretender": ("Hatakeyama Motonaga", "Motonaga"),
    "kingdom_4_pretender": ("Shiba Yoshihiro", "Yoshihiro"),
    "kingdom_5_pretender": ("Ouchi Shigehiro", "Shigehiro"),
    "kingdom_6_pretender": ("Yamana Toshitoyo", "Toshitoyo"),
}

# 领主配置表 (前缀 knight_K_N)
LORDS_DATA = {
    # Rokkaku (1..7, 15..20) & Hosokawa (8..14)
    "knight_1_1": ("Yamauchi Naritsuna", "Naritsuna", "fac_kingdom_1"),
    "knight_1_2": ("Gamo Sadahide", "Sadahide", "fac_kingdom_1"),
    "knight_1_3": ("Goto Takaharu", "Takaharu", "fac_kingdom_1"),
    "knight_1_4": ("Shindo Sadaharu", "Sadaharu", "fac_kingdom_1"),
    "knight_1_5": ("Tomo Naganobu", "Naganobu", "fac_kingdom_1"),
    "knight_1_6": ("Mochizuki Yoshimine", "Yoshimine", "fac_kingdom_1"),
    "knight_1_7": ("Mikumo Sadamochi", "Sadamochi", "fac_kingdom_1"),
    # Hosokawa Clan
    "knight_1_8": ("Kozai Motonaga", "Motonaga", "fac_kingdom_7"),
    "knight_1_9": ("Yakushiji Motoichi", "Motoichi", "fac_kingdom_7"),
    "knight_1_10": ("Miyoshi Yukinaga", "Yukinaga", "fac_kingdom_7"),
    "knight_1_11": ("Yasutomi Motoie", "Motoie", "fac_kingdom_7"),
    "knight_1_12": ("Hosokawa Masakata", "Masakata", "fac_kingdom_7"),
    "knight_1_13": ("Ashikaga Yoshizumi", "Yoshizumi", "fac_kingdom_7"),
    "knight_1_14": ("Ueno Naonaga", "Naonaga", "fac_kingdom_7"),
    # Rokkaku minor lords
    "knight_1_15": ("Aochi Shigetsuna", "Shigetsuna", "fac_kingdom_1"),
    "knight_1_16": ("Nagahara Shigeltaka", "Shigetaka", "fac_kingdom_1"),
    "knight_1_17": ("Shindo Kensho", "Kensho", "fac_kingdom_1"),
    "knight_1_18": ("Goto Katamori", "Katamori", "fac_kingdom_1"),
    "knight_1_19": ("Kutsuki Mototsuna", "Mototsuna", "fac_kingdom_1"),
    "knight_1_20": ("Komai Hidemasa", "Hidemasa", "fac_kingdom_1"),

    # Ashikaga (kingdom_2)
    "knight_2_1": ("Jinbo Nagakiyo", "Nagakiyo", "fac_kingdom_2"),
    "knight_2_2": ("Shiina Yoshitane", "Yoshitane", "fac_kingdom_2"),
    "knight_2_3": ("Ishiguro Mitsuyoshi", "Mitsuyoshi", "fac_kingdom_2"),
    "knight_2_4": ("Hosokawa Masaharu", "Masaharu", "fac_kingdom_2"),
    "knight_2_5": ("Awaya Motozane", "Motozane", "fac_kingdom_2"),
    "knight_2_6": ("Kurakawa Kiyofusa", "Kiyofusa", "fac_kingdom_2"),
    "knight_2_7": ("Sugihara Morishige", "Morishige", "fac_kingdom_2"),
    "knight_2_8": ("Terajima Takemori", "Takemori", "fac_kingdom_2"),
    "knight_2_9": ("Dohi Masashige", "Masashige", "fac_kingdom_2"),
    "knight_2_10": ("Inoue Tsunehide", "Tsunehide", "fac_kingdom_2"),
    "knight_2_11": ("Saito Nobutoshi", "Nobutoshi", "fac_kingdom_2"),
    "knight_2_12": ("Kojima Motoshige", "Motoshige", "fac_kingdom_2"),
    "knight_2_13": ("Kutsuwada Hizen", "Hizen", "fac_kingdom_2"),
    "knight_2_14": ("Iida Yoshihisa", "Yoshihisa", "fac_kingdom_2"),
    "knight_2_15": ("Tonin Shikibu", "Shikibu", "fac_kingdom_2"),
    "knight_2_16": ("Koushouji Rengo", "Rengo", "fac_kingdom_2"),
    "knight_2_17": ("Zuisenji Renjo", "Renjo", "fac_kingdom_2"),
    "knight_2_18": ("Hongo Sakenaga", "Sakenaga", "fac_kingdom_2"),
    "knight_2_19": ("Horie Kagetada", "Kagetada", "fac_kingdom_2"),
    "knight_2_20": ("Uozu Nagatane", "Nagatane", "fac_kingdom_2"),

    # Hatakeyama (kingdom_3)
    "knight_3_1": ("Yusa Naganao", "Naganao", "fac_kingdom_3"),
    "knight_3_2": ("Yukawa Naoharu", "Naoharu", "fac_kingdom_3"),
    "knight_3_3": ("Nobe Yoshimitsu", "Yoshimitsu", "fac_kingdom_3"),
    "knight_3_4": ("Negoroji Geni", "Geni", "fac_kingdom_3"),
    "knight_3_5": ("Suzuki Shigekatsu", "Shigekatsu", "fac_kingdom_3"),
    "knight_3_6": ("Okazaki Masashige", "Masashige", "fac_kingdom_3"),
    "knight_3_7": ("Shibayama Hideyoshi", "Hideyoshi", "fac_kingdom_3"),
    "knight_3_8": ("Jinbo Yoshimune", "Yoshimune", "fac_kingdom_3"),
    "knight_3_9": ("Sugibo Meisan", "Meisan", "fac_kingdom_3"),
    "knight_3_10": ("Matoba Genshiro", "Genshiro", "fac_kingdom_3"),
    "knight_3_11": ("Tsuda Kazunaga", "Kazunaga", "fac_kingdom_3"),
    "knight_3_12": ("Sakai Naomasa", "Naomasa", "fac_kingdom_3"),
    "knight_3_13": ("Tange Morikata", "Morikata", "fac_kingdom_3"),
    "knight_3_14": ("Yasumi Munefusa", "Munefusa", "fac_kingdom_3"),
    "knight_3_15": ("Kaneda Masanari", "Masanari", "fac_kingdom_3"),
    "knight_3_16": ("Honda Saburo", "Saburo", "fac_kingdom_3"),
    "knight_3_17": ("Kayafuri Ketsugu", "Ketsugu", "fac_kingdom_3"),
    "knight_3_18": ("Ibaraki Nagataka", "Nagataka", "fac_kingdom_3"),
    "knight_3_19": ("Hashirii Morihide", "Morihide", "fac_kingdom_3"),
    "knight_3_20": ("Takaya Shigetane", "Shigetane", "fac_kingdom_3"),

    # Asakura (kingdom_4)
    "knight_4_1": ("Asakura Norikage", "Norikage", "fac_kingdom_4"),
    "knight_4_2": ("Asakura Kagetoyo", "Kagetoyo", "fac_kingdom_4"),
    "knight_4_3": ("Maeba Kagesada", "Kagesada", "fac_kingdom_4"),
    "knight_4_4": ("Uozumi Kagefuyu", "Kagefuyu", "fac_kingdom_4"),
    "knight_4_5": ("Aoki Kageyasu", "Kageyasu", "fac_kingdom_4"),
    "knight_4_6": ("Yamazaki Yoshinobu", "Yoshinobu", "fac_kingdom_4"),
    "knight_4_7": ("Togano Kagemasa", "Kagemasa", "fac_kingdom_4"),
    "knight_4_8": ("Asakura Kagetomo", "Kagetomo", "fac_kingdom_4"),
    "knight_4_9": ("Asakura Kagemune", "Kagemune", "fac_kingdom_4"),
    "knight_4_10": ("Maeba Kagesumi", "Kagesumi", "fac_kingdom_4"),
    "knight_4_11": ("Uozumi Kagesada", "Kagesada", "fac_kingdom_4"),
    "knight_4_12": ("Inumaki Kagetoki", "Kagetoki", "fac_kingdom_4"),
    "knight_4_13": ("Kubota Kagemasa", "Kagemasa", "fac_kingdom_4"),
    "knight_4_14": ("Horie Kagekatsu", "Kagekatsu", "fac_kingdom_4"),
    "knight_4_15": ("Hosoroki Kagenobu", "Kagenobu", "fac_kingdom_4"),
    "knight_4_16": ("Fukuchi Nagayoshi", "Nagayoshi", "fac_kingdom_4"),
    "knight_4_17": ("Oda Tsunematsu", "Tsunematsu", "fac_kingdom_4"),
    "knight_4_18": ("Miki Kasetsugu", "Kasetsugu", "fac_kingdom_4"),
    "knight_4_19": ("Katsuyama Muneharu", "Muneharu", "fac_kingdom_4"),
    "knight_4_20": ("Tsuruga Saburo", "Saburo", "fac_kingdom_4"),

    # Ouchi (kingdom_5)
    "knight_5_1": ("Ouchi Yoshioki", "Yoshioki", "fac_kingdom_5"),
    "knight_5_2": ("Sue Takehiro", "Takehiro", "fac_kingdom_5"),
    "knight_5_3": ("Naito Hironori", "Hironori", "fac_kingdom_5"),
    "knight_5_4": ("Sugi Shigemasa", "Shigemasa", "fac_kingdom_5"),
    "knight_5_5": ("Toida Hirotane", "Hirotane", "fac_kingdom_5"),
    "knight_5_6": ("Shirai Fusatane", "Fusatane", "fac_kingdom_5"),
    "knight_5_7": ("Hironaka Takeyoshi", "Takeyoshi", "fac_kingdom_5"),
    "knight_5_8": ("Sue Okifusa", "Okifusa", "fac_kingdom_5"),
    "knight_5_9": ("Naito Okimori", "Okimori", "fac_kingdom_5"),
    "knight_5_10": ("Sugi Okiun", "Okiun", "fac_kingdom_5"),
    "knight_5_11": ("Hironaka Takakane", "Takakane", "fac_kingdom_5"),
    "knight_5_12": ("Toida Takamori", "Takamori", "fac_kingdom_5"),
    "knight_5_13": ("Migita Takakazu", "Takakazu", "fac_kingdom_5"),
    "knight_5_14": ("Kurokawa Akihisa", "Akihisa", "fac_kingdom_5"),
    "knight_5_15": ("Iida Yoshitake", "Yoshitake", "fac_kingdom_5"),
    "knight_5_16": ("Era Fusahide", "Fusahide", "fac_kingdom_5"),
    "knight_5_17": ("Kuwahara Fusanao", "Fusanao", "fac_kingdom_5"),
    "knight_5_18": ("Kutsuna Michiaki", "Michiaki", "fac_kingdom_5"),
    "knight_5_19": ("Niho Takeari", "Takeari", "fac_kingdom_5"),
    "knight_5_20": ("Reizei Taketoyo", "Taketoyo", "fac_kingdom_5"),

    # Yamana (kingdom_6)
    "knight_6_1": ("Yamana Munetoyo", "Munetoyo", "fac_kingdom_6"),
    "knight_6_2": ("Kakiya Tsugunari", "Tsugunari", "fac_kingdom_6"),
    "knight_6_3": ("Otagaki Mitsukage", "Mitsukage", "fac_kingdom_6"),
    "knight_6_4": ("Yagi Toyonobu", "Toyonobu", "fac_kingdom_6"),
    "knight_6_5": ("Shohara Hironori", "Hironori", "fac_kingdom_6"),
    "knight_6_6": ("Isobe Shigekiyo", "Shigekiyo", "fac_kingdom_6"),
    "knight_6_7": ("Nasa Nihonosuke", "Nihonosuke", "fac_kingdom_6"),
    "knight_6_8": ("Yamana Makototoyo", "Makototoyo", "fac_kingdom_6"),
    "knight_6_9": ("Kakiya Toyonobu", "Toyonobu", "fac_kingdom_6"),
    "knight_6_10": ("Otagaki Munetomi", "Munetomi", "fac_kingdom_6"),
    "knight_6_11": ("Yagi Muneyori", "Muneyori", "fac_kingdom_6"),
    "knight_6_12": ("Tagimi Tsunenobu", "Tsunenobu", "fac_kingdom_6"),
    "knight_6_13": ("Nakamura Harutsugu", "Harutsugu", "fac_kingdom_6"),
    "knight_6_14": ("Morishita Doyo", "Doyo", "fac_kingdom_6"),
    "knight_6_15": ("Kusakari Kasetsugu", "Kasetsugu", "fac_kingdom_6"),
    "knight_6_16": ("Fukushima Masanari", "Masanari", "fac_kingdom_6"),
    "knight_6_17": ("Kamei Hidetane", "Hidetane", "fac_kingdom_6"),
    "knight_6_18": ("Yamana Hiroyuki", "Hiroyuki", "fac_kingdom_6"),
    "knight_6_19": ("Takeda Takanobu", "Takanobu", "fac_kingdom_6"),
    "knight_6_20": ("Shikano Nagayoshi", "Nagayoshi", "fac_kingdom_6"),
}

JAPANESE_FEMALE_NAMES = [
    "Aya", "Chiyo", "Sen", "Yodo", "Oichi", "Matsu", "Nene", "Komahime", "Go", "Hatsuhime",
    "Tachibana", "Tokuhime", "Asahi", "Myorin", "Kaihime", "Ginchiyo", "Yuki", "Tsune", "Rin", "Kiri",
    "Kamehime", "Fuyu", "Tsuru", "Sena", "Ina", "Chacha", "Koe", "Shino", "Tae", "Yae",
    "Suzu", "Ume", "Kiku", "Momo", "Fuji", "Hana", "Saku", "Koto", "Kayo", "Mitsu",
    "Kiyo", "Tomi", "Hisa", "Chiyo_2", "Sada", "Taka", "Yasu", "Nami", "Shige", "Masa"
]

def update_troops():
    p = os.path.join(SOURCE_DIR, "module_troops.py")
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()

    # 1. 更新 6 位君主
    for k_id, (full_name, short_name, fac) in KINGS_DATA.items():
        pattern = r'\[\"' + k_id + r'\",\s*\"[^\"]+\",\s*\"[^\"]+\",'
        repl = f'["{k_id}",  "{full_name}",  "{short_name}",'
        c = re.sub(pattern, repl, c)

    # 2. 增加 kingdom_7_lord 细川政元 (插入在 kingdom_6_lord 之后)
    hosokawa_king_code = """
  ["kingdom_7_lord",  "Hosokawa Masamoto",  "Masamoto",  tf_hero, 0,reserved,  fac_kingdom_7,[itm_hunter, itm_onr_o_yoroi_g, itm_onr_kasa_jikoro_kabuto_5, itm_onr_kegutsu, itm_gk_tachi_5, itm_onr_shino_suneate_d], knight_attrib_5,wp(240),knight_skills_5|knows_trainer_6, japanese_man_face_samurai_1, japanese_man_face_samurai_2],
"""
    if '"kingdom_7_lord"' not in c:
        # 在 kingdom_6_lord 定义块后插入
        k6_pattern = r'(\[\"kingdom_6_lord\"[^\n]+\n(?:[^\n]+\n){1,3})'
        c = re.sub(k6_pattern, r'\1' + hosokawa_king_code, c)

    # 3. 更新觊觎者
    for p_id, (full_name, short_name) in PRETENDERS_DATA.items():
        pattern = r'\[\"' + p_id + r'\",\s*\"[^\"]+\",\s*\"[^\"]+\",'
        repl = f'["{p_id}",  "{full_name}",  "{short_name}",'
        c = re.sub(pattern, repl, c)

    # 4. 更新 120 位领主
    for l_id, (full_name, short_name, fac) in LORDS_DATA.items():
        # 替换名字与阵营
        pattern = r'\[\"' + l_id + r'\",\s*\"[^\"]+\",\s*\"[^\"]+\",\s*tf_hero,\s*0,\s*reserved,\s*fac_kingdom_[0-9]+,'
        repl = f'["{l_id}", "{full_name}", "{short_name}", tf_hero, 0, reserved, {fac},'
        c = re.sub(pattern, repl, c)

    # 5. 更新贵妇名
    lady_idx = 0
    def replace_lady(match):
        nonlocal lady_idx
        name = JAPANESE_FEMALE_NAMES[lady_idx % len(JAPANESE_FEMALE_NAMES)]
        lady_idx += 1
        return f'["{match.group(1)}", "Lady {name}", "{name}",'

    c = re.sub(r'\[\"(knight_1_1_wife|kingdom_[0-9]_lady_[0-9]+|knight_[0-9]+_lady_[0-9]+)\",\s*\"[^\"]+\",\s*\"[^\"]+\",', replace_lady, c)

    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print(f"[PASS] module_troops.py updated with {len(LORDS_DATA)} lords and {lady_idx} ladies.")

def update_scripts():
    p = os.path.join(SOURCE_DIR, "module_scripts.py")
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()

    # 1. 在 game_start 初始化细川君主 slot
    hosokawa_init = """
      # S4: Hosokawa Clan
      (faction_set_slot, "fac_kingdom_7",  slot_faction_culture, "fac_culture_1"),
      (faction_set_slot, "fac_kingdom_7",  slot_faction_leader, "trp_kingdom_7_lord"),
      (troop_set_slot, "trp_kingdom_7_lord", slot_troop_renown, 1200),
"""
    c = c.replace('      # S4: Hosokawa Clan\n      (faction_set_slot, "fac_kingdom_7",  slot_faction_culture, "fac_culture_1"),', hosokawa_init)

    # 2. 将 town_4 (芥川山城) 与 town_6 (京都室町第) 分配给细川家
    c = c.replace('(call_script, "script_give_center_to_faction_aux", "p_town_4", "fac_kingdom_1"),',
                  '(call_script, "script_give_center_to_faction_aux", "p_town_4", "fac_kingdom_7"),')
    c = c.replace('(call_script, "script_give_center_to_faction_aux", "p_town_6", "fac_kingdom_1"),',
                  '(call_script, "script_give_center_to_faction_aux", "p_town_6", "fac_kingdom_7"),')

    # 3. 将 4 座城堡分配给细川家 (p_castle_20, 26, 27, 35)
    c = c.replace('(call_script, "script_give_center_to_faction_aux", "p_castle_20", "fac_kingdom_1"),',
                  '(call_script, "script_give_center_to_faction_aux", "p_castle_20", "fac_kingdom_7"),')
    c = c.replace('(call_script, "script_give_center_to_faction_aux", "p_castle_26", "fac_kingdom_1"),',
                  '(call_script, "script_give_center_to_faction_aux", "p_castle_26", "fac_kingdom_7"),')
    c = c.replace('(call_script, "script_give_center_to_faction_aux", "p_castle_27", "fac_kingdom_1"),',
                  '(call_script, "script_give_center_to_faction_aux", "p_castle_27", "fac_kingdom_7"),')
    c = c.replace('(call_script, "script_give_center_to_faction_aux", "p_castle_35", "fac_kingdom_1"),',
                  '(call_script, "script_give_center_to_faction_aux", "p_castle_35", "fac_kingdom_7"),')

    # 4. 给细川君主分配初始城镇与 home slot
    c = c.replace('(call_script, "script_give_center_to_lord", "p_town_6",  "trp_kingdom_1_lord", 0),# Praven - King Harlaus',
                  '(call_script, "script_give_center_to_lord", "p_town_6",  "trp_kingdom_7_lord", 0),# Kyoto - Hosokawa Masamoto\n      (call_script, "script_give_center_to_lord", "p_town_7",  "trp_kingdom_1_lord", 0),# Kannonji - Rokkaku Takayori')
    # 调整 town_7 原先给 knight_1_2
    c = c.replace('(call_script, "script_give_center_to_lord", "p_town_7",  "trp_knight_1_2", 0),#Uxkhal - Count Delinard',
                  '#(call_script, "script_give_center_to_lord", "p_town_7",  "trp_knight_1_2", 0),')

    # 5. 设置细川君主的 home slot
    home_slot_patch = """\t  (troop_set_slot, "trp_kingdom_7_lord", slot_troop_home, "p_town_6"),#Hosokawa Masamoto to Kyoto\n\t  (troop_set_slot, "trp_kingdom_1_lord", slot_troop_home, "p_town_7"),#Rokkaku to Kannonji\n"""
    if 'trp_kingdom_7_lord' not in c:
        c = c.replace('\t  (troop_set_slot, "trp_kingdom_1_lord", slot_troop_home, "p_town_6"),#King Harlaus to Praven', home_slot_patch)

    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print("[PASS] module_scripts.py updated with Hosokawa centers and slots.")

if __name__ == "__main__":
    update_troops()
    update_scripts()
