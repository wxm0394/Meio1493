#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/guard_adult_system.py
成人系统与种族拓扑安全红线检测脚本 (只读防御)
用于编译前/CI前强制校验，若成人系统红线代码被修改则报错退出 (exit 1)。
支持 Python 2 与 Python 3 执行。
"""

import sys
import os
import re
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)

PASS = True

def error(msg):
    global PASS
    PASS = False
    print("\033[91m[RED-LINE VIOLATION] " + msg + "\033[0m")

def info(msg):
    print("\033[92m[PASS] " + msg + "\033[0m")

def check_header_troops():
    p = os.path.join(ROOT_DIR, 'header_troops.py')
    with open(p, 'r') as f:
        content = f.read()
    if not re.search(r'troop_type_mask\s*=\s*0x0*f\b', content, re.IGNORECASE):
        error("header_troops.py: troop_type_mask 必须为 0x0000000f，不得修改！")
    else:
        info("header_troops.py: troop_type_mask = 0x0000000f 校验通过")
    if not re.search(r'tf_female\s*=\s*1\b', content):
        error("header_troops.py: tf_female 必须为 1！")
    else:
        info("header_troops.py: tf_female = 1 校验通过")

def check_module_skins():
    # 使用 Python 2 执行环境导入 module_skins，以兼容 WRECK 语法
    py_code = """
import sys, os
sys.path.insert(0, '__ROOT__')
import module_skins

skins = module_skins.skins
if len(skins) != 6:
    print 'FAIL_COUNT ' + str(len(skins))
    sys.exit(0)

names = [s[0] for s in skins]
expected = ['man', 'woman', 'man_nude', 'woman_nude', 'undead', 'calfwoman']
if names != expected:
    print 'FAIL_NAMES ' + str(names)
    sys.exit(0)

pair_checks = [
    ('man(0) vs man_nude(2)', 0, 2),
    ('man(0) vs undead(4)', 0, 4),
    ('man_nude(2) vs undead(4)', 2, 4),
    ('woman(1) vs woman_nude(3)', 1, 3),
    ('woman(1) vs calfwoman(5)', 1, 5),
    ('woman_nude(3) vs calfwoman(5)', 3, 5),
]
for desc, a, b in pair_checks:
    sa, sb = skins[a], skins[b]
    if a in (1, 3, 5) and b in (1, 3, 5):
        if sa[5] != sb[5]:
            print 'FAIL_DIFF head_mesh ' + desc
            sys.exit(0)
        if sa[6] != sb[6]:
            print 'FAIL_DIFF face_keys ' + desc
            sys.exit(0)
    if sa[7] != sb[7]:
        print 'FAIL_DIFF hair_meshes ' + desc
        sys.exit(0)
    if sa[8] != sb[8]:
        print 'FAIL_DIFF beard_meshes ' + desc
        sys.exit(0)
    if sa[9] != sb[9]:
        print 'FAIL_DIFF hair_textures ' + desc
        sys.exit(0)
    if sa[10] != sb[10]:
        print 'FAIL_DIFF beard_textures ' + desc
        sys.exit(0)
    if sa[11] != sb[11]:
        print 'FAIL_DIFF face_textures ' + desc
        sys.exit(0)

print 'OK'
""".replace('__ROOT__', ROOT_DIR)

    try:
        proc = subprocess.Popen(["python2", "-c", py_code], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = proc.communicate()
        out = out.decode('utf-8', errors='ignore').strip()
        if 'OK' in out:
            info("module_skins.py: 种族总数保持为 6 (0~5)，拓扑与成对列表强一致性校验通过")
        elif 'FAIL_COUNT' in out:
            error("module_skins.py: 种族总数被篡改: " + out)
        elif 'FAIL_NAMES' in out:
            error("module_skins.py: 种族名称或顺序被篡改: " + out)
        elif 'FAIL_DIFF' in out:
            error("module_skins.py: 种族成对一致性被破坏: " + out)
        else:
            error("module_skins.py 校验异常: " + (err.decode('utf-8', errors='ignore') or out))
    except Exception as e:
        error("执行 module_skins 校验失败: %s" % e)

def check_scripts():
    p = os.path.join(ROOT_DIR, 'module_scripts.py')
    with open(p, 'r') as f:
        content = f.read()

    mod_checks = len(re.findall(r'\(val_mod,\s*":is_female",\s*2\)', content))
    if mod_checks < 2:
        error("module_scripts.py: 性别判定 val_mod 2 缺少或被篡改 (发现次数: %d, 预期 >= 2)" % mod_checks)
    else:
        info("module_scripts.py: 性别判定 val_mod 2 算术逻辑完好")

    py_code = """
import sys, os, hashlib
sys.path.insert(0, '__ROOT__')
try:
    import module_scripts
    found = False
    for s in module_scripts.scripts:
        if s[0] == "start_fucking":
            found = True
            h = hashlib.sha256(repr(s[1])).hexdigest()
            expected = "854223d26ac21b1267386775f5fe8b7d9fc13c28bb074c0cd54912e37874dc86"
            if h == expected:
                print 'OK ' + h
            else:
                print 'MISMATCH ' + h
            break
    if not found:
        print 'NOT_FOUND'
except Exception as e:
    print 'ERROR ' + str(e)
""".replace('__ROOT__', ROOT_DIR)

    try:
        proc = subprocess.Popen(["python2", "-c", py_code], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = proc.communicate()
        if sys.version_info[0] >= 3:
            out_str = out.decode('utf-8', errors='ignore').strip()
            err_str = err.decode('utf-8', errors='ignore').strip()
        else:
            out_str = out.strip()
            err_str = err.strip()
        if out_str.startswith('OK'):
            h = out_str.split()[1]
            info("module_scripts.py: start_fucking 脚本哈希与 s2_done 基线严格一致 (SHA256: %s)" % h[:16])
        elif 'NOT_FOUND' in out_str:
            error("module_scripts.py: 未找到 start_fucking 脚本！")
        elif out_str.startswith('MISMATCH'):
            error("module_scripts.py: start_fucking 脚本被篡改！哈希不匹配 s2_done 基线: " + out_str)
        else:
            error("module_scripts.py: 校验 start_fucking 异常: " + (err_str or out_str))
    except Exception as e:
        error("执行 start_fucking 校验失败: %s" % e)

def check_mission_templates():
    p = os.path.join(ROOT_DIR, 'module_mission_templates.py')
    with open(p, 'r') as f:
        content = f.read()

    sub_checks = len(re.findall(r'\(val_sub,\s*":type",\s*2\)', content))
    if sub_checks < 2:
        error("module_mission_templates.py: 性爱场景退场恢复 val_sub :type 2 缺少 (发现次数: %d, 预期 >= 2)" % sub_checks)
    else:
        info("module_mission_templates.py: 性爱场景退场恢复减2逻辑完好 (匹配 %d 处)" % sub_checks)

def check_git_diff_baseline():
    try:
        cmd = ["git", "diff", "phase0_baseline", "--", "header_troops.py"]
        res = subprocess.check_output(cmd, cwd=ROOT_DIR).decode('utf-8', errors='ignore')
        if res.strip():
            error("header_troops.py 相对于 phase0_baseline 存在未授权改动！\n%s" % res)
        else:
            info("git diff: header_troops.py 相比 phase0_baseline 零改动")
    except Exception as e:
        print("[WARN] git diff check warning: %s" % e)

def main():
    print("=== [Guard Adult System] 开始成人系统红线安全校验 ===")
    check_header_troops()
    check_module_skins()
    check_scripts()
    check_mission_templates()
    check_git_diff_baseline()

    # 集成 guard_actions 503~514 成人动作槽哈希守卫
    try:
        from guard_actions import check_module_animations_py, check_actions_txt
        ok_a, msg_a = check_module_animations_py()
        if not ok_a:
            error(msg_a)
        else:
            info(msg_a)
        ok_b, msg_b = check_actions_txt()
        if not ok_b:
            error(msg_b)
        else:
            info(msg_b)
    except Exception as e:
        error("执行 guard_actions 动作槽校验失败: %s" % e)

    # 集成 check_cns_spacing 汉字间距 D16 校验
    try:
        from check_cns_spacing import check_all_cns
        ok_cns, msg_cns = check_all_cns()
        if not ok_cns:
            error(msg_cns)
        else:
            info(msg_cns)
    except Exception as e:
        error("执行 check_cns_spacing 校验失败: %s" % e)

    if PASS:
        print("\033[92m=== [Guard Adult System] 所有红线校验 100% 通过！ ===\033[0m")
        sys.exit(0)
    else:
        print("\033[91m=== [Guard Adult System] 发现红线违规，终止流程！ ===\033[0m")
        sys.exit(1)

if __name__ == '__main__':
    main()
