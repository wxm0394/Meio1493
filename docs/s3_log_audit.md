# S3 游戏日志审计报告 (rgl_log.txt 深度排查)

> **审计对象**：`/home/wxm/GOG Games/Mount Blade Warband/game/rgl_log.txt`（2026-10-09 启动实测生成，完整运行至 Frame# 2196 退出）  
> **排查准则**：逐条溯源来源 BRF 与引用方、核实是否由本模组引入、核查 S2 78 件装备白模风险、分类归纳（需要修复 / 底座原有可忽略 / 待确认）。本轮只盘点，不修改资产。

---

## 一、缺失材质 (Missing Materials) 逐条审计

| # | 日志警告原文 | 来源 BRF | 引用网格 (Mesh) | 材质定义 BRF | 是否本模组引入 | 分类 | 详细分析与白模/崩溃评估 |
|---|---|---|---|---|---|---|---|
| 1 | `WARNING: Unable to find material gekokujo_womanface_asian_4 for mesh female_head_ref3` | `Resource/gk_gekokujo_hair.brf` | `female_head_ref3` | `gk_gekokujo_faces.brf` | **否** | **底座原有可忽略** | 该网格为发型作者在 OpenBRF 中做对齐参考的静态网格，游戏中无兵种引用。因 `module.ini` 中 `gk_gekokujo_hair`（第30项）早于 `gk_gekokujo_faces`（第32项）加载而触发预警，不影响游戏。 |
| 2 | `WARNING: Unable to find material gekokujo_womanface_asian_4 for mesh female_head_ref2` | `Resource/gk_gekokujo_hair.brf` | `female_head_ref2` | `gk_gekokujo_faces.brf` | **否** | **底座原有可忽略** | 同上，发型对齐参考网格，无游戏逻辑引用。 |
| 3 | `WARNING: Unable to find material gekokujo_womanface_asian_4 for mesh female_head_ref` | `Resource/gk_gekokujo_hair.brf` | `female_head_ref` | `gk_gekokujo_faces.brf` | **否** | **底座原有可忽略** | 同上，发型对齐参考网格，无游戏逻辑引用。 |
| 4 | `WARNING: Unable to find material gekokujo_womanface_asian_4 for mesh female_head_ref.lod3` | `Resource/gk_gekokujo_hair.brf` | `female_head_ref.lod3` | `gk_gekokujo_faces.brf` | **否** | **底座原有可忽略** | 同上，LOD 参考网格，无游戏逻辑引用。 |
| 5 | `WARNING: Unable to find material gekokujo_manface_asian1 for mesh male_head_ref` | `Resource/gk_gekokujo_hair.brf` | `male_head_ref` | `gk_gekokujo_faces.brf` | **否** | **底座原有可忽略** | 男发作者参考网格，同样因 `gk_gekokujo_hair` 早于 `gk_gekokujo_faces` 加载导致，无游戏逻辑引用。 |
| 6 | `WARNING: Unable to find material cloth for mesh saburo_bondaje.1` | `Resource/gk_new_faces_n_things.brf` | `saburo_bondaje.1` | 未定义（仅网格使用） | **否** | **底座原有可忽略** | 下克上原版废弃绷带网格，当前模组所有兵种及物品均未调用此网格。 |
| 7 | `WARNING: Unable to find material eyepatch for mesh saburo_bondaje_jap.1` | `Resource/gk_new_faces_n_things.brf` | `saburo_bondaje_jap.1` | 未定义（仅网格使用） | **否** | **底座原有可忽略** | 下克上原版废弃眼罩网格，当前模组所有兵种及物品均未调用此网格。 |

---

## 二、缺失贴图 (Missing Textures) 逐条审计

### 1. 重点专项核对：S2 阶段 78 件装备白模风险排查

针对特别核对项 `gekokujo_weapons`、`gekokujo_weapons_specular`、`min_itm_armor_arena_*`：

- **`gekokujo_weapons` & `gekokujo_weapons_specular`**：
  - **来源 BRF**：`Resource/gk_gekokujo_weapons.brf`
  - **产生根因**：该 BRF 内部保留了一个历史废弃材质 `gekokujo_weapons_old`，其漫反射通道指向 `gekokujo_weapons`、高光通道指向 `gekokujo_weapons_specular`。
  - **物理文件验证**：`Textures/gekokujo_weapons.dds` 与 `Textures/gekokujo_weapons_specular.dds` 均完整存在于磁盘上，但该 BRF 头部只声明了 `gekokujo_weapons_1*.dds` 与 `gekokujo_weapons_2*.dds` 的 Texture 块，未注册 `gekokujo_weapons` 的 Texture 块。
  - **对 S2 78 件物品影响**：**绝对零影响（0 白模）**。S2 引入的 18 件日式武器（5款太刀、2款野太刀、4款薙刀、2款袋枪、4款和弓、1款练习竹刀）全部绑定的是 `gekokujo_weapons_1` 或 `gekokujo_weapons_2` 材质，这两个材质的贴图块完整且磁盘文件完备，完全不使用废弃材质 `gekokujo_weapons_old`。全网格无一处引用 `gekokujo_weapons_old`。
  - **分类**：**底座原有可忽略**。

- **`min_itm_armor_arena_*` 系列（共 11 项警告）**：
  - **来源 BRF**：`Resource/armours.brf`（在 `module.ini` 第 3 项加载）
  - **产生根因**：`armours.brf` 内包含竞技场战袍材质，而对应的 Texture 块声明位于 `kit_tournament_play_enhancements.brf`（在第 14 项加载）。因加载次序先后产生警告。
  - **物理文件验证**：`Textures/min_itm_armor_arena_*.dds` 11 个文件在磁盘上全部存在。
  - **对 S2 78 件物品影响**：**绝对零影响（0 白模）**。S2 的 78 件日式装备均为战国/室町甲胄（大铠、腹卷、直垂、小袖、兜盔、笼手、臑当等），全部定义在 `onr_armours.brf`、`onr_hitatare.brf`、`onr_kote.brf` 等，根本不使用 `min_itm_armor_arena_*` 竞技场网格。
  - **分类**：**底座原有可忽略**。

### 2. 全量缺失贴图清单

| # | 日志警告贴图名称 | 来源 BRF | 磁盘 DDS 状态 | 是否本模组引入 | 分类 | 影响与处理意见 |
|---|---|---|---|---|---|---|
| 1 | `gray` | `shaders.brf` | 原生通用着色器引用 | **否** | **底座原有可忽略** | 战团原生引擎 shaders 模块常见默认预警，无副作用。 |
| 2-12 | `min_itm_armor_arena_armorB/G/R/Y`, `tunicB/G/R/Y`, `spec` | `Resource/armours.brf` | `Textures/` 存在 | **否** | **底座原有可忽略** | 见上方专项说明，加载顺序导致，S2装备不引用。 |
| 13 | `min_itm_boots_leather_greaves_a` | `Resource/armours.brf` | `Textures/` 缺失 | **否** | **底座原有可忽略** | 竞技场皮护腿贴图，底座遗留，S2装备不引用。 |
| 14-15 | `gekokujo_weapons`, `gekokujo_weapons_specular` | `Resource/gk_gekokujo_weapons.brf` | `Textures/` 存在 | **否** | **底座原有可忽略** | 见上方专项说明，废弃材质 `gekokujo_weapons_old` 导致，S2武器不引用。 |
| 16-33 | `eastman_7`, `eastman_7_aged`, `eastman_african`, `eastman_midage`, `eastman_4_aged`, `eastman_midage_2`, `eastman_5_aged`, `eastman_rugged`, `eastman_6_aged`, `eastman_young_2`, `eastman_2_aged`, `eastman_young_3`, `eastman_3_aged`, `woeastman_a/african/b/brown/young` | `Resource/meshes_face_gen2.brf` | 未拷贝对应男脸 DDS | **是** | **待确认** | S3 导入 East1135 时重命名隔离的 12 世纪男脸材质。为防止引入无关外来资产未拷贝对应 DDS。游戏男脸完全使用战团/下克上原生男脸，此材质无网格引用。后续可考虑彻底清除该 BRF 内的冗余材质条目。 |
| 34 | `womanfacebrown.dds` | `Resource/gk_new_faces_n_things.brf` | 缺失 | **否** | **底座原有可忽略** | 下克上原版棕肤女脸材质，当前模组使用东亚女脸体系，不使用该贴图。 |

---

## 三、全部非正常 / 报错 / 警告行原文全量清单

最新生成的 `rgl_log.txt` 中**不存在任何以 `Error:` 开头的阻断性错误行**。全部 Warning 与缺失提示原文如下：

### 1. 材质与贴图缺失行 (rgl_post_warning_line)
```text
rgl_post_warning_line: get_object failed for texture: gray Loading Resource  shaders 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_armorB 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_armorG 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_armorR 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_armorY 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_tunicB 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_spec 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_tunicG 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_spec 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_tunicR 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_spec 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_tunicY 
rgl_post_warning_line: get_object failed for texture: min_itm_armor_arena_spec 
rgl_post_warning_line: get_object failed for texture: min_itm_boots_leather_greaves_a Loading Module Resource  woman 
rgl_post_warning_line: get_object failed for texture: gekokujo_weapons 
rgl_post_warning_line: get_object failed for texture: gekokujo_weapons_specular Loading Module Resource  gk_gekokujo_clothes 
rgl_post_warning_line: WARNING: Unable to find material gekokujo_womanface_asian_4 for mesh female_head_ref3 
rgl_post_warning_line: WARNING: Unable to find material gekokujo_womanface_asian_4 for mesh female_head_ref2 
rgl_post_warning_line: WARNING: Unable to find material gekokujo_womanface_asian_4 for mesh female_head_ref 
rgl_post_warning_line: WARNING: Unable to find material gekokujo_womanface_asian_4 for mesh female_head_ref.lod3 
rgl_post_warning_line: WARNING: Unable to find material gekokujo_manface_asian1 for mesh male_head_ref Loading Module Resource  meshes_face_gen2 
rgl_post_warning_line: get_object failed for texture: eastman_7 
rgl_post_warning_line: get_object failed for texture: eastman_7_aged 
rgl_post_warning_line: get_object failed for texture: eastman_7 
rgl_post_warning_line: get_object failed for texture: eastman_7_aged 
rgl_post_warning_line: get_object failed for texture: eastman_african 
rgl_post_warning_line: get_object failed for texture: eastman_african 
rgl_post_warning_line: get_object failed for texture: eastman_midage 
rgl_post_warning_line: get_object failed for texture: eastman_4_aged 
rgl_post_warning_line: get_object failed for texture: eastman_midage 
rgl_post_warning_line: get_object failed for texture: eastman_4_aged 
rgl_post_warning_line: get_object failed for texture: eastman_midage_2 
rgl_post_warning_line: get_object failed for texture: eastman_5_aged 
rgl_post_warning_line: get_object failed for texture: eastman_midage_2 
rgl_post_warning_line: get_object failed for texture: eastman_5_aged 
rgl_post_warning_line: get_object failed for texture: eastman_rugged 
rgl_post_warning_line: get_object failed for texture: eastman_6_aged 
rgl_post_warning_line: get_object failed for texture: eastman_rugged 
rgl_post_warning_line: get_object failed for texture: eastman_6_aged 
rgl_post_warning_line: get_object failed for texture: eastman_young_2 
rgl_post_warning_line: get_object failed for texture: eastman_2_aged 
rgl_post_warning_line: get_object failed for texture: eastman_young_2 
rgl_post_warning_line: get_object failed for texture: eastman_2_aged 
rgl_post_warning_line: get_object failed for texture: eastman_young_2 
rgl_post_warning_line: get_object failed for texture: eastman_2_aged 
rgl_post_warning_line: get_object failed for texture: eastman_young_2 
rgl_post_warning_line: get_object failed for texture: eastman_2_aged 
rgl_post_warning_line: get_object failed for texture: eastman_young_3 
rgl_post_warning_line: get_object failed for texture: eastman_3_aged 
rgl_post_warning_line: get_object failed for texture: eastman_young_3 
rgl_post_warning_line: get_object failed for texture: eastman_3_aged 
rgl_post_warning_line: get_object failed for texture: woeastman_a 
rgl_post_warning_line: get_object failed for texture: woeastman_a 
rgl_post_warning_line: get_object failed for texture: woeastman_african 
rgl_post_warning_line: get_object failed for texture: woeastman_african 
rgl_post_warning_line: get_object failed for texture: woeastman_b 
rgl_post_warning_line: get_object failed for texture: woeastman_b 
rgl_post_warning_line: get_object failed for texture: woeastman_brown 
rgl_post_warning_line: get_object failed for texture: woeastman_brown 
rgl_post_warning_line: get_object failed for texture: woeastman_young 
rgl_post_warning_line: get_object failed for texture: woeastman_young Loading Module Resource  gk_gekokujo_faces 
rgl_post_warning_line: get_object failed for texture: womanfacebrown.dds 
rgl_post_warning_line: WARNING: Unable to find material cloth for mesh saburo_bondaje.1 
rgl_post_warning_line: WARNING: Unable to find material eyepatch for mesh saburo_bondaje_jap.1 Unrecognized Module_info directive =  network_compatible . Skipping.
rgl_post_warning_line: Unable to get technique with name specular_alpha_cutouts Finished Loading Textures...
```

### 2. 缺失音频行 (Sound file could not be found)
```text
Sound file could not be found: Sounds/s_swordSwing.wav 
Sound file could not be found: Sounds/fl_pistol.wav
```
- 分类：**底座原有可忽略 / 需要修复**（`Sounds/s_swordSwing.wav` 与 `Sounds/fl_pistol.wav` 为 Dickplomacy 移植遗留音效，当前日本近战刀剑使用的是战团原生打击音效；若后续加入火枪玩法可补齐）。

### 3. 未映射映射码警告行 (WARNING: UNABLE TO MAP ...)
```text
WARNING: UNABLE TO MAP SOUND CODE:  snd_release_crossbow_medium 
WARNING: UNABLE TO MAP SOUND CODE:  snd_release_crossbow_far 
WARNING: UNABLE TO MAP SOUND CODE:  snd_bullet_hit_body 
WARNING: UNABLE TO MAP SOUND CODE:  snd_player_hit_by_bullet 
WARNING: UNABLE TO MAP GAME PRESENTATION CODE:  prsnt_game_start 
WARNING: UNABLE TO MAP GAME PRESENTATION CODE:  prsnt_game_escape 
WARNING: UNABLE TO MAP GAME SCRIPT CODE:  game_missile_launch 
WARNING: UNABLE TO MAP GAME SCRIPT CODE:  game_troop_upgrades_button_clicked 
WARNING: UNABLE TO MAP GAME SCRIPT CODE:  game_character_screen_requested
```
- 分类：**底座原有可忽略**（Dickplomacy Reloaded 底座原有未实现接口的常规映射提示，属于战团引擎标准行为）。

---

## 四、三分类归纳总结表

| 分类 | 项目清单 | 风险评级 | 处置意见 |
|---|---|---|---|
| **需要修复** | 无阻断项；后续若启用火枪可补全 `Sounds/fl_pistol.wav` | 低 | 本轮不修，后续阶段若有需求再处理 |
| **底座原有可忽略** | 1. `female_head_ref*` / `male_head_ref` 参考头模材质未找到<br>2. `saburo_bondaje*` 废弃网格材质未找到<br>3. `gray` 着色器贴图未找到<br>4. `min_itm_armor_arena_*` 竞技场战袍贴图先后顺序警告（文件物理存在，S2装备不引用）<br>5. `gekokujo_weapons_old` 废弃材质缺失警告（S2武器只用 weapons_1/2，零白模）<br>6. 音频与操作码未映射警告 | 无风险 | 保持原样，无需修复 |
| **待确认** | `meshes_face_gen2.brf` 中的 18 处 `eastman_*` 男脸材质条目（无网格引用，不报错不崩溃） | 低 | 待后续阶段（S4/S5）确认是否需要对该 BRF 执行物理减肥剔除冗余条目 |
