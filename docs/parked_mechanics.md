# 暂存机制想法（PARKED）

> 状态：想法已验证可行，代码草稿已备好，**暂不实装**。
> 用户 2026-10-18 指示：机制修改放在之后，按计划走到对应阶段时提醒。
> - 竹束架盾/拔盾 → S5 战斗机制阶段提醒
> - 包围网 trigger → S6 包围网/讨伐令阶段提醒

---

## 1. 竹束兵"架盾/拔盾"机制（简化版）

### 背景
用户想实现士兵 AI 放下/拿起竹束盾。关东动乱源码里 `okitate_test`（module_mission_templates.py:1352）整段注释——原作者没做成。

### 关键纠正（2026-10-18）
引擎**可以**任务中途刷 prop：`spawn_scene_prop`（opcode 1974）+ `set_spawn_position`。
关东活代码 `deploy_pavise`（799-828 行，玩家按 B 键放竹束）就是证明。
关东 AI 版死因是"配对+`agent_set_position` 强制传送"破坏 AI 寻路，不是刷 prop。
→ **不需要每场预埋隐藏 prop**，开局 spawn 隐藏 prop 池或按命令即时刷，随机野战图也能用。

### 简化版设计：分队级命令（战术价值 80%，复杂度 20%）
- 竹束兵独立编队；"坚守"=架盾（`agent_unequip_item` 卸盾 → prop 放到兵身前 → slot 记实例号）；接到移动/冲锋=拔盾（prop 回池 → `agent_equip_item` 重装备）。
- AI 领主单规则：原地被射→架盾；接移动令→拔盾。不做单兵自主判断。
- 边缘清理：兵死→prop 回池；prop 被打烂→slot 标记失效。
- 与铁律①联动：关东 `script_cf_fire_script` 实锤持盾者免火矢/焙烙 AoE，竹束=弓箭海解法。

### 草稿
`~/workspace/warband/taketaba_simplified_design.md`（Muse 本机）

---

## 2. 包围网 trigger（TLD 战争值 verdict）

### 结论：别搬 TLD 代码
TLD 的 strength 是二元善恶阵营系统（slot_faction_side 硬编码，2 小时统一结算），与九势力+Diplomacy 底座不兼容。
可移植内核只有"势力强度槽+周期重算+阈值反应"，自己写更干净。

### 实现要点
- 宣战走 `script_diplomacy_start_war_between_kingdoms`（module_scripts.py:29218），别裸调 `faction_set_relation`。
- 每 24h 重算强度：城×10/堡×6/村×2 → 新槽 `slot_faction_meio_strength=210`（合入前 grep 证伪占用；已知 dplmc 占 200-206）。
- 触发：霸主强度 ≥ 第二名×2 且 ≥50 且持有京都（p_town_6）→ 其余势力宣战，日志+屏幕横幅，每档一次。

### 待拍板（用户未定）
- A) 阈值 2×+下限 50 是否合适
- B) "攻入京都"=持有即可 vs 围攻也算
- C) 玩家当霸主是否同样被围攻（v1 默认是）
- D) 霸主换人后是否再触发（v1 否）

### 草稿
`~/workspace/your_files/encirclement_trigger_draft.py`（python3 语法验过，**未编译**、未进仓库）
