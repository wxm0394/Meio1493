#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
tools/guard_actions.py
守卫 Dickplomacy 成人动作系统槽位 503~514 (只读防御)
逐条校验 actions.txt 与 module_animations.py 中的成人动作哈希与顺序，
防止新增挥刀、拉弓或任何新动作时挤占、篡改或移位成人动作槽位。
"""

import sys
import os
import hashlib
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
EXPORT_DIR = os.path.abspath(os.path.join(ROOT_DIR, ".."))

# actions.txt 中 Slot 503~514 的预期基线 SHA256 (逐条)
EXPECTED_ACTIONS_HASHES = {
    503: ("female_fucker", "a82efcdddf7cbcdc187b2b60bfed0cb876cf3a4e991deab6bab3c1a2f69369b2"),
    504: ("female_fucker_1", "14732829a174111c9de2a581ca29e7c78084e77fc77db4a8fbb483cfb1333632"),
    505: ("female_fucker_2", "d78a5f6ebe551a4f9901beaf0e0b59d7f8b6d85657941ae2d7a8299e2c6693b2"),
    506: ("fuck_female", "379a6ba4b0d7685e143621bc28a3457ac00e1b3fdb5c64a5149791c120c23353"),
    507: ("fuck_female_1", "5c44a966a3227aa3fbdb44a17f0ccd0614ff8e6076579ef9aed4f112f547f533"),
    508: ("fuck_female_2", "fefc8c2c1fa28bf80bf74c1b946765b6e5f68d107856db0b53b65ec173f5ec20"),
    509: ("fuck_male", "e4635f0d6fd0c9cf4cde95b7f00b48977126c52eb274adc961afd03ef65fe973"),
    510: ("fuck_male_1", "07665b41537b695400712ff7d82e2edd6f14a4a61b0e1c529cc04b716b0f017a"),
    511: ("male_fucked", "92e24c4c137d4330449bccff06de56b6754c62878e19d60f1056e8131ca359c7"),
    512: ("male_masterb", "7cbfb866c9125454909710bf2a176a9513944cbcde86e4ab3527156e2e925025"),
    513: ("fuck_female_blow", "d27d7ae44c180edf7b4e77348eeb9ba3167b13d70179e27512f99642ad4d3973"),
    514: ("female_cum", "c836ed1bd67625e7f7e2372f874cdbfc1bf26b4e4bd586b54c9f301b8c5052b4"),
}

# module_animations.py 源码中各槽位的预期名称与顺序
EXPECTED_ANIM_NAMES = [
    (503, "female_fucker"),
    (504, "female_fucker_1"),
    (505, "female_fucker_2"),
    (506, "fuck_female"),
    (507, "fuck_female_1"),
    (508, "fuck_female_2"),
    (509, "fuck_male"),
    (510, "fuck_male_1"),
    (511, "male_fucked"),
    (512, "male_masterb"),
    (513, "fuck_female_blow"),
    (514, "female_cum"),
]

def check_actions_txt():
    path = os.path.join(EXPORT_DIR, "actions.txt")
    if not os.path.isfile(path):
        return False, "未找到 actions.txt: " + path

    with open(path, "r") as f:
        lines = [l.strip() for l in f.readlines() if l.strip()]

    i = 1
    parsed = []
    while i < len(lines):
        parts = lines[i].split()
        if len(parts) < 4:
            break
        num_seq = int(parts[3])
        seq_lines = lines[i+1 : i+1+num_seq]
        parsed.append((parts[0], lines[i], seq_lines))
        i += 1 + num_seq

    if len(parsed) < 515:
        return False, "actions.txt 条目数不足 515 (当前: %d)" % len(parsed)

    for slot, (expected_name, expected_hash) in EXPECTED_ACTIONS_HASHES.items():
        name, header, seqs = parsed[slot]
        if name != expected_name:
            return False, "actions.txt Slot %d 动作名称不符: 实际 '%s', 预期 '%s'" % (slot, name, expected_name)
        entry_str = header + '\n' + '\n'.join(seqs)
        actual_hash = hashlib.sha256(entry_str.encode('utf-8')).hexdigest()
        if actual_hash != expected_hash:
            return False, "actions.txt Slot %d (%s) 哈希被篡改: 实际 %s, 预期 %s" % (
                slot, name, actual_hash, expected_hash
            )

    return True, "actions.txt 槽位 503~514 全部 12 条动作逐条 SHA256 校验 100% 一致"

def check_module_animations_py():
    path = os.path.join(ROOT_DIR, "module_animations.py")
    if not os.path.isfile(path):
        return False, "未找到 module_animations.py"

    with open(path, "r") as f:
        lines = f.readlines()

    anims = []
    for idx, line in enumerate(lines):
        m = re.match(r'^\s*\[\"([a-zA-Z0-9_]+)\"', line)
        if m:
            anims.append(m.group(1))

    if len(anims) < 515:
        return False, "module_animations.py 动作条目数不足 515 (当前: %d)" % len(anims)

    for slot, expected_name in EXPECTED_ANIM_NAMES:
        actual_name = anims[slot]
        if actual_name != expected_name:
            return False, "module_animations.py Slot %d 动作名称不匹配: 实际 '%s', 预期 '%s'" % (
                slot, actual_name, expected_name
            )

    return True, "module_animations.py 槽位 503~514 动作名称与拓扑顺序校验 100% 一致"

def main():
    ok1, msg1 = check_module_animations_py()
    if not ok1:
        print("\033[91m[FAIL] " + msg1 + "\033[0m")
        return 1
    print("\033[92m[PASS] " + msg1 + "\033[0m")

    ok2, msg2 = check_actions_txt()
    if not ok2:
        print("\033[91m[FAIL] " + msg2 + "\033[0m")
        return 1
    print("\033[92m[PASS] " + msg2 + "\033[0m")

    return 0

if __name__ == '__main__':
    sys.exit(main())
