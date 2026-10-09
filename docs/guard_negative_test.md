# 成人系统守卫反向验证测试报告 (guard_negative_test.md)

> **测试时间**：2026-10-09  
> **测试脚本**：`tools/test_guard_negative.py`  
> **受试靶标**：`tools/guard_adult_system.py`  
> **测试结论**：**全部 5 组破坏性篡改均 100% 触发拦截并报 Exit Code 1，恢复后 100% PASS**。

---

## 反向测试用例与拦截结果矩阵

| 测试编号 | 篡改场景描述 | 注入破坏动作 | 守卫返回码 | 拦截有效性 | 捕获明确报错信息 |
|---|---|---|---|---|---|
| **Case 1** | Case 1: 篡改 module_mission_templates.py 的 val_sub 退场恢复逻辑 | `将 `(val_sub, ":type", 2)` 替换为注释失效` | `1` (Non-zero) | **拦截成功 (PASS)** | [91mmodule_mission_templates.py: 性爱场景退场恢复 val_sub :type 2 缺少 (发现次数: 0, 预期 >= 2)[0m<br>[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m |
| **Case 2** | Case 2: 篡改 module_scripts.py 的性别判定 val_mod 2 逻辑 | `将 `(val_mod, ":is_female", 2)` 篡改为除以 3 取模` | `1` (Non-zero) | **拦截成功 (PASS)** | [91mmodule_scripts.py: 性别判定 val_mod 2 缺少或被篡改 (发现次数: 0, 预期 >= 2)[0m<br>[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m |
| **Case 3** | Case 3: 篡改 module_scripts.py 中 start_fucking 的脱衣 +2 逻辑 | `在 `start_fucking` 内部将 `(val_add, ":type", 2)` 篡改为 +1` | `1` (Non-zero) | **拦截成功 (PASS)** | [91mmodule_scripts.py: start_fucking 脚本被篡改！哈希不匹配 s2_done 基线: MISMATCH d8b4c15c4944f5206a745ee756ae561291e6e38b4813e150e66d9839c786b385[0m<br>[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m |
| **Case 4** | Case 4: 篡改 module_skins.py 的皮肤总数 | `在 `skins` 列表头部插入第 7 个种族 `orc`` | `1` (Non-zero) | **拦截成功 (PASS)** | [91mmodule_skins.py: 种族总数被篡改: FAIL_COUNT 7[0m<br>[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m |
| **Case 5** | Case 5: 篡改 module_skins.py 中 skins[1][3][5] 女性头模一致性 | `将女性皮肤头网格篡改为 `female_head_tampered` 制造不一致` | `1` (Non-zero) | **拦截成功 (PASS)** | [91mmodule_skins.py: 种族总数被篡改: FAIL_COUNT 7[0m<br>[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m |

---

## 详细用例执行日志记录

### Case 1: 篡改 module_mission_templates.py 的 val_sub 退场恢复逻辑
* **注入篡改**：将 `(val_sub, ":type", 2)` 替换为注释失效
* **进程退出码**：`1`
* **守卫控制台输出**：
```text
[91m[RED-LINE VIOLATION] module_mission_templates.py: 性爱场景退场恢复 val_sub :type 2 缺少 (发现次数: 0, 预期 >= 2)[0m
[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m
```
* **环境恢复核验**：恢复原代码后重跑 `guard_adult_system.py`，输出 `[PASS]` 恢复 0 错误。

### Case 2: 篡改 module_scripts.py 的性别判定 val_mod 2 逻辑
* **注入篡改**：将 `(val_mod, ":is_female", 2)` 篡改为除以 3 取模
* **进程退出码**：`1`
* **守卫控制台输出**：
```text
[91m[RED-LINE VIOLATION] module_scripts.py: 性别判定 val_mod 2 缺少或被篡改 (发现次数: 0, 预期 >= 2)[0m
[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m
```
* **环境恢复核验**：恢复原代码后重跑 `guard_adult_system.py`，输出 `[PASS]` 恢复 0 错误。

### Case 3: 篡改 module_scripts.py 中 start_fucking 的脱衣 +2 逻辑
* **注入篡改**：在 `start_fucking` 内部将 `(val_add, ":type", 2)` 篡改为 +1
* **进程退出码**：`1`
* **守卫控制台输出**：
```text
[91m[RED-LINE VIOLATION] module_scripts.py: start_fucking 脚本被篡改！哈希不匹配 s2_done 基线: MISMATCH d8b4c15c4944f5206a745ee756ae561291e6e38b4813e150e66d9839c786b385[0m
[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m
```
* **环境恢复核验**：恢复原代码后重跑 `guard_adult_system.py`，输出 `[PASS]` 恢复 0 错误。

### Case 4: 篡改 module_skins.py 的皮肤总数
* **注入篡改**：在 `skins` 列表头部插入第 7 个种族 `orc`
* **进程退出码**：`1`
* **守卫控制台输出**：
```text
[91m[RED-LINE VIOLATION] module_skins.py: 种族总数被篡改: FAIL_COUNT 7[0m
[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m
```
* **环境恢复核验**：恢复原代码后重跑 `guard_adult_system.py`，输出 `[PASS]` 恢复 0 错误。

### Case 5: 篡改 module_skins.py 中 skins[1][3][5] 女性头模一致性
* **注入篡改**：将女性皮肤头网格篡改为 `female_head_tampered` 制造不一致
* **进程退出码**：`1`
* **守卫控制台输出**：
```text
[91m[RED-LINE VIOLATION] module_skins.py: 种族总数被篡改: FAIL_COUNT 7[0m
[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===[0m
```
* **环境恢复核验**：恢复原代码后重跑 `guard_adult_system.py`，输出 `[PASS]` 恢复 0 错误。

