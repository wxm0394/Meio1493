# S5 骨架测试单（docs/s5_skeleton_test.md）

**分支**: nine-skeleton
**提交**: 0b86ab8aadef
**日期**: 2026-10-11

## 测试步骤

### 1. 编译
```bash
cd "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493/Meio1493_source/"
git pull origin nine-skeleton
python2 compile.py
```
**结果**: 未编译（本机无 python2，由用户执行）

### 2. Guard 检查
```bash
python3 tools/guard_adult_system.py
```
**结果**: 未运行（待用户）

### 3. 新开档测试
- 新开游戏
- 进入测试菜单
- 休息 30 天
- 观察 K8（畠山总州家）、K9（尼子）是否正常出现
- 检查细川是否使用新文化（culture_7）

### 4. 日志
贴 `rgl_log.txt` 末尾 50 行

## 预期结果
- [ ] 编译通过（用户验证）
- [ ] Guard 通过（用户验证）
- [ ] K8、K9 势力在游戏中可见
- [ ] 细川文化已切换为 culture_7
- [ ] 占位兵种显示"待实装"
- [ ] 无崩溃、无报错

## 实际结果
**待用户实测**
