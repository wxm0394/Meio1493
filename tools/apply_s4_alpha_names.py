#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/apply_s4_alpha_names.py
阶段 1: 势力、人物与据点全套日本化脚本
"""

import re
import os
import sys

SOURCE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 1. 城镇 22 个
TOWN_NAMES = {
    "town_1": "Ichijodani",       # 一乘谷城 (朝仓)
    "town_2": "Tsuruga",          # 敦贺港 (朝仓)
    "town_3": "Moji",             # 门司城 (大内)
    "town_4": "Akutagawayama",    # 芥川山城 (细川)
    "town_5": "Yamaguchi",        # 周防山口馆 (大内)
    "town_6": "Kyoto_Gosho",      # 京都·室町第 (细川)
    "town_7": "Kannonji",         # 观音寺城 (六角)
    "town_8": "Hojozu",           # 越中放生津城 (越中公方)
    "town_9": "Toyama",           # 富山城 (越中公方)
    "town_10": "Wakayama",        # 和歌山城 (畠山)
    "town_11": "Masuyama",        # 增山城 (越中公方)
    "town_12": "Kanegasaki",      # 金崎城 (朝仓)
    "town_13": "Matsukura",       # 松仓城 (越中公方)
    "town_14": "Takaya",          # 河内高屋城 (畠山)
    "town_15": "Shimonoseki",     # 下关港 (大内)
    "town_16": "Minakuchi",       # 甲贺水口城 (六角)
    "town_17": "Iimoriyama",      # 饭盛山城 (畠山)
    "town_18": "Negoroji",        # 根来寺 (畠山)
    "town_19": "Konosumiyama",    # 但马此隅山城 (山名)
    "town_20": "Izushi",          # 出石城 (山名)
    "town_21": "Tottori",         # 因幡鸟取城 (山名)
    "town_22": "Yonago",          # 伯耆米子城 (山名)
}

# 2. 城堡 48 个
CASTLE_NAMES = {
    "castle_1": "Kurumazaki_Castle",   # 车折城
    "castle_2": "Negoro_Sanctuary",    # 根来山砦
    "castle_3": "Uozu_Castle",         # 鱼津城
    "castle_4": "Miyazaki_Castle",     # 宫崎城
    "castle_5": "Tsuruga_Fort",        # 敦贺砦
    "castle_6": "Nagahara_Castle",     # 永原城 (六角)
    "castle_7": "Kishiwada_Castle",    # 岸和田城
    "castle_8": "Tonami_Castle",       # 砺波城
    "castle_9": "Oita_Fort",           # 大分砦
    "castle_10": "Mikumano_Castle",    # 三隈野城
    "castle_11": "Fuchu_Castle",       # 越前府中城
    "castle_12": "Somayama_Castle",    # 杣山城
    "castle_13": "Azai_Castle",        # 浅井城 (六角)
    "castle_14": "Shizuki_Castle",     # 指月城
    "castle_15": "Kokura_Castle",      # 小仓城
    "castle_16": "Masuda_Castle",      # 益田城
    "castle_17": "Saika_Fort",         # 杂贺砦
    "castle_18": "Kurobe_Fort",        # 黑部砦
    "castle_19": "Oyashirazu_Gate",    # 亲不知关
    "castle_20": "Yodo_Castle",        # 淀城 (细川)
    "castle_21": "Hagi_Castle",        # 萩城
    "castle_22": "Yukawa_Castle",      # 汤川城
    "castle_23": "Seta_Castle",        # 濑田城 (六角)
    "castle_24": "Hachiman_Castle",    # 八幡山城 (六角)
    "castle_25": "Sasaki_Castle",      # 佐佐木城 (六角)
    "castle_26": "Koshimizu_Castle",   # 越水城 (细川)
    "castle_27": "Ibaraki_Castle",     # 茨木城 (细川)
    "castle_28": "Akamagaseki_Fort",   # 赤间关砦
    "castle_29": "Inuyama_Castle",     # 犬山城
    "castle_30": "Tanabe_Castle",      # 田边城
    "castle_31": "Moriyama_Castle",    # 守山城 (六角)
    "castle_32": "Kuniyoshi_Castle",   # 国吉城
    "castle_33": "Kawatana_Fort",      # 川棚砦
    "castle_34": "Kumagawa_Castle",    # 熊川城
    "castle_35": "Itami_Castle",       # 伊丹城 (细川)
    "castle_36": "Inuyama_Fort",       # 犬山砦
    "castle_37": "Moriyama_Fort",      # 森山砦
    "castle_38": "Shingu_Castle",      # 新宫城
    "castle_39": "Himi_Fort",          # 冰见砦
    "castle_40": "Kumano_Fort",        # 熊野砦
    "castle_41": "Takeda_Castle",      # 竹田城 (天空之城)
    "castle_42": "Yagi_Castle",        # 八木城
    "castle_43": "Iwai_Castle",        # 岩井城
    "castle_44": "Shikano_Castle",     # 鹿野城
    "castle_45": "Wakasa_Castle",      # 若樱城
    "castle_46": "Yabu_Fort",          # 养父砦
    "castle_47": "Kasumi_Fort",        # 香住砦
    "castle_48": "Daisen_Fort",        # 大山砦
}

# 3. 村庄 110 个 (以日式庄、村命名)
VILLAGE_BASES = [
    "Saga", "Uji", "Fushimi", "Yodo", "Nishioka", "Amagasaki", "Sakai", "Shoryuji",
    "Ibaraki", "Itami", "Sakamoto", "Otsu", "Kusatsu", "Katata", "Moriyama", "Omihachiman",
    "Hino", "Koka", "Shigaraki", "Zeze", "Mikuni", "Awara", "Kanazu", "Maruoka",
    "Fuchu", "Takefu", "Imadate", "Ikeda", "Ono", "Katsuyama", "Tsuruga_Mura", "Mihama",
    "Wakasa", "Obama", "Takahama", "Oi", "Hojozu_Mura", "Kosugi", "Daimon", "Shinminato",
    "Takaoka", "Fushiki", "Himi_Mura", "Tonami_Mura", "Fukumitsu", "Johana", "Inami", "Oyabe",
    "Toyama_Mura", "Mizuhashi", "Namerikawa", "Uozu_Mura", "Kurobe_Mura", "Nyuzen", "Asahi", "Tateyama",
    "Wakanoura", "Saika", "Kimiidera", "Kainan", "Shimotsu", "Arita", "Yuasa", "Hirogawa",
    "Yura", "Hidaka", "Gobo", "Inami_Kii", "Minabe", "Tanabe_Mura", "Shirahama", "Kamitonda",
    "Susami", "Kushimoto", "Koza", "Taiji", "Nachikatsuura", "Shingu_Mura", "Kozagawa", "Ryujin",
    "Yamaguchi_Mura", "Yuda", "Ogori", "Ajisu", "Hofu", "Mitajiri", "Tokuji", "Aio",
    "Shimonoseki_Mura", "Chofu", "Ozuki", "Toyoura", "Kawatana", "Nagato", "Senzaki", "Hagi_Mura",
    "Moji_Mura", "Kokura_Mura", "Tobata", "Yahata", "Wakamatsu", "Orio", "Kanda", "Yukuhashi",
    "Konosumi_Mura", "Toyooka", "Kinosaki", "Kasumi_Mura", "Hamasaka", "Shinonsen", "Izushi_Mura", "Yabu_Mura",
    "Asago", "Wadayama", "Santou", "Ikuno", "Tottori_Mura", "Iwami", "Chizu", "Wakasa_Mura"
]

def update_factions():
    p = os.path.join(SOURCE_DIR, "module_factions.py")
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()

    # cultures
    c = c.replace('("culture_1",  "{!}culture_1"', '("culture_1",  "Rokkaku"')
    c = c.replace('("culture_2",  "{!}culture_2"', '("culture_2",  "Ashikaga"')
    c = c.replace('("culture_3",  "{!}culture_3"', '("culture_3",  "Hatakeyama"')
    c = c.replace('("culture_4",  "{!}culture_4"', '("culture_4",  "Asakura"')
    c = c.replace('("culture_5",  "{!}culture_5"', '("culture_5",  "Ouchi"')
    c = c.replace('("culture_6",  "{!}culture_6"', '("culture_6",  "Yamana"')

    # kingdoms
    c = c.replace('"Kingdom of Swadia"', '"Rokkaku Clan"')
    c = c.replace('"Kingdom of Vaegirs"', '"Ashikaga Shogunate"')
    c = c.replace('"Khergit Khanate"', '"Hatakeyama Clan"')
    c = c.replace('"Kingdom of Nords"', '"Asakura Clan"')
    c = c.replace('"Kingdom of Rhodoks"', '"Ouchi Clan"')
    c = c.replace('"Sarranid Sultanate"', '"Yamana Clan"')

    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print("[PASS] module_factions.py updated.")

def update_strings():
    p = os.path.join(SOURCE_DIR, "module_strings.py")
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()

    # adjectives
    c = re.sub(r'\("kingdom_1_adjective",\s*"[^"]+"\)', '("kingdom_1_adjective",                     "Rokkaku")', c)
    c = re.sub(r'\("kingdom_2_adjective",\s*"[^"]+"\)', '("kingdom_2_adjective",                     "Ashikaga")', c)
    c = re.sub(r'\("kingdom_3_adjective",\s*"[^"]+"\)', '("kingdom_3_adjective",                     "Hatakeyama")', c)
    c = re.sub(r'\("kingdom_4_adjective",\s*"[^"]+"\)', '("kingdom_4_adjective",                     "Asakura")', c)
    c = re.sub(r'\("kingdom_5_adjective",\s*"[^"]+"\)', '("kingdom_5_adjective",                     "Ouchi")', c)
    c = re.sub(r'\("kingdom_6_adjective",\s*"[^"]+"\)', '("kingdom_6_adjective",                     "Yamana")', c)

    # titles: non-European titles
    c = re.sub(r'\("faction_title_male_1",\s*"[^"]+"\)', '("faction_title_male_1", "Lord {s0}")', c)
    c = re.sub(r'\("faction_title_male_2",\s*"[^"]+"\)', '("faction_title_male_2", "Lord {s0}")', c)
    c = re.sub(r'\("faction_title_male_3",\s*"[^"]+"\)', '("faction_title_male_3", "Lord {s0}")', c)
    c = re.sub(r'\("faction_title_male_4",\s*"[^"]+"\)', '("faction_title_male_4", "Lord {s0}")', c)
    c = re.sub(r'\("faction_title_male_5",\s*"[^"]+"\)', '("faction_title_male_5", "Lord {s0}")', c)
    c = re.sub(r'\("faction_title_male_6",\s*"[^"]+"\)', '("faction_title_male_6", "Lord {s0}")', c)

    c = re.sub(r'\("faction_title_female_1",\s*"[^"]+"\)', '("faction_title_female_1", "Lady {s0}")', c)
    c = re.sub(r'\("faction_title_female_2",\s*"[^"]+"\)', '("faction_title_female_2", "Lady {s0}")', c)
    c = re.sub(r'\("faction_title_female_3",\s*"[^"]+"\)', '("faction_title_female_3", "Lady {s0}")', c)
    c = re.sub(r'\("faction_title_female_4",\s*"[^"]+"\)', '("faction_title_female_4", "Lady {s0}")', c)
    c = re.sub(r'\("faction_title_female_5",\s*"[^"]+"\)', '("faction_title_female_5", "Lady {s0}")', c)
    c = re.sub(r'\("faction_title_female_6",\s*"[^"]+"\)', '("faction_title_female_6", "Lady {s0}")', c)

    c = re.sub(r'\("faction_leader_title_male_1",\s*"[^"]+"\)', '("faction_leader_title_male_1", "Daimyo {s0}")', c)
    c = re.sub(r'\("faction_leader_title_male_2",\s*"[^"]+"\)', '("faction_leader_title_male_2", "Shogun {s0}")', c)
    c = re.sub(r'\("faction_leader_title_male_3",\s*"[^"]+"\)', '("faction_leader_title_male_3", "Daimyo {s0}")', c)
    c = re.sub(r'\("faction_leader_title_male_4",\s*"[^"]+"\)', '("faction_leader_title_male_4", "Daimyo {s0}")', c)
    c = re.sub(r'\("faction_leader_title_male_5",\s*"[^"]+"\)', '("faction_leader_title_male_5", "Daimyo {s0}")', c)
    c = re.sub(r'\("faction_leader_title_male_6",\s*"[^"]+"\)', '("faction_leader_title_male_6", "Daimyo {s0}")', c)

    c = re.sub(r'\("faction_leader_title_female_1",\s*"[^"]+"\)', '("faction_leader_title_female_1", "Lady {s0}")', c)
    c = re.sub(r'\("faction_leader_title_female_2",\s*"[^"]+"\)', '("faction_leader_title_female_2", "Lady {s0}")', c)
    c = re.sub(r'\("faction_leader_title_female_3",\s*"[^"]+"\)', '("faction_leader_title_female_3", "Lady {s0}")', c)
    c = re.sub(r'\("faction_leader_title_female_4",\s*"[^"]+"\)', '("faction_leader_title_female_4", "Lady {s0}")', c)
    c = re.sub(r'\("faction_leader_title_female_5",\s*"[^"]+"\)', '("faction_leader_title_female_5", "Lady {s0}")', c)
    c = re.sub(r'\("faction_leader_title_female_6",\s*"[^"]+"\)', '("faction_leader_title_female_6", "Lady {s0}")', c)

    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print("[PASS] module_strings.py updated.")

def update_parties():
    p = os.path.join(SOURCE_DIR, "module_parties.py")
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()

    # towns
    for t_id, t_name in TOWN_NAMES.items():
        c = re.sub(r'\(\"' + t_id + r'\",\s*\"[^\"]+\"', '("' + t_id + '","' + t_name + '"', c)

    # castles
    for c_id, c_name in CASTLE_NAMES.items():
        c = re.sub(r'\(\"' + c_id + r'\",\s*\"[^\"]+\"', '("' + c_id + '","' + c_name + '"', c)

    # villages
    for i in range(1, 111):
        v_id = f"village_{i}"
        v_name = VILLAGE_BASES[i-1] + "_Mura" if not VILLAGE_BASES[i-1].endswith("_Mura") else VILLAGE_BASES[i-1]
        c = re.sub(r'\(\"' + v_id + r'\",\s*\"[^\"]+\"', '("' + v_id + '","' + v_name + '"', c)

    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print("[PASS] module_parties.py updated.")

if __name__ == "__main__":
    update_factions()
    update_strings()
    update_parties()
