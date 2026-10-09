# S4 和风战斗动作移植方案与成人系统保护规划 (Animation Plan)

> **用户核心需求**：移植《上洛》（Gekokujo - Jouraku）的挥刀/持刀动作（与下克上版一致）及和弓搭弓动作，同时确保游戏稳定与底层系统不受破坏。

---

## 1. 目标动作资产解析与来源定位

经实机对比《Gekokujo - Jouraku》与《下克上》的 `actions.txt` 与 BRF 模型库，已精准锁定以下核心动作：

### 1.1 和弓搭弓动作 (Yumi Bow Animations)
- **动作名**：`shcherbyna_yumi`（作者：Shcherbyna）
- **动作特征**：日本传统弓道斜向持弓、高位引弦、下压瞄准与果断撒放。
- **参数规格**：
  - `ready_bow`: 帧范围 `0 53`，动画速度 `2.100000`，动作标记 `519 28707`
  - `release_bow`: 帧范围 `54 71`，动画速度 `0.300000`，动作标记 `3 0`
- **对应资源包**：`Resource/new_anims.brf` 或 `Resource/shcherbyna.brf`

### 1.2 武士太刀/野太刀挥斩与持刀动作 (Katana & Nodachi Combat)
- **动作名**：Psiphoon's Japanese Katana Animations（作者：Psiphoon）
- **动作特征**：
  - **右斜下劈 (Slash Right)**：`katana_slashright_a`，大幅度侧身引刀切入，动作凌厉。
  - **左斜下斩 (Slash Left)**：`katana_slashleft_current`，反手回刀带势斜撩。
  - **居合/双手正中下劈 (Overswing Twohanded)**：`katana_overswing_version3`，双手高举过顶正中力劈，收刀沉稳。
- **参数规格**：
  - `ready_overswing_twohanded`: `0.380000 katana_overswing_version3 4 10 7 0`
  - `release_overswing_twohanded`: `0.440000 katana_overswing_version3 10 21 6 0`
  - `release_overswing_twohanded_continue`: `0.250000 katana_overswing_version3 21 24 2 0`
- **对应资源包**：`Resource/new_anims.brf` 或 `Resource/psiphoon.brf`

---

## 2. 成人系统 503~514 动作槽位红线保护方案

### 2.1 架构风险分析
- **风险根源**：战团引擎中，所有剧情触发器、菜单选项与交互脚本是通过动作整数 ID（如 `anim_female_fucker`）调用动画的。在本项目中，成人系统的 12 个关键动作位于 `ID_animations.py` 的第 503 至 514 号槽位。
- **破坏后果**：如果在 `module_animations.py` 的中途插入新动作，将导致后续所有动作 ID 发生偏移（+N）。这将导致性爱场景触发时，角色播放错误的动作甚至直接发生内存越界崩溃（Crash-to-Desktop）。

### 2.2 解决方案：原地参数覆写 (In-Place Slot Replacement)
为实现和风动作且绝不改变任何动作 ID，采用**原位参数覆写原则**：

1. **零新增条目**：不增加 `module_animations.py` 的动作总数（维持原有条目数）。
2. **原地替换骨骼与帧参数**：
   - 找到原版卡拉迪亚挥刀动作 `ready_slashright_onehanded`，将其骨骼网格与帧段原位修改为 `katana_slashright_a`。
   - 找到原版双手下劈动作 `ready_overswing_twohanded`，将其骨骼网格与帧段原位修改为 `katana_overswing_version3`。
   - 找到原版拉弓动作 `ready_bow` 与 `release_bow`，将其原位修改为 `shcherbyna_yumi`。
3. **保护成果**：
   - 总动作数量保持严格不变；
   - 第 503~514 号成人系统专用动作 ID 绝对零偏移、逐字节完全一致；
   - `python3 tools/guard_adult_system.py` 100% PASS。

---

## 3. 骨骼与物理兼容性评估
- **骨骼网格**：战团标准角色骨骼为 `skel_human`（19 骨骼结构）。Psiphoon 与 Shcherbyna 动作完全针对 `skel_human` 原生制作，完全兼容现有男女身体模型与盔甲网格，无骨骼不匹配导致的拉伸或肢体断裂问题。
- **资源引入**：仅需在 `Resource/` 放置包含对应动画序列的 BRF 文件，并在 `module.ini` 中追加 `load_mod_resource = new_anims`。
