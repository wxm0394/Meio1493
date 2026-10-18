# Bushi Edition 0.1 高清环境贴图与动作资产归档包

本目录为《下克上·武士重制版 0.1 (Gekokujo Bushi Edition 0.1)》中提取的高清环境贴图（4K天空盒与2K地表山石植被）及闲置待机动作资产包，已独立归档备查备用。

## 目录结构
- **Textures/** (共 23 张 DDS 贴图)
  - **4K 天空盒**: `skybox_cloud_3.dds`, `skybox_cloud_4.dds`, `skybox_night_2.dds`, `skybox_sunset_2.dds`, `skybox_sunset_1.dds` (黑泽明电影感多层云彩与夕阳/星夜)
  - **2K 地表与凹凸法线**: `ground_forest.dds`, `ground_forest_bump.dds`, `ground_path.dds`, `ground_path_bump.dds`, `ground2.dds`, `ground2_bump.dds`, `ground_village.dds`, `ground_village_bump.dds`
  - **山石岩壁与碎石**: `rock.dds`, `rock_b.dds`, `rock_c.dds`, `rock_c_normalmap.dds`, `pebbles.dds`, `pebbles_normal.dds`
  - **植被与远山背景**: `bark.dds`, `bark_b.dds` (树皮高精), `tree_new_b.dds`, `backdropmountains.dds`
- **Resource/** (共 6 个 BRF 模型库)
  - `bushi_skyboxes.brf` (461 KB): 对应天空盒的网格模型与材质参数
  - `tree_meshes.brf` (2.07 MB): 日本黑松与密林高精树冠网格
  - `xtree_meshes_b.brf` (3.54 MB) & `xtree_meshes.brf` (3.08 MB): 和风竹林与杂木林高密网格
  - `ani_stand.brf` (128 KB) & `AnimIdleEdit.brf` (128 KB): 武士手按左腰刀柄的闲置待机站姿（`stand_man`）

## 未来启用方式（即插即用指南）
1. 若要启用 4K 天空盒：将 `Textures/skybox_*.dds` 移入 `Meio1493/Textures/`，并将 `Resource/bushi_skyboxes.brf` 放入 `Meio1493/Resource/`，在 `module.ini` 中加载 `load_mod_resource = bushi_skyboxes`。
2. 若要启用高清树木植被：将 `Resource/tree_meshes.brf` 和 `xtree_meshes_b.brf` 覆盖到 `Meio1493/Resource/`，并将 `bark_b.dds` 放入 `Textures/`。
3. 若要启用武士持刀待机姿势：将 `ani_stand.brf` 放入 `Resource/`，在 `module_animations.py` 中挂载 `stand_man` 动作。注意严禁改动动作槽位 503~514。
