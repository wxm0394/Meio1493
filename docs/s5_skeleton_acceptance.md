# S5 骨架验收清单

**分支**: nine-skeleton  
**验收日期**: 2026-10-12  
**验收人**: wexham（实机）/ Muse（代码）

## 已完成（代码侧）

- [x] 编译通过（用户本地 python2 compile.py）
- [x] Guard 12/12 通过
- [x] K8/K9 faction/culture 定义
- [x] 细川 culture_1 → culture_7
- [x] 占位君主/僭称者/领主/贵妇（tf_male/tf_female）
- [x] 称号/形容词字符串
- [x] 援军模板 a/b/c
- [x] initialize_faction_troop_types 分支
- [x] kct_restore_native_guards 分支
- [x] culture tier slots（兵种树查看器）
- [x] 主君设定（slot_faction_leader）
- [x] 有名有姓：K8 畠山尚顺，K9 尼子经久（D7 待核对）
- [x] 临时领地：town_26→K8，town_27→K9
- [x] 57 件缺 mesh 物品已过滤（231/288 保留）

## 待验收（实机）

### 1. 势力存在性
- [ ] 新开档，阵营列表有 9 个势力
- [ ] K8 显示 "Hatakeyama Soshu Clan"
- [ ] K9 显示 "Amago Clan"
- [ ] 细川显示中文名（细川京兆家）

### 2. 领地与主君
- [ ] K8 拥有 Test_Town_Japan（town_26）
- [ ] K9 拥有 Test_Town_Garden（town_27）
- [ ] K8 主君是畠山尚顺（不是"待实装"）
- [ ] K9 主君是尼子经久（不是"待实装"）
- [ ] 外交界面 K8/K9 显示"由XX统治"（不是"由无人统治"）

### 3. 存活测试
- [ ] 作弊菜单休息 30 天
- [ ] K8/K9 没有灭亡（无"阵营灭亡"提示）
- [ ] rgl_log 无报错

### 4. 兵种树查看器
- [ ] 细川有完整兵种树（5 阶）
- [ ] K8 显示占位兵种
- [ ] K9 显示占位兵种

### 5. 稳定性
- [ ] 启动无 "Unable to find mesh" 刷屏
- [ ] 作弊菜单找物品不崩溃
- [ ] 进出测试城镇不崩溃（已知有对话 bug，暂不阻塞）

## 验收结论

- [ ] 通过：骨架可用，进入下一阶段（兵种树/外交/据点）
- [ ] 有条件通过：记录问题，继续
- [ ] 不通过：回滚到 main

**备注**：
- 57 件物品的 mesh 缺失是已知问题，已过滤，不阻塞骨架验收
- 测试城镇对话 bug 是已知问题，不阻塞骨架验收
- 正式据点分配（D17）待地图选定后做
