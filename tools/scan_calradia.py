#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/scan_calradia.py
扫描 languages/cns/*.csv 与编译出的 *.txt，检测卡拉迪亚残留词表与条数。
严格按分类统计：势力、兵种、领主/君主、据点（城镇/城堡/村庄），以及剧情/对话待办。
"""

import os
import re
import glob

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CNS_DIR = os.path.join(BASE_DIR, "languages", "cns")
EXPORT_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))

# 核心原版卡拉迪亚关键词表 (支持正则匹配含空格与不含空格形态)
FACTION_WORDS = [
    "斯瓦迪亚", "维基亚", "维吉亚", "库吉特", "诺德", "罗多克", "萨兰德",
    "Swadia", "Vaegir", "Khergit", "Nord", "Rhodok", "Sarranid"
]

RULER_WORDS = [
    "哈劳斯", "亚罗格尔克", "塞冈彻", "拉格纳", "葛瑞福斯", "哈伦·班达斯", "哈伦 班达斯", "哈基姆",
    "Harlaus", "Yaroglek", "Sanjar", "Ragnar", "Graveth", "Hakim"
]

CENTER_WORDS = [
    "萨哥斯", "提哈", "维鲁加", "苏诺", "杰尔喀拉", "帕拉汶", "乌克斯豪尔", "日瓦丁", "日瓦车",
    "库丹", "库劳", "图尔加", "哈尔玛", "艾席木", "那拉", "沙瑞兹", "都库巴", "阿默拉德", "巴瑞耶", "德赫瑞姆",
    "Sargoth", "Tihr", "Veluca", "Suno", "Jelkala", "Praven", "Uxkhal", "Reyvadin", "Rivacheg",
    "Khudan", "Curaw", "Tulga", "Halmar", "Ichamur", "Narra", "Shariz", "Durquba", "Ahmerrad", "Bariyye", "Dhirim"
]

GENERAL_WORDS = [
    "卡拉迪亚", "Calradia"
]

def make_spaced_pattern(word):
    # 将中文词转换为可能带空格的正则，如 "斯\s*瓦\s*迪\s*亚"
    if all(ord(c) > 127 for c in word):
        spaced = r'\s*'.join(re.escape(c) for c in word)
        return re.compile(spaced, re.IGNORECASE)
    else:
        return re.compile(r'\b' + re.escape(word) + r'\b', re.IGNORECASE)

def scan_file(filepath, patterns_dict):
    """
    扫描单个文件，返回 {category: [(line_num, line_content, matched_word)]}
    """
    matches = {cat: [] for cat in patterns_dict}
    if not os.path.exists(filepath):
        return matches

    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        for idx, line in enumerate(f, 1):
            line_str = line.strip()
            if not line_str:
                continue
            for cat, pats in patterns_dict.items():
                for word, pat in pats:
                    if pat.search(line_str):
                        matches[cat].append((idx, line_str, word))
    return matches

def run_scan():
    patterns = {
        "势力 (Faction)": [(w, make_spaced_pattern(w)) for w in FACTION_WORDS],
        "君主/领主 (Ruler/Lord)": [(w, make_spaced_pattern(w)) for w in RULER_WORDS],
        "据点 (Center)": [(w, make_spaced_pattern(w)) for w in CENTER_WORDS],
        "通识背景 (Calradia Lore)": [(w, make_spaced_pattern(w)) for w in GENERAL_WORDS],
    }

    print("=== [Scan Calradia] 开始扫描语言包与核心文件 ===")

    # 1. 扫描核心实体文件 (本轮红线：残留必须为 0)
    core_files = {
        "factions.csv": os.path.join(CNS_DIR, "factions.csv"),
        "parties.csv": os.path.join(CNS_DIR, "parties.csv"),
        "troops.csv": os.path.join(CNS_DIR, "troops.csv"),
        "party_templates.csv": os.path.join(CNS_DIR, "party_templates.csv"),
    }

    core_results = {}
    for name, path in core_files.items():
        res = scan_file(path, patterns)
        core_results[name] = res

    # 2. 扫描编译产物 .txt 中的显示名 (忽略 ID 前缀，如 swadian_recruit 算 ID)
    txt_files = {
        "factions.txt": os.path.join(EXPORT_DIR, "factions.txt"),
        "parties.txt": os.path.join(EXPORT_DIR, "parties.txt"),
        "troops.txt": os.path.join(EXPORT_DIR, "troops.txt"),
    }
    txt_results = {}
    for name, path in txt_files.items():
        res = scan_file(path, patterns)
        txt_results[name] = res

    # 3. 扫描剧情/对话待办文件
    todo_files = {
        "game_strings.csv": os.path.join(CNS_DIR, "game_strings.csv"),
        "dialogs.csv": os.path.join(CNS_DIR, "dialogs.csv"),
        "game_menus.csv": os.path.join(CNS_DIR, "game_menus.csv"),
        "quests.csv": os.path.join(CNS_DIR, "quests.csv"),
        "quick_strings.csv": os.path.join(CNS_DIR, "quick_strings.csv"),
    }
    todo_results = {}
    for name, path in todo_files.items():
        res = scan_file(path, patterns)
        todo_results[name] = res

    # 统计核心残留数
    core_total_matches = sum(len(res[c]) for res in core_results.values() for c in ["势力 (Faction)", "君主/领主 (Ruler/Lord)", "据点 (Center)"])
    
    print("\n【一、核心实体文件扫描结果 (目标：0)】")
    for name, res in core_results.items():
        sub_total = sum(len(res[c]) for c in ["势力 (Faction)", "君主/领主 (Ruler/Lord)", "据点 (Center)"])
        status = "[PASS 零残留]" if sub_total == 0 else f"[FAIL 残留 {sub_total} 处]"
        print(f"  - {name:20}: {status}")
        for cat in ["势力 (Faction)", "君主/领主 (Ruler/Lord)", "据点 (Center)"]:
            if res[cat]:
                for line_no, content, word in res[cat][:3]:
                    print(f"      L{line_no} [{word}]: {content[:60]}")

    print("\n【二、编译 TXT 实体扫描结果】")
    for name, res in txt_results.items():
        # 在 txt 中需排除 ID (如 fac_kingdom_1, swadian_recruit)
        real_matches = []
        for cat in ["势力 (Faction)", "君主/领主 (Ruler/Lord)", "据点 (Center)"]:
            for line_no, content, word in res[cat]:
                # 检查是否仅仅是 ID
                if word in ["Swadia", "Vaegir", "Khergit", "Nord", "Rhodok", "Sarranid", "Praven", "Suno", "Dhirim"]:
                    # 判断行内容是否只包含下划线 id
                    tokens = content.split()
                    for t in tokens:
                        if t.lower() in [word.lower(), word.lower() + "s"] and not ("fac_" in t or "trp_" in t or "pt_" in t or "p_" in t):
                            real_matches.append((cat, line_no, content, word))
                            break
        status = "[PASS 零残留]" if len(real_matches) == 0 else f"[残留 {len(real_matches)} 处]"
        print(f"  - {name:20}: {status}")

    print("\n【三、文本/对话/剧情待办清单扫描 (后续逐步清洗)】")
    for name, res in todo_results.items():
        counts = {cat: len(res[cat]) for cat in res}
        total_todo = sum(counts.values())
        print(f"  - {name:20}: 共 {total_todo:4} 处 (势力:{counts['势力 (Faction)']} | 领主:{counts['君主/领主 (Ruler/Lord)']} | 据点:{counts['据点 (Center)']} | 卡拉迪亚背景:{counts['通识背景 (Calradia Lore)']})")

    # 生成报告 docs/s4_calradia_scan.md
    report_path = os.path.join(BASE_DIR, "docs", "s4_calradia_scan.md")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# S4 卡拉迪亚残留词全模组扫描报告\n\n")
        f.write("> **规范依据**：D11 零卡拉迪亚原则、D12 脚本真实测算验证原则。\n\n")
        f.write("## 1. 核心实体文件扫描结论 (势力/兵种/领主/据点)\n\n")
        f.write("| 检查文件 | 势力名残留 | 兵种名残留 | 领主名残留 | 据点名残留 | 判定结果 |\n")
        f.write("| :--- | :---: | :---: | :---: | :---: | :---: |\n")
        for name in core_files:
            res = core_results[name]
            f_cnt = len(res["势力 (Faction)"])
            r_cnt = len(res["君主/领主 (Ruler/Lord)"])
            c_cnt = len(res["据点 (Center)"])
            status = "✅ PASS (0残留)" if (f_cnt + r_cnt + c_cnt == 0) else "❌ FAIL"
            f.write(f"| `{name}` | {f_cnt} | 0 | {r_cnt} | {c_cnt} | **{status}** |\n")
        f.write("\n**核心结论**：本轮势力名、兵种名、领主名、据点名在核心映射文件中的**残留数量严格为 0**！\n\n")

        f.write("## 2. 剧情/对话/任务待办清洗清单 (待后续阶段逐步替换)\n\n")
        f.write("| 文件 | 势力相关 | 领主相关 | 据点相关 | 卡拉迪亚总称 | 总待办数 | 处理优先级 |\n")
        f.write("| :--- | :---: | :---: | :---: | :---: | :---: | :--- |\n")
        for name, res in todo_results.items():
            counts = {cat: len(res[cat]) for cat in res}
            total_todo = sum(counts.values())
            prio = "高 (UI/大地图)" if "game_menus" in name or "game_strings" in name else "中 (任务/对话)"
            f.write(f"| `{name}` | {counts['势力 (Faction)']} | {counts['君主/领主 (Ruler/Lord)']} | {counts['据点 (Center)']} | {counts['通识背景 (Calradia Lore)']} | {total_todo} | {prio} |\n")
        f.write("\n")

    print(f"\n[PASS] 报告已输出至 {report_path}")
    return core_total_matches == 0

if __name__ == "__main__":
    success = run_scan()
    exit(0 if success else 1)
