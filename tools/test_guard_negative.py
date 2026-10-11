#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/test_guard_negative.py
守卫反向验证自动化脚本 (Negative Testing)
验证 guard_adult_system.py 在遭遇成人系统与种族拓扑破坏时能否正确拦截。

退出码语义（与 guard_adult_system.py 一致）：
  0  全部通过
  1  红线被破坏（篡改被检出）
  2  有检查被跳过（无法验证）

用例：
  Case 1-5  旧有破坏场景（期望 exit 1）
  Case 6     skins.append 追加第 7 种族（期望 exit 1，命中“定义后修改”检查）
  Case 7     skins += 复合赋值（期望 exit 1，命中“定义后修改”检查）
  Case 8     复制一份 start_fucking 定义（期望 exit 1，命中“重复定义”检查）
  Case 9     module_skins.py 混入 py2 专有语法（期望 exit 2，AST 无法解析→跳过）
"""

import os
import sys
import subprocess
import datetime
import ast

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
REPORT_PATH = os.path.join(ROOT_DIR, "docs", "guard_negative_test.md")
GUARD = os.path.join(ROOT_DIR, "tools", "guard_adult_system.py")


def run_guard():
    proc = subprocess.Popen(["python3", GUARD],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out, err = proc.communicate()
    ret = proc.returncode
    return ret, out.decode("utf-8", errors="ignore"), err.decode("utf-8", errors="ignore")


def read(p):
    with open(p, "r", encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def error_lines(out):
    return [l for l in out.splitlines()
            if "RED-LINE" in l or "违规" in l or "[SKIP]" in l]


def extract_start_fucking_tuple(src):
    """用括号匹配提取 ("start_fucking", [...]) 元组文本，并做 AST 合法性校验。"""
    start = src.find('("start_fucking",')
    assert start != -1, "未找到 start_fucking 定义"
    depth, in_str, q, i = 0, False, None, start
    while i < len(src):
        c = src[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == q:
                in_str = False
        else:
            if c in ("\"", "'"):
                in_str, q = True, c
            elif c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
        i += 1
    dup = src[start:end]
    assert dup.startswith('("start_fucking",')
    ast.parse(dup, mode="eval")  # 合法性校验
    return start, end, dup


def count_start_fucking(src):
    tree = ast.parse(src)
    n = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id == "scripts":
                    for elt in node.value.elts:
                        if (isinstance(elt, ast.Tuple) and elt.elts
                                and isinstance(elt.elts[0], ast.Constant)
                                and elt.elts[0].value == "start_fucking"):
                            n += 1
    return n


def main():
    print("=== 开始执行守卫反向验证 ===")
    results = []

    def do_case(num, title, tamper_desc, filepath, tamper_fn, expect_ret):
        orig = read(filepath)
        try:
            write(filepath, tamper_fn(orig))
            ret, out, err = run_guard()
            print("[CASE %d] %s: ret=%d (期望 %d)" % (num, title, ret, expect_ret))
            assert ret == expect_ret, \
                "CASE %d 未命中预期退出码！got=%d expect=%d" % (num, ret, expect_ret)
            results.append({
                "case": "Case %d: %s" % (num, title),
                "tamper": tamper_desc,
                "ret": ret,
                "expect": expect_ret,
                "error_msg": error_lines(out),
            })
        finally:
            write(filepath, orig)
        ret, _, _ = run_guard()
        assert ret == 0, "CASE %d 恢复后守卫未通过！" % num

    # 0. 基准状态必须为 0（要求运行环境正确：actions.txt 存在、基线引用存在）
    ret, out, err = run_guard()
    assert ret == 0, "当前基准未通过守卫！ret=%d\n%s" % (ret, out)
    print("[PASS] 初始基准校验通过")

    p_mt = os.path.join(ROOT_DIR, "module_mission_templates.py")
    p_sc = os.path.join(ROOT_DIR, "module_scripts.py")
    p_sk = os.path.join(ROOT_DIR, "module_skins.py")

    # CASE 1: 改坏 val_sub 块
    do_case(1, "篡改 val_sub 退场恢复逻辑", "将 `(val_sub, \":type\", 2)` 替换为注释失效",
            p_mt, lambda s: s.replace('(val_sub, ":type", 2)', "# TAMPERED_VAL_SUB"), 1)

    # CASE 2: 改坏 % 2 逻辑
    do_case(2, "篡改性别判定 val_mod 2", "将 `(val_mod, \":is_female\", 2)` 篡改为除以 3 取模",
            p_sc, lambda s: s.replace('(val_mod, ":is_female", 2)', '(val_mod, ":is_female", 3)'), 1)

    # CASE 3: 改坏 start_fucking 的 +2 逻辑
    def tamper3(s):
        pos = s.find('"start_fucking"')
        pos2 = s.find('(val_add, ":type", 2)', pos)
        assert pos2 != -1
        return s[:pos2] + '(val_add, ":type", 1)' + s[pos2 + len('(val_add, ":type", 2)'):]
    do_case(3, "篡改 start_fucking 的 +2 逻辑", "在 `start_fucking` 内将 `(val_add, \":type\", 2)` 篡改为 +1",
            p_sc, tamper3, 1)

    # CASE 4: skins 列表内插入第 7 种族（定义内篡改 → 数量检查命中）
    def tamper4(s):
        return s.replace(
            "skins = [",
            "skins = [\n  (\"orc\", 0, \"malebody\", \"malefoot_l\", \"m_handL\", \"male_head\", "
            "man_face_keys, [], [], [], [], [], [], \"skel_human\", 1.0),", 1)
    do_case(4, "skins 定义内插入第 7 种族", "在 `skins` 列表头部插入第 7 个种族 `orc`",
            p_sk, tamper4, 1)

    # CASE 5: 改坏 woman 皮肤的头模网格名（真实代码，非注释）
    # 注意：'"female_head_diaochan", woman_face_keys' 只出现在注释里，篡改注释是无操作，
    # 必须直接改 woman 皮肤元组第 5 项（头模）的真实定义。
    def tamper5(s):
        old = '"woman", skf_use_morph_key_10, "woman_body_nude",  "woman_calf_l", "f_handL", "female_head_diaochan",'
        new = '"woman", skf_use_morph_key_10, "woman_body_nude",  "woman_calf_l", "f_handL", "female_head_tampered",'
        t = s.replace(old, new, 1)
        assert t != s, "CASE 5 篡改点未命中"
        return t
    do_case(5, "篡改女性头模一致性", "将 woman 皮肤的头模由 `female_head_diaochan` 篡改为 `female_head_tampered`",
            p_sk, tamper5, 1)

    # CASE 6: skins.append 追加（定义后修改 → mutation 检查命中）
    def tamper6(s):
        return s + '\nskins.append(("orc", 0, "malebody", "malefoot_l", "m_handL", "male_head", ' \
                   'man_face_keys, [], [], [], [], [], [], "skel_human", 1.0))\n'
    do_case(6, "skins.append 追加第 7 种族", "在文件末尾 `skins.append(...)` 追加第 7 种族",
            p_sk, tamper6, 1)

    # CASE 7: skins += 复合赋值（定义后修改 → mutation 检查命中）
    do_case(7, "skins += 复合赋值", "在文件末尾执行 `skins += []`",
            p_sk, lambda s: s + "\nskins += []\n", 1)

    # CASE 8: 复制一份 start_fucking（重复定义 → 命中重复定义检查）
    def tamper8(s):
        start, end, dup = extract_start_fucking_tuple(s)
        t = s[:end] + ",\n" + dup + s[end:]
        assert count_start_fucking(t) == 2, "CASE 8 篡改后应有两个定义"
        return t
    do_case(8, "复制一份 start_fucking 定义", "在 scripts 列表内复制一份完全相同的 start_fucking 元组",
            p_sc, tamper8, 1)

    # CASE 9: module_skins.py 混入 py2 专有语法（AST 无法解析 → SKIP，期望 exit 2）
    do_case(9, "module_skins.py 混入 py2 语法", "在文件末尾添加 `print \"...\"`（py2 专有语法）",
            p_sk, lambda s: s + '\nprint "py2 syntax tamper"\n', 2)

    print("=== 全部 9 组反向验证按预期退出码通过！===")

    # 生成 docs/guard_negative_test.md
    today = datetime.date.today().isoformat()
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("# 成人系统守卫反向验证测试报告 (guard_negative_test.md)\n\n")
        f.write("> **测试时间**：%s  \n" % today)
        f.write("> **测试脚本**：`tools/test_guard_negative.py`  \n")
        f.write("> **受试靶标**：`tools/guard_adult_system.py`  \n")
        f.write("> **退出码语义**：0=全部通过，1=红线被破坏，2=有检查被跳过  \n")
        f.write("> **测试结论**：**全部 9 组用例均命中预期退出码，恢复后 100% PASS**。\n\n")
        f.write("---\n\n")
        f.write("## 反向测试用例与结果矩阵\n\n")
        f.write("| 测试编号 | 篡改场景描述 | 注入破坏动作 | 期望退出码 | 实际退出码 | 捕获信息 |\n")
        f.write("|---|---|---|---|---|---|\n")
        for r in results:
            err_text = "<br>".join(x.replace("[RED-LINE VIOLATION] ", "").replace("[SKIP] ", "")
                                   for x in r["error_msg"][:3])
            f.write("| **%s** | %s | `%s` | `%d` | `%d` | %s |\n" % (
                r["case"].split(":")[0], r["case"].split(": ", 1)[1],
                r["tamper"], r["expect"], r["ret"], err_text))
        f.write("\n---\n\n")
        f.write("## 详细用例执行日志记录\n\n")
        for r in results:
            f.write("### %s\n" % r["case"])
            f.write("* **注入篡改**：%s\n" % r["tamper"])
            f.write("* **期望/实际退出码**：`%d` / `%d`\n" % (r["expect"], r["ret"]))
            f.write("* **守卫控制台输出**：\n```text\n")
            for msg in r["error_msg"][:5]:
                f.write("%s\n" % msg)
            f.write("```\n")
            f.write("* **环境恢复核验**：恢复原代码后重跑 `guard_adult_system.py`，退出码恢复 0。\n\n")

    print("[PASS] 已成功输出报告: %s" % REPORT_PATH)


if __name__ == "__main__":
    main()
