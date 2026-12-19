#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/verify_s10_meio_coup.py
MEIO 1493 S10 1493 明应政变开局剧本与足利义材流亡复国线校验器：
1. 校验 trp_kingdom_7_pretender 已更正为 Ashikaga Yoshiki (足 利 义 材)，trp_kingdom_2_pretender 为 Akamatsu Masahide (赤 松 政 秀)。
2. 校验 d2026_scripts.py 包含 S10 明应政变开局外交（细川/畠山总州 vs 畠山尾州、赤松 vs 山名开战，同盟与敌对关系）及足利义材落位山口 (p_town_5)。
3. 校验 meio1493_coup 已注册于 modmerger_options.py，菜单与触发器文件语法完好。
4. 校验 languages/cns/ 中 S10 剧情菜单与提示文案齐全。
"""
import ast
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.dirname(SCRIPT_DIR)


def must_contain(rel_path, needles):
    p = os.path.join(SOURCE_DIR, rel_path)
    with open(p, "r", encoding="utf-8") as f:
        txt = f.read()
    missing = [n for n in needles if n not in txt]
    if missing:
        print("[FAIL] %s 缺少必要内容: %s" % (rel_path, ", ".join(missing)))
        sys.exit(1)
    print("[PASS] %s 校验通过 (%d 项)" % (rel_path, len(needles)))


def main():
    for pyf in [
        "meio1493_coup_game_menus.py",
        "meio1493_coup_simple_triggers.py",
        "modmerger_options.py",
        "d2026_scripts.py",
        "d2026_troops.py",
        "module_troops.py",
    ]:
        p = os.path.join(SOURCE_DIR, pyf)
        ast.parse(open(p, encoding="utf-8").read(), filename=pyf)
    print("[PASS] 全部 6 个 Python 源码文件 AST 语法校验通过")

    must_contain("modmerger_options.py", ['"meio1493_coup"'])
    must_contain("d2026_troops.py", ['"trp_kingdom_7_pretender"', '"Ashikaga Yoshiki"'])
    must_contain("module_troops.py", ['"kingdom_2_pretender"', '"Akamatsu Masahide"'])
    must_contain(
        "d2026_scripts.py",
        [
            "# === S10 1493 MEIO COUP DIPLOMACY & PRETENDER START ===",
            '"trp_kingdom_7_pretender", slot_troop_cur_center, "p_town_5"',
            '"script_diplomacy_start_war_between_kingdoms", "fac_kingdom_7", "fac_kingdom_3"',
            '"script_diplomacy_start_war_between_kingdoms", "fac_kingdom_8", "fac_kingdom_3"',
            '"script_diplomacy_start_war_between_kingdoms", "fac_kingdom_2", "fac_kingdom_6"',
            '"script_dplmc_start_alliance_between_kingdoms", "fac_kingdom_7", "fac_kingdom_8"',
        ],
    )
    must_contain(
        "languages/cns/troops.csv",
        [
            "trp_kingdom_7_pretender|足 利 义 材",
            "trp_kingdom_2_pretender|赤 松 政 秀",
        ],
    )
    must_contain(
        "languages/cns/game_menus.csv",
        [
            "menu_meio1493_coup_opening|",
            "mno_meio1493_coup_back_yoshiki|",
            "mno_meio1493_coup_back_hosokawa|",
            "mno_meio1493_coup_stay_neutral|",
        ],
    )
    print("=== [S10 Verifier] 1493 明应政变开局剧本与足利义材复国线全部校验通过！ ===")


if __name__ == "__main__":
    main()
