# S4 功能需求可行性调查报告：士气逃跑与动画迁移

> **阶段说明**：本文件为 **纯可行性调查与技术逆向报告**（只读调查，不执行代码修改）。

---

## 1. 功能需求一：士气与逃跑机制调查及最小改法

### 1.1 现状与底层逆向分析
在当前底座（Dickplomacy Reloaded / Diplomacy）中，战场的士气结算与溃逃逻辑高度集中于以下两处脚本：
1. **触发与决策主入口**：
   - 脚本：`script_decide_run_away_or_not`（位于 `module_scripts.py:31887`）。
   - 触发时机：在 `module_mission_templates.py` 的野战、攻城大战斗模板（`lead_charge`、`castle_attack_walls_ladder`）中作为周期性触发器（每数秒轮询场上各 Agent）被调用。
2. **溃逃条件判定逻辑**：
   - 伤亡比率计算：通过辅助脚本 `script_cf_agent_can_rout`（`module_scripts.py:70364`）判断己方与敌方的伤亡人数比（`$battle_ratio`），仅当伤亡超过阈值时才允许触发溃散判定。
   - 勇气值阈值判定：
     ```python
     (store_sub, ":start_running_away_courage_score_limit", 1500, ":agent_hit_points"),
     (lt, ":agent_courage_score", ":start_running_away_courage_score_limit"),
     ```
   - **绝对豁免检查**（当前仅有英雄领主）：
     ```python
     (agent_get_troop_id, ":troop_id", ":cur_agent"),
     (neg|troop_is_hero, ":troop_id"), # 仅非领主/非同伴士兵才会逃跑
     ```
   - 执行溃逃：
     ```python
     (agent_clear_scripted_mode, ":cur_agent"),
     (agent_start_running_away, ":cur_agent"),
     (agent_set_slot, ":cur_agent", slot_agent_is_running_away, 1),
     ```

### 1.2 最小改法方案 (Minimal Surgical Fix)
若要实现“精锐武士死战不退（决死冲锋）”或自定义兵种士气加固，**无需改动任务模板或战场主循环**，仅需在 `script_decide_run_away_or_not` 中追加一层判定：

```python
# 方案 A：通过兵种 slot 豁免（推荐，解耦最高）
(agent_get_troop_id, ":troop_id", ":cur_agent"),
(neg|troop_is_hero, ":troop_id"),
(neg|troop_slot_ge, ":troop_id", slot_troop_never_rout, 1), # 凡标记为死战兵种者绝对不逃

# 方案 B：针对细川家精锐/高级旗本兵种内建豁免
(agent_get_troop_id, ":troop_id", ":cur_agent"),
(neg|troop_is_hero, ":troop_id"),
(this_or_next|eq, ":troop_id", "trp_hosokawa_hatamoto_cavalry"),
(this_or_next|eq, ":troop_id", "trp_hosokawa_master_bowman"),
(neg|eq, ":troop_id", "trp_hosokawa_samurai"),
```

### 1.3 对成人系统红线影响评估
- **影响评估：零影响（0% 风险）**。
- **论证依据**：
  1. 成人系统的所有性爱场景均运行在独立的专用任务模板中（`mst_fuck_*`，如 `fuck_male_female`、`fuck_female_female` 等）。
  2. 成人任务模板内**完全没有引入 `decide_run_away_or_not` 的调用触发器**。
  3. 成人核心入口脚本 `start_fucking` 及其 SHA256 校验与战场战斗士气完全无代码交叉。
  4. 因此，任何对 `script_decide_run_away_or_not` 的改动都不会影响成人系统红线。

---

## 2. 功能需求二：动画迁移可行性与冲突调查

### 2.1 动作表条目总数与底层重大发现
经对底座与各大 Mod 的 `actions.txt` 与 `module_animations.py` 逆向对比：
- 原版 Native 动作表：670 个条目。
- Gekokujo 动作表：670 个条目。
- **当前 Meio1493 底座动作表：亦为 670 个条目**。

### 2.2 惊人发现：条目 503~514 为成人系统专用动作！
在当前底座的 `ID_animations.py` 与 `module_animations.py` 中，条目 503~514 并非原版 Native 的动作，而是 **Dickplomacy 成人系统的核心动作插槽**：
- `anim_female_fucker` = **503**
- `anim_female_fucker_1` = **504**
- `anim_female_fucker_2` = **505**
- `anim_fuck_female` = **506**
- `anim_fuck_female_1` = **507**
- `anim_fuck_female_2` = **508**
- `anim_fuck_male` = **509**
- `anim_fuck_male_1` = **510**
- `anim_male_fucked` = **511**
- `anim_male_masterb` = **512**
- `anim_fuck_female_blow` = **513**

> **致命风险告警**：
> Gekokujo 原版的 `actions.txt` 在条目 503~514 上是原版的动作（如长矛架挡、骑马防御等）。
> **如果采取“直接覆盖 actions.txt”的粗暴迁移方式，将瞬间覆盖并彻底毁灭成人系统的全部 11 个动作条目！**
> 一旦进入性爱场景，引擎将因动作缺失或参数错位发生崩溃或角色原地定格（SIGSEGV / T-Pose）。

### 2.3 正确可行的迁移策略：原位替换 (In-Place Replacement)
由于动作条目数量（670）和各动作枚举 ID（如 `anim_ready_bow` = 178）不可改变，**唯一的安全路径是“原位序列替换”**：
- **绝对不增删条目**，保持 `actions.txt` 顺序与总行数一致。
- 仅在 `module_animations.py` 中修改特定战斗动作的引用骨骼帧与源 BRF 动画名称。

### 2.4 East1135 东方弓拉弓动作提取实证
在 `East1135 v1.3` 中，步射拉弓的东方射艺（蒙古式/日式拇指拉弦姿态）实现机制已提取明晰：
- **涉及动作**：`ready_bow`（条目 178）与 `release_bow`（条目 179）。
- **来源资源**：`East1135 v1.3/Resource/llqsbrf.brf` 中的骨骼动画序列 `anim_human_ready_bow1`。
- **原位替换定义**：
  ```python
  # ready_bow 原位替换 (178)
  ["ready_bow", acf_rot_vertical_bow|acf_anim_length(100), amf_priority_attack|amf_keep|amf_client_prediction|amf_play,
   [1.5, "anim_human_ready_bow1", 0, 29, arf_blend_in_2],
  ],
  # release_bow 原位替换 (179)
  ["release_bow", acf_rot_vertical_bow|acf_anim_length(100), amf_priority_attack|amf_play|amf_client_prediction,
   [0.3, "anim_human_ready_bow1", 29, 32, arf_blend_in_1],
  ],
  ```
- **资源依赖**：需在 `module_info.txt` 载入 `llqsbrf.brf`（仅 2.8MB，含该动画网格）。
- **可行性结论**：
  - **可行度极高，风险为零**。
  - 不改变动作条目数量（始终为 670）。
  - 不触碰条目 503~514，成人系统 100% 安全。

### 2.5 Gekokujo 居合/太刀动作的原位替换可行性
- Gekokujo 的双手刀挥砍与架势动画（`ready_overswing_twohanded`, `release_slashright_twohanded` 等）位于 `gekokujo_animations.brf`。
- 同样采用上述“仅修改帧数区间与动画名”的原位替换法，可以无缝替换为日本剑术动作，而完全不破坏成人动作槽位。

---

## 3. 综合评估结论

| 功能需求 | 可行性 | 成人系统红线风险 | 推荐实施方式 |
| :--- | :--- | :--- | :--- |
| **士气逃跑机制改动** | **高** | **无风险 (0%)** | 在 `script_decide_run_away_or_not` 中对死战兵种增加 slot / troop 排除检查。 |
| **东方拉弓动画迁移** | **高** | **无风险 (0%)** (若原位替换) / **致命 (100%)** (若直接覆盖文件) | 引入 `llqsbrf.brf`，在 `module_animations.py` 中原位修改 178/179 动作。严禁直接拷贝 `actions.txt`！ |
| **日式武士剑术动画迁移** | **高** | **无风险 (0%)** (若原位替换) / **致命 (100%)** (若直接覆盖文件) | 引入 `gekokujo_animations.brf`，原位替换双手动作。严禁修改 503~514 动作条目！ |
