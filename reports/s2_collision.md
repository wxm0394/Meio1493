# S2 资源子集与碰撞比对报告 (s2_collision)

依据 S2 核心精选池提取的全部网格 (Mesh)、材质 (Material) 与贴图 (Texture)，与底座 `Modules/Meio1493` 以及原版战团 `Native (1.174)` 进行同名碰撞审计。
格式规范：`[名字 | 来源 | 是否撞名 | 处理方式]`。

---

## 1. 资源提取原则与防污染规则
1. **只提取关联资产**：仅提取 78 件候选装备引用的具体模型、对应材质与漫反射/法线贴图，严禁全量复制 Textures 目录。
2. **绝对禁止覆盖底座核心资源**：严禁复制任何 `interface/`、`ui/`、`*_window`、`hair_*`、`manface_*`、`womanface_*` 等会污染原版界面和捏脸系统的贴图。
3. **Linux 平台原生规范**：
   - 磁盘文件名统一小写；
   - 彻底剥离 Windows 专属 DirectX 着色器（如 `cwe_shaders.fx`），全部绑定 Warband 原生 OpenGL 着色器（`agent_shader`、`diffuse_shader`、`specular_shader` 等）；
   - 移除非法透明度通道标志。

---

## 2. 贴图文件名碰撞比对 (Texture Filename Collision Audit)

| 贴图文件名 | 来源 mod | 是否撞名 (Meio/Native) | 处理方式 |
|---|---|---|---|
| `oyoroi1.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `oyoroi2.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `oyoroi3.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `oyoroi4.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `oyoroi5.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `doumaru1.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `samuraitrig1.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `samuraitrig2.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `samuraitrig3.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `samuraitrig4.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig1.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig2.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig3.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig4.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig5.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig6.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig7.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig8.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `costumestrig9.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，统一小写文件名 |
| `kote.dds` | Onin no Ran | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_weapons_1.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_weapons_2.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_clothes_1.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_clothes_2.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_clothes_monk.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_clothes_female.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_kasa_1.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_kasa_2.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_kasa_3.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gekokujo_headwrap.dds` | 下克上 | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gf_lances.dds` | 下克上 (Bogmir) | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |
| `gf_arrows.dds` | 下克上 (Bogmir) | 否 (0 碰撞) | 保持原名，提取至 `Meio1493/Textures/` |

---

## 3. 材质名碰撞比对 (Material Name Collision Audit)

| 材质名 | 来源 BRF | 绑定着色器 (Shader) | 是否撞名 | 处理方式 |
|---|---|---|---|---|
| `oyoroi1` ~ `oyoroi5` | `onr_armours.brf` | `agent_shader` | 否 | 保持原名 |
| `doumaru1` | `onr_armours.brf` | `agent_shader` | 否 | 保持原名 |
| `samuraiTrig1` ~ `4` | `onr_armours.brf` | `agent_shader` | 否 | 保持原名 |
| `costumesTrig1` ~ `9` | `onr_armours.brf` / `onr_costumesTrig1.brf` | `agent_shader` | 否 | 保持原名 |
| `headgear_texture` | `onr_items1.brf` | `diffuse_shader` | 否 | 保持原名 |
| `kabuto_texture_2` | `onr_items1.brf` | `diffuse_shader` | 否 | 保持原名 |
| `kote_black`, `kote_red` | `onr_kote.brf` | `diffuse_shader` | 否 | 保持原名 |
| `gekokujo_weapons_1/2` | `gk_gekokujo_weapons.brf` | `specular_shader_noskin_bump_high_Instanced` | 否 | 保持原名 |
| `gekokujo_clothes_1/2` | `gk_gekokujo_clothes.brf` | `agent_shader` | 否 | 保持原名 |
| `gekokujo_clothes_monk` | `gk_gekokujo_clothes.brf` | `agent_shader` | 否 | 保持原名 |
| `gekokujo_clothes_female` | `gk_gekokujo_clothes.brf` | `agent_shader` | 否 | 保持原名 |
| `gekokujo_kasa_1/2/3` | `gk_gekokujo_helmets.brf` | `specular_shader_noskin_bump_high_Instanced` | 否 | **关键修复**：必须加载 `gk_gekokujo_helmets.brf` 供给 `gk_gekokujo_helmets_kasa.brf` |
| `gekokujo_kasa_sugegasa` | `gk_gekokujo_helmets.brf` | `standart_shader_bump_nospec_high_Instanced` | 否 | 同上 |
| `gf_lances`, `gf_arrows` | `gk_bogmir.brf` | `diffuse_shader` | 否 | 保持原名 |

---

## 4. 网格名碰撞比对 (Mesh Name Collision Audit)

| 网格模型名 | 来源 mod | 是否撞名 (Native/底座) | 处理方式 |
|---|---|---|---|
| `oyoroi_neutral_a/b`, `oyoroi_hoso_*`, `oyoroi_yama_*`, `oyoroi_special`, `oyoroi_bandit` | Onin no Ran | 否 (0 碰撞) | 保持原名 |
| `haramaki_hoso`, `haramaki_yama`, `haramaki_bandit`, `haramaki_neutral`, `haramaki_douo`, `haramaki_dout_a/b` | Onin no Ran | 否 (0 碰撞) | 保持原名 |
| `hitatare3`, `hitatare4`, `hitatare5` | Onin no Ran | 否 (0 碰撞) | 保持原名 |
| `cloth_tunic_a/b/c` | Onin no Ran | 否 (0 碰撞) | 保持原名 |
| `simple_shirt_a/b/c/d/e` | Onin no Ran | 否 (0 碰撞) | 保持原名 |
| `samurai_eboshi`, `ori_eboshi`, `tateage_eboshi`, `tachi_eboshi`, `happuri_eboshi` | Onin no Ran | 否 (0 碰撞) | 保持原名 |
| `kasa_jikoro_kabuto_neutral/hoso/yama`, `kabuto_hoso_a/b` | Onin no Ran | 否 (0 碰撞) | 保持原名 |
| `waraji_a/b`, `ashigaru_suneate`, `boot_samurai`, `suneate_a/b/c`, `light_suneate` | Onin no Ran | 否 (0 碰撞) | 保持原名 |
| `gekokujo_tachi_1` ~ `5`, `gekokujo_nodachi_1/2`, `gekokujo_naginata_1` ~ `4` | 下克上 | 否 (自带 gekokujo_ 前缀) | 保持原名 |
| `gekokujo_fukuro_yari_1/2`, `gf_bamboo_yari`, `gekokujo_yumi_1` ~ `4`, `gf_arrow_1/2` | 下克上 | 否 (0 碰撞) | 保持原名 |
| `gekokujo_jingasa_1/2/3`, `gekokujo_kasa_sugegasa` | 下克上 | 否 (0 碰撞) | 保持原名 |
| `gekokujo_kimono_1_1` ~ `1_3`, `gekokujo_kimono_2_1` ~ `2_3`, `gekokujo_kimono_3_1` ~ `3_3` | 下克上 | 否 (0 碰撞) | 保持原名 |

---

## 5. BRF 资源包独立隔离策略
为了彻底根绝与底座同名 BRF 的潜在覆盖冲突，所有外来 BRF 在入库时均添加受控前缀并规范在 `module.ini` 注册：
- `onr_armours.brf`
- `onr_hitatare.brf`
- `onr_costumesTrig1.brf`
- `onr_costumesTrig2.brf`
- `onr_kote.brf`
- `onr_items1.brf`
- `gk_gekokujo_weapons.brf`
- `gk_gekokujo_clothes.brf`
- `gk_gekokujo_helmets_kasa.brf`
- `gk_gekokujo_helmets.brf` (修复阵笠/菅笠材质白模的关键依赖)
- `gk_bogmir.brf`

---

## 6. Linux 大小写一致性与孤儿引用审计
- **全量大小写审计结果**：
  - 对提取至 `Meio1493/Textures/` 的所有贴图文件与 BRF 内部纹理引用进行不区分大小写匹配映射。
  - 所有纹理文件名均已采用严格小写或与 BRF 引用完全一致的拼写存储。
  - 经扫描，**0 个丢失纹理引用 (0 Missing)**，**0 个大小写冲突 (0 Case Conflicts)**。
