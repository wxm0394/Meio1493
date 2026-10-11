#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/guard_adult_system.py
成人系统与种族拓扑安全红线检测脚本 (只读防御)
用于编译前/CI前强制校验，若成人系统红线代码被修改则报错退出。

纯 Python 3 实现：通过 AST 静态求值代替 python2 子进程导入，
不再依赖系统安装 python2。

退出码：
  0  全部检查通过
  1  红线被破坏（检测到篡改）
  2  有检查被跳过（无法验证，非通过亦非破坏；例如基线引用缺失、文件含 py2 专有语法）

用法：
  python3 tools/guard_adult_system.py
  python3 tools/guard_adult_system.py --dump-start-fucking /tmp/sf_py3.txt
      # 将 start_fucking 的 repr(body) 写入文件，用于与 python2 端 dump 做 diff，
      # 定位新旧基线哈希差异的根因。dump 成功后退出码为 0。
"""

import sys
import os
import re
import ast
import hashlib
import json
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
BASELINE_PATH = os.path.join(SCRIPT_DIR, "guard_baselines.json")

PASS, FAIL, SKIP = "pass", "fail", "skip"
_results = []


def _record(name, status, message):
    _results.append((name, status, message))
    if status == PASS:
        print("\033[92m[PASS] %s: %s\033[0m" % (name, message))
    elif status == FAIL:
        print("\033[91m[RED-LINE VIOLATION] %s: %s\033[0m" % (name, message))
    else:
        print("\033[93m[SKIP] %s: %s\033[0m" % (name, message))


def _ast_eval(node, ns):
    """求值 AST 节点为 Python 对象。
    只支持模块数据区出现的字面量、名字引用、位运算与算术运算。
    名字解析失败时抛 KeyError（调用方按 fail-closed 处理）。"""
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        return ns[node.id]
    if isinstance(node, ast.Tuple):
        return tuple(_ast_eval(e, ns) for e in node.elts)
    if isinstance(node, ast.List):
        return [_ast_eval(e, ns) for e in node.elts]
    if isinstance(node, ast.BinOp):
        l = _ast_eval(node.left, ns)
        r = _ast_eval(node.right, ns)
        op = node.op
        if isinstance(op, ast.BitOr):
            return l | r
        if isinstance(op, ast.Add):
            return l + r
        if isinstance(op, ast.Sub):
            return l - r
        if isinstance(op, ast.Mult):
            return l * r
        if isinstance(op, ast.LShift):
            return l << r
        raise ValueError("不支持的二元运算: %s" % type(op).__name__)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_ast_eval(node.operand, ns)
    raise ValueError("不支持的 AST 节点: %s" % type(node).__name__)


def _build_ns(header_files):
    """按给定顺序解析 header 文件，收集顶层简单赋值，模拟 from X import * 的名字解析。
    含 py2 专有语法而无法解析的文件会被跳过（module_constants.py 含 modmerger 的 exec，
    经核实它不定义本 guard 所需的任何名字）；单个赋值求值失败则跳过该条。"""
    ns = {}
    for f in header_files:
        p = os.path.join(ROOT_DIR, f)
        try:
            tree = ast.parse(open(p, encoding="utf-8").read())
        except SyntaxError:
            continue
        for node in tree.body:
            if (isinstance(node, ast.Assign) and len(node.targets) == 1
                    and isinstance(node.targets[0], ast.Name)):
                try:
                    ns[node.targets[0].id] = _ast_eval(node.value, ns)
                except Exception:
                    pass
    return ns


def _canonical(obj):
    """确定性序列化：与 Python 版本无关，用于基线哈希。
    格式： i<int>; | s<bytelen>:<hex>; | l<n>:[items] | t<n>:[items]
    bool 先于 int 判断（bool 是 int 子类）。"""
    if isinstance(obj, bool):
        return "b" + ("1" if obj else "0") + ";"
    if isinstance(obj, int):
        return "i" + str(obj) + ";"
    if isinstance(obj, str):
        b = obj.encode("utf-8")
        return "s" + str(len(b)) + ":" + b.hex() + ";"
    if isinstance(obj, list):
        return "l" + str(len(obj)) + ":[" + "".join(_canonical(x) for x in obj) + "]"
    if isinstance(obj, tuple):
        return "t" + str(len(obj)) + ":[" + "".join(_canonical(x) for x in obj) + "]"
    raise ValueError("无法确定性序列化: %s" % type(obj).__name__)


_MUTATING_METHODS = {"append", "extend", "insert", "remove", "pop", "clear",
                     "sort", "reverse"}


class _MutationFinder(ast.NodeVisitor):
    """在 AST 中查找对指定变量的定义后修改。
    跳过定义节点本身及其子树；其余位置出现以下任一模式即记录：
      重复赋值、+= 等复合赋值、 Targets 元组解包中的名字、下标赋值、del、
      可变方法调用（append/extend/...）。"""

    def __init__(self, var_name, skip_ids):
        self.var_name = var_name
        self.skip_ids = skip_ids
        self.hits = []

    def visit(self, node):
        if id(node) in self.skip_ids:
            return
        return super(_MutationFinder, self).visit(node)

    def _target_hits(self, target, lineno, kind):
        if isinstance(target, ast.Name) and target.id == self.var_name:
            self.hits.append("%s（第 %d 行）" % (kind, lineno))
        elif isinstance(target, (ast.Tuple, ast.List)):
            for elt in target.elts:
                self._target_hits(elt, lineno, kind)
        elif (isinstance(target, ast.Subscript)
              and isinstance(target.value, ast.Name)
              and target.value.id == self.var_name):
            self.hits.append("下标赋值（第 %d 行）" % lineno)

    def visit_Assign(self, node):
        for t in node.targets:
            self._target_hits(t, node.lineno, "重复赋值")
        self.generic_visit(node)

    def visit_AugAssign(self, node):
        t = node.target
        if isinstance(t, ast.Name) and t.id == self.var_name:
            self.hits.append("复合赋值（第 %d 行）" % node.lineno)
        elif (isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name)
              and t.value.id == self.var_name):
            self.hits.append("下标复合赋值（第 %d 行）" % node.lineno)
        self.generic_visit(node)

    def visit_Delete(self, node):
        for t in node.targets:
            if isinstance(t, ast.Name) and t.id == self.var_name:
                self.hits.append("del 删除（第 %d 行）" % node.lineno)
            elif (isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name)
                  and t.value.id == self.var_name):
                self.hits.append("del 下标删除（第 %d 行）" % node.lineno)
        self.generic_visit(node)

    def visit_Call(self, node):
        f = node.func
        if (isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name)
                and f.value.id == self.var_name and f.attr in _MUTATING_METHODS):
            self.hits.append("可变方法 .%s()（第 %d 行）" % (f.attr, node.lineno))
        self.generic_visit(node)


def _check_no_later_mutation(tree, var_name, def_node):
    """确认 var_name 在定义之后没有被修改。返回 hits 列表（空为干净）。"""
    skip_ids = set(id(n) for n in ast.walk(def_node))
    finder = _MutationFinder(var_name, skip_ids)
    finder.visit(tree)
    return finder.hits


def _load_baselines():
    try:
        with open(BASELINE_PATH, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        return {"_error": str(e)}


def check_header_troops():
    name = "header_troops.py"
    p = os.path.join(ROOT_DIR, name)
    try:
        content = open(p, encoding="utf-8").read()
    except Exception as e:
        _record(name, SKIP, "无法读取文件: %s" % e)
        return
    if not re.search(r"troop_type_mask\s*=\s*0x0*f\b", content, re.IGNORECASE):
        _record(name, FAIL, "troop_type_mask 必须为 0x0000000f，不得修改！")
    else:
        _record(name, PASS, "troop_type_mask = 0x0000000f 校验通过")
    if not re.search(r"tf_female\s*=\s*1\b", content):
        _record(name, FAIL, "tf_female 必须为 1！")
    else:
        _record(name, PASS, "tf_female = 1 校验通过")


def _parse_module_var(path, var_name, base_ns=None):
    """解析模块文件，返回 (tree, def_node, ns)。
    def_node 为 var_name 的第一个顶层赋值节点；ns 包含 base_ns 及定义之前的所有
    顶层赋值求值结果，并含求值后的 var_name 本身。
    文件含 py2 专有语法时抛 SyntaxError（调用方转为 SKIP）。"""
    src = open(path, encoding="utf-8").read()
    tree = ast.parse(src)
    ns = dict(base_ns) if base_ns else {}
    def_node = None
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)):
            tname = node.targets[0].id
            if tname == var_name and def_node is None:
                def_node = node
                try:
                    ns[tname] = _ast_eval(node.value, ns)
                except Exception as e:
                    raise ValueError("求值 %s 失败: %s" % (var_name, e))
                break  # 定义之后的内容由 mutation check 单独处理，不再并入 ns
            try:
                ns[tname] = _ast_eval(node.value, ns)
            except Exception:
                pass
    return tree, def_node, ns


def check_module_skins():
    name = "module_skins.py"
    p = os.path.join(ROOT_DIR, name)
    try:
        header_ns = _build_ns(["header_skins.py", "ID_particle_systems.py"])
        tree, def_node, ns = _parse_module_var(p, "skins", header_ns)
        if def_node is None:
            _record(name, FAIL, "未找到 skins 定义！")
            return
        skins = ns["skins"]
    except SyntaxError as e:
        _record(name, SKIP, "含 py2 专有语法，AST 无法解析，无法验证: %s" % e)
        return
    except Exception as e:
        _record(name, FAIL, "校验异常: %s" % e)
        return

    if len(skins) != 6:
        _record(name, FAIL, "种族总数被篡改: %d (预期 6)" % len(skins))
        return
    names = [s[0] for s in skins]
    expected = ["man", "woman", "man_nude", "woman_nude", "undead", "calfwoman"]
    if names != expected:
        _record(name, FAIL, "种族名称或顺序被篡改: %s" % (names,))
        return
    pair_checks = [
        ("man(0) vs man_nude(2)", 0, 2),
        ("man(0) vs undead(4)", 0, 4),
        ("man_nude(2) vs undead(4)", 2, 4),
        ("woman(1) vs woman_nude(3)", 1, 3),
        ("woman(1) vs calfwoman(5)", 1, 5),
        ("woman_nude(3) vs calfwoman(5)", 3, 5),
    ]
    for desc, a, b in pair_checks:
        sa, sb = skins[a], skins[b]
        if a in (1, 3, 5) and b in (1, 3, 5):
            if sa[5] != sb[5]:
                _record(name, FAIL, "种族成对一致性被破坏: FAIL_DIFF head_mesh " + desc)
                return
            if sa[6] != sb[6]:
                _record(name, FAIL, "种族成对一致性被破坏: FAIL_DIFF face_keys " + desc)
                return
        for idx, label in ((7, "hair_meshes"), (8, "beard_meshes"), (9, "hair_textures"),
                           (10, "beard_textures"), (11, "face_textures")):
            if sa[idx] != sb[idx]:
                _record(name, FAIL, "种族成对一致性被破坏: FAIL_DIFF %s %s" % (label, desc))
                return
    _record(name, PASS, "种族总数保持为 6 (0~5)，拓扑与成对列表强一致性校验通过")

    hits = _check_no_later_mutation(tree, "skins", def_node)
    if hits:
        _record(name, FAIL, "检测到 skins 定义后修改: %s" % "; ".join(hits))
    else:
        _record(name, PASS, "skins 定义后无修改（无 append/+=/下标赋值/del/重复赋值）")


def _eval_start_fucking():
    """求值 start_fucking 脚本体。返回 (body, duplicates)。
    duplicates 为定义个数（应为 1）。"""
    ns = _build_ns(["header_common.py", "header_operations.py",
                    "header_parties.py", "header_skills.py",
                    "header_mission_templates.py", "header_items.py",
                    "header_triggers.py", "header_terrain_types.py"])
    p = os.path.join(ROOT_DIR, "module_scripts.py")
    tree = ast.parse(open(p, encoding="utf-8").read())
    bodies = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "scripts" for t in node.targets):
            for elt in node.value.elts:
                if (isinstance(elt, ast.Tuple) and elt.elts
                        and isinstance(elt.elts[0], ast.Constant)
                        and elt.elts[0].value == "start_fucking"):
                    bodies.append(_ast_eval(elt.elts[1], ns))
    # mutation 检查需要 scripts 的定义节点
    def_node = None
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == "scripts"):
            def_node = node
            break
    return bodies, tree, def_node


def check_scripts():
    name = "module_scripts.py"
    p = os.path.join(ROOT_DIR, name)
    try:
        content = open(p, encoding="utf-8").read()
    except Exception as e:
        _record(name, SKIP, "无法读取文件: %s" % e)
        return

    mod_checks = len(re.findall(r'\(val_mod,\s*":is_female",\s*2\)', content))
    if mod_checks < 2:
        _record(name, FAIL, "性别判定 val_mod 2 缺少或被篡改 (发现次数: %d, 预期 >= 2)" % mod_checks)
    else:
        _record(name, PASS, "性别判定 val_mod 2 算术逻辑完好")

    try:
        bodies, tree, def_node = _eval_start_fucking()
    except SyntaxError as e:
        _record(name, SKIP, "含 py2 专有语法，AST 无法解析，无法验证 start_fucking: %s" % e)
        return
    except Exception as e:
        _record(name, FAIL, "start_fucking 求值异常: %s" % e)
        return

    if len(bodies) == 0:
        _record(name, FAIL, "未找到 start_fucking 脚本！")
        return
    if len(bodies) != 1:
        _record(name, FAIL, "发现 %d 个 start_fucking 定义（预期 1 个），疑似复制篡改！" % len(bodies))
        return
    body = bodies[0]

    baselines = _load_baselines()
    expected = (baselines.get("start_fucking") or {}).get("sha256_canonical")
    if not expected:
        _record(name, SKIP, "基线文件 %s 缺失 start_fucking 基线，无法比对" % BASELINE_PATH)
        return
    try:
        h = hashlib.sha256(_canonical(body).encode("utf-8")).hexdigest()
    except Exception as e:
        _record(name, FAIL, "start_fucking 确定性序列化失败: %s" % e)
        return
    if h == expected:
        _record(name, PASS, "start_fucking 脚本哈希与基线一致 (SHA256: %s)" % h[:16])
    else:
        _record(name, FAIL, "start_fucking 脚本被篡改！哈希不匹配基线: " + h)

    if def_node is not None:
        hits = _check_no_later_mutation(tree, "scripts", def_node)
        if hits:
            _record(name, FAIL, "检测到 scripts 定义后修改: %s" % "; ".join(hits))
        else:
            _record(name, PASS, "scripts 定义后无修改（无 append/+=/下标赋值/del/重复赋值）")


def check_mission_templates():
    name = "module_mission_templates.py"
    p = os.path.join(ROOT_DIR, name)
    try:
        content = open(p, encoding="utf-8").read()
    except Exception as e:
        _record(name, SKIP, "无法读取文件: %s" % e)
        return
    sub_checks = len(re.findall(r'\(val_sub,\s*":type",\s*2\)', content))
    if sub_checks < 2:
        _record(name, FAIL, "性爱场景退场恢复 val_sub :type 2 缺少 (发现次数: %d, 预期 >= 2)" % sub_checks)
    else:
        _record(name, PASS, "性爱场景退场恢复减2逻辑完好 (匹配 %d 处)" % sub_checks)


def check_git_diff_baseline():
    name = "git-baseline"
    try:
        res = subprocess.check_output(
            ["git", "diff", "phase0_baseline", "--", "header_troops.py"],
            cwd=ROOT_DIR, stderr=subprocess.STDOUT).decode("utf-8", errors="ignore")
        if res.strip():
            _record(name, FAIL, "header_troops.py 相对于 phase0_baseline 存在未授权改动！\n%s" % res)
        else:
            _record(name, PASS, "header_troops.py 相比 phase0_baseline 零改动")
    except subprocess.CalledProcessError as e:
        out = e.output.decode("utf-8", errors="ignore") if isinstance(e.output, bytes) else str(e.output)
        if "bad revision" in out or "unknown revision" in out:
            _record(name, SKIP, "基线引用 phase0_baseline 不存在，跳过比对")
        else:
            _record(name, SKIP, "git diff 执行异常，跳过: %s" % out.strip()[:200])
    except Exception as e:
        _record(name, SKIP, "git diff 执行异常，跳过: %s" % e)


def check_animations_and_cns():
    # guard_actions 503~514 动作槽守卫
    try:
        sys.path.insert(0, SCRIPT_DIR)
        from guard_actions import check_module_animations_py, check_actions_txt, EXPORT_DIR
        ok_a, msg_a = check_module_animations_py()
        if not ok_a:
            _record("animations-503-514", FAIL, msg_a)
        else:
            _record("animations-503-514", PASS, msg_a)
        actions_txt = os.path.join(EXPORT_DIR, "actions.txt")
        if not os.path.isfile(actions_txt):
            _record("actions.txt", SKIP, "未找到 actions.txt: %s（未编译时正常跳过）" % actions_txt)
        else:
            ok_b, msg_b = check_actions_txt()
            if not ok_b:
                _record("actions.txt", FAIL, msg_b)
            else:
                _record("actions.txt", PASS, msg_b)
    except Exception as e:
        _record("guard_actions", SKIP, "执行 guard_actions 动作槽校验失败，跳过: %s" % e)

    # D16 汉字间距
    try:
        from check_cns_spacing import check_all_cns
        ok_cns, msg_cns = check_all_cns()
        if not ok_cns:
            _record("cns-spacing-D16", FAIL, msg_cns)
        else:
            _record("cns-spacing-D16", PASS, msg_cns)
    except Exception as e:
        _record("cns-spacing-D16", SKIP, "执行 check_cns_spacing 校验失败，跳过: %s" % e)


def cmd_dump_start_fucking(out_path):
    """--dump-start-fucking <文件>：将 repr(body) 写入文件，用于与 py2 端 dump 做 diff。"""
    try:
        bodies, _, _ = _eval_start_fucking()
    except SyntaxError as e:
        print("AST 解析失败: %s" % e)
        return 2
    except Exception as e:
        print("求值失败: %s" % e)
        return 1
    if len(bodies) != 1:
        print("找到 %d 个 start_fucking 定义，无法确定 dump 目标" % len(bodies))
        return 1
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(repr(bodies[0]))
    print("已将 repr(start_fucking body) 写入 %s" % out_path)
    return 0


def main(argv):
    if "--dump-start-fucking" in argv:
        idx = argv.index("--dump-start-fucking")
        if idx + 1 >= len(argv):
            print("用法: guard_adult_system.py --dump-start-fucking <输出文件>")
            return 2
        return cmd_dump_start_fucking(argv[idx + 1])

    print("=== [Guard Adult System] 开始成人系统红线安全校验 ===")
    check_header_troops()
    check_module_skins()
    check_scripts()
    check_mission_templates()
    check_git_diff_baseline()
    check_animations_and_cns()

    fails = [r for r in _results if r[1] == FAIL]
    skips = [r for r in _results if r[1] == SKIP]
    if fails:
        print("\033[91m=== [Guard Adult System] 发现红线违规 %d 项，终止流程！ ===\033[0m" % len(fails))
        return 1
    if skips:
        print("\033[93m=== [Guard Adult System] 有 %d 项检查被跳过，未完全验证 ===\033[0m" % len(skips))
        return 2
    print("\033[92m=== [Guard Adult System] 所有红线校验 100% 通过！ ===\033[0m")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
