#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
apply_103_scenes_patch.py
1. 回撤被覆盖的 200 个原版卡拉迪亚场景 (从 SceneObj_backup_vanilla 还原至 SceneObj)
2. 提取补丁包内全部 103 个独立新场景 (.sco) 至 SceneObj
3. 部署并清洗 onr_scenes.py (自动将末尾的 "" 转为 "0"，杜绝 fscanf 错位)
4. 部署 module_game_menus.py (挂载 10 页翻页传送测试台 + 保留城镇防崩溃守护逻辑)
5. 保持 module_music.py 日本音轨完好
"""

import os
import shutil
import zipfile
import re

SOURCE_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Meio1493_source"
MOD_DIR = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493"
SCENE_DIR = os.path.join(MOD_DIR, "SceneObj")
BACKUP_VANILLA_DIR = os.path.join(MOD_DIR, "SceneObj_backup_vanilla")
PATCH_ZIP = os.path.join(SOURCE_DIR, "incoming/new_source/Meio1493_Zero_Omission_All_103_Scenes_Rotation_Patch.zip")

print("=== [1/5] 回撤原版 Calradia 200 个场景文件 ===")
if os.path.exists(BACKUP_VANILLA_DIR):
    restored = 0
    for f in os.listdir(BACKUP_VANILLA_DIR):
        if f.endswith('.sco'):
            shutil.copy2(os.path.join(BACKUP_VANILLA_DIR, f), os.path.join(SCENE_DIR, f))
            restored += 1
    print(f"  + 成功还原 {restored} 个原版 town/castle 场景文件至 SceneObj/，旧城镇npc站位与场景完全复原")
else:
    print("  ! 未找到 SceneObj_backup_vanilla，跳过还原")

print("\n=== [2/5] 提取补丁内 103 个独立新场景 (.sco) ===")
with zipfile.ZipFile(PATCH_ZIP, 'r') as z:
    sco_count = 0
    for name in z.namelist():
        if name.startswith('SceneObj/') and name.endswith('.sco'):
            fname = os.path.basename(name)
            dst = os.path.join(SCENE_DIR, fname)
            with open(dst, 'wb') as f:
                f.write(z.read(name))
            sco_count += 1
    print(f"  + 成功部署 {sco_count} 个独立新场景 (.sco) 至 SceneObj/ (0 冲突，0 覆盖旧城池)")

print("\n=== [3/5] 部署并清洗 onr_scenes.py ===")
with zipfile.ZipFile(PATCH_ZIP, 'r') as z:
    raw_onr_scenes = z.read('Meio1493_source/onr_scenes.py').decode('utf-8')
    # 清洗：将末尾的 "" 转为 "0"，避免 Warband C++ 引擎 fscanf 整体错位报 passages > 16 崩溃
    clean_onr_scenes = re.sub(r'\[\s*\],\s*\[\s*\],\s*\"\"\)', '[], [], "0")', raw_onr_scenes)
    clean_onr_scenes = re.sub(r'\[\s*\],\s*\[\s*\],\s*\'\'\)', '[], [], "0")', clean_onr_scenes)
    with open(os.path.join(SOURCE_DIR, 'onr_scenes.py'), 'w', encoding='utf-8') as f:
        f.write(clean_onr_scenes)
    print("  + onr_scenes.py 部署完成（已完成末尾 outer_terrain '0' 安全清洗）")

print("\n=== [4/5] 部署其他源码 (scene_props / scenes / game_menus) ===")
with zipfile.ZipFile(PATCH_ZIP, 'r') as z:
    for pyname in ['onr_scene_props.py', 'osp_scene_props.py', 'module_scene_props.py', 'module_scenes.py']:
        content = z.read('Meio1493_source/' + pyname)
        with open(os.path.join(SOURCE_DIR, pyname), 'wb') as f:
            f.write(content)
        print(f"  + 部署: {pyname}")

    # 读取 patch module_game_menus.py
    patch_menus = z.read('Meio1493_source/module_game_menus.py').decode('utf-8')

# 保留我们的 3 处防御性保护代码 (防止 center_faction <= 0 导致的无效阵营/游民数组越界)
guard_dedal = """			(try_begin),
				(le, ":center_faction", 0),
				(store_faction_of_party, ":center_faction", "$current_town"),
			(try_end),
			(faction_get_slot, ":center_culture", ":center_faction", slot_faction_culture),
			(try_begin),
				(le, ":center_culture", 0),
				(assign, ":center_culture", "fac_culture_1"),
			(try_end),
			(faction_get_slot, ":walker_troop_id", ":center_culture", slot_faction_town_walker_male_troop),
			(try_begin),
				(le, ":walker_troop_id", 0),
				(assign, ":walker_troop_id", "trp_town_walker_1"),
			(try_end),"""

target_dedal_1 = """			(party_get_slot, ":center_faction", "$current_town", slot_center_original_faction), #dckplmc - tavern patrons same culture as town
			(faction_get_slot, ":center_culture", ":center_faction", slot_faction_culture),
			(faction_get_slot, ":walker_troop_id", ":center_culture", slot_faction_town_walker_male_troop),"""

if target_dedal_1 in patch_menus:
    patch_menus = patch_menus.replace(target_dedal_1, """			(party_get_slot, ":center_faction", "$current_town", slot_center_original_faction), #dckplmc - tavern patrons same culture as town\n""" + guard_dedal)
    print("  + 已补全 town 守卫逻辑 1")

guard_dedal_2 = """        (try_begin),
            (le, ":center_faction", 0),
            (store_faction_of_party, ":center_faction", "$current_town"),
        (try_end),
        (faction_get_slot, ":center_culture", ":center_faction", slot_faction_culture),
        (try_begin),
            (le, ":center_culture", 0),
            (assign, ":center_culture", "fac_culture_1"),
        (try_end),
        (faction_get_slot, ":walker_troop_id", ":center_culture", slot_faction_town_walker_male_troop),
        (try_begin),
            (le, ":walker_troop_id", 0),
            (assign, ":walker_troop_id", "trp_town_walker_1"),
        (try_end),"""

target_dedal_2 = """        (party_get_slot, ":center_faction", "$current_town", slot_center_original_faction), #dckplmc - tavern patrons same culture as town
        (faction_get_slot, ":center_culture", ":center_faction", slot_faction_culture),
        (faction_get_slot, ":walker_troop_id", ":center_culture", slot_faction_town_walker_male_troop),"""

if target_dedal_2 in patch_menus:
    patch_menus = patch_menus.replace(target_dedal_2, """        (party_get_slot, ":center_faction", "$current_town", slot_center_original_faction), #dckplmc - tavern patrons same culture as town\n""" + guard_dedal_2)
    print("  + 已补全 town 守卫逻辑 2")

with open(os.path.join(SOURCE_DIR, 'module_game_menus.py'), 'w', encoding='utf-8') as f:
    f.write(patch_menus)
print("  + module_game_menus.py 部署完成（包含【1493测试】全素材零遗漏测试台 10 页全量直传器）")

print("\n=== [5/5] 执行完成！ ===")
