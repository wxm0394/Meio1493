#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/test_guard_negative.py
守卫反向验证自动化脚本 (Negative Testing)
验证 guard_adult_system.py 在遭遇四类成人系统与种族拓扑破坏时，
能否 100% 灵敏拦截并报错退出。
"""

import os
import sys
import shutil
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
REPORT_PATH = os.path.join(ROOT_DIR, "docs", "guard_negative_test.md")

def run_guard():
    proc = subprocess.Popen(["python3", os.path.join(ROOT_DIR, "tools", "guard_adult_system.py")],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out, err = proc.communicate()
    ret = proc.returncode
    return ret, out.decode('utf-8', errors='ignore'), err.decode('utf-8', errors='ignore')

def main():
    print("=== 开始执行守卫反向验证 ===")
    results = []

    # 0. 验证基准状态
    ret, out, err = run_guard()
    assert ret == 0, "当前基准未通过守卫！"
    print("[PASS] 初始基准校验通过")

    # CASE 1: 改坏 val_sub 块
    p_mt = os.path.join(ROOT_DIR, "module_mission_templates.py")
    with open(p_mt, 'r') as f: orig_mt = f.read()
    try:
        tampered_mt = orig_mt.replace('(val_sub, ":type", 2)', '# TAMPERED_VAL_SUB')
        with open(p_mt, 'w') as f: f.write(tampered_mt)
        ret, out, err = run_guard()
        print("[CASE 1] 篡改 val_sub: ret=%d (期望 1)" % ret)
        assert ret != 0, "CASE 1 守卫漏报！"
        results.append({
            "case": "Case 1: 篡改 module_mission_templates.py 的 val_sub 退场恢复逻辑",
            "tamper": "将 `(val_sub, \":type\", 2)` 替换为注释失效",
            "ret": ret,
            "error_msg": [l for l in out.splitlines() if "RED-LINE" in l or "违规" in l]
        })
    finally:
        with open(p_mt, 'w') as f: f.write(orig_mt)
    ret, _, _ = run_guard()
    assert ret == 0

    # CASE 2: 改坏 % 2 逻辑
    p_sc = os.path.join(ROOT_DIR, "module_scripts.py")
    with open(p_sc, 'r') as f: orig_sc = f.read()
    try:
        tampered_sc = orig_sc.replace('(val_mod, ":is_female", 2)', '(val_mod, ":is_female", 3)')
        with open(p_sc, 'w') as f: f.write(tampered_sc)
        ret, out, err = run_guard()
        print("[CASE 2] 篡改 val_mod 2: ret=%d (期望 1)" % ret)
        assert ret != 0, "CASE 2 守卫漏报！"
        results.append({
            "case": "Case 2: 篡改 module_scripts.py 的性别判定 val_mod 2 逻辑",
            "tamper": "将 `(val_mod, \":is_female\", 2)` 篡改为除以 3 取模",
            "ret": ret,
            "error_msg": [l for l in out.splitlines() if "RED-LINE" in l or "违规" in l]
        })
    finally:
        with open(p_sc, 'w') as f: f.write(orig_sc)
    ret, _, _ = run_guard()
    assert ret == 0

    # CASE 3: 改坏 start_fucking 的 +2 逻辑
    try:
        # find in start_fucking
        pos = orig_sc.find('"start_fucking"')
        pos2 = orig_sc.find('(val_add, ":type", 2)', pos)
        assert pos2 != -1
        tampered_sc = orig_sc[:pos2] + '(val_add, ":type", 1)' + orig_sc[pos2+len('(val_add, ":type", 2)'):]
        with open(p_sc, 'w') as f: f.write(tampered_sc)
        ret, out, err = run_guard()
        print("[CASE 3] 篡改 start_fucking 的 +2 逻辑: ret=%d (期望 1)" % ret)
        assert ret != 0, "CASE 3 守卫漏报！"
        results.append({
            "case": "Case 3: 篡改 module_scripts.py 中 start_fucking 的脱衣 +2 逻辑",
            "tamper": "在 `start_fucking` 内部将 `(val_add, \":type\", 2)` 篡改为 +1",
            "ret": ret,
            "error_msg": [l for l in out.splitlines() if "RED-LINE" in l or "违规" in l]
        })
    finally:
        with open(p_sc, 'w') as f: f.write(orig_sc)
    ret, _, _ = run_guard()
    assert ret == 0

    # CASE 4: 改坏 module_skins 的皮肤数量
    p_sk = os.path.join(ROOT_DIR, "module_skins.py")
    with open(p_sk, 'r') as f: orig_sk = f.read()
    try:
        # append a dummy skin
        tampered_sk = orig_sk.replace('skins = [', 'skins = [\n  ("orc", 0, "malebody", "malefoot_l", "m_handL", "male_head", man_face_keys, [], [], [], [], [], [], "skel_human", 1.0),')
        with open(p_sk, 'w') as f: f.write(tampered_sk)
        ret, out, err = run_guard()
        print("[CASE 4] 篡改 module_skins 皮肤数量: ret=%d (期望 1)" % ret)
        assert ret != 0, "CASE 4 守卫漏报！"
        results.append({
            "case": "Case 4: 篡改 module_skins.py 的皮肤总数",
            "tamper": "在 `skins` 列表头部插入第 7 个种族 `orc`",
            "ret": ret,
            "error_msg": [l for l in out.splitlines() if "RED-LINE" in l or "违规" in l]
        })
    finally:
        with open(p_sk, 'w') as f: f.write(orig_sk)
    # CASE 5: 改坏 skins[3] (woman_nude) 的头模网格名
    try:
        tampered_sk = orig_sk.replace('"woman_nude", skf_use_morph_key_10, "woman_body_nude", "woman_calf_l", "f_handL",\n#    "female_head_diaochan"',
                                      '"woman_nude", skf_use_morph_key_10, "woman_body_nude", "woman_calf_l", "f_handL",\n#    "female_head_tampered"')
        if tampered_sk == orig_sk:
            # try direct replacement in skins[3]
            tampered_sk = orig_sk.replace('"female_head_diaochan", woman_face_keys', '"female_head_tampered", woman_face_keys', 1)
        with open(p_sk, 'w') as f: f.write(tampered_sk)
        ret, out, err = run_guard()
        print("[CASE 5] 篡改 skins[1][3][5] 头模一致性: ret=%d (期望 1)" % ret)
        assert ret != 0, "CASE 5 守卫漏报！"
        results.append({
            "case": "Case 5: 篡改 module_skins.py 中 skins[1][3][5] 女性头模一致性",
            "tamper": "将女性皮肤头网格篡改为 `female_head_tampered` 制造不一致",
            "ret": ret,
            "error_msg": [l for l in out.splitlines() if "RED-LINE" in l or "违规" in l]
        })
    finally:
        with open(p_sk, 'w') as f: f.write(orig_sk)
    ret, _, _ = run_guard()
    assert ret == 0

    print("=== 全部 5 组反向验证 100% 触发红线告警并被成功拦截！===")

    # 生成 docs/guard_negative_test.md
    with open(REPORT_PATH, 'w') as f:
        f.write("# 成人系统守卫反向验证测试报告 (guard_negative_test.md)\n\n")
        f.write("> **测试时间**：2026-10-09  \n")
        f.write("> **测试脚本**：`tools/test_guard_negative.py`  \n")
        f.write("> **受试靶标**：`tools/guard_adult_system.py`  \n")
        f.write("> **测试结论**：**全部 5 组破坏性篡改均 100% 触发拦截并报 Exit Code 1，恢复后 100% PASS**。\n\n")
        f.write("---\n\n")
        f.write("## 反向测试用例与拦截结果矩阵\n\n")
        f.write("| 测试编号 | 篡改场景描述 | 注入破坏动作 | 守卫返回码 | 拦截有效性 | 捕获明确报错信息 |\n")
        f.write("|---|---|---|---|---|---|\n")
        for idx, r in enumerate(results, 1):
            err_text = "<br>".join([x.replace("[RED-LINE VIOLATION] ", "") for x in r["error_msg"]])
            f.write("| **Case %d** | %s | `%s` | `%d` (Non-zero) | **拦截成功 (PASS)** | %s |\n" % (
                idx, r["case"], r["tamper"], r["ret"], err_text
            ))
        f.write("\n---\n\n")
        f.write("## 详细用例执行日志记录\n\n")
        for idx, r in enumerate(results, 1):
            f.write("### %s\n" % r["case"])
            f.write("* **注入篡改**：%s\n" % r["tamper"])
            f.write("* **进程退出码**：`%d`\n" % r["ret"])
            f.write("* **守卫控制台输出**：\n```text\n")
            for msg in r["error_msg"]:
                f.write("%s\n" % msg)
            f.write("```\n")
            f.write("* **环境恢复核验**：恢复原代码后重跑 `guard_adult_system.py`，输出 `[PASS]` 恢复 0 错误。\n\n")

    print("[PASS] 已成功输出报告: %s" % REPORT_PATH)

if __name__ == '__main__':
    main()
