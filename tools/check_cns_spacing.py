#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/check_cns_spacing.py
依据 D16 规则，扫描 languages/cns/ 及 ../languages/cns/ 下所有 csv 文件中的显示字符串。
检查是否有相邻汉字之间无空格的违规行 (正则: [\u4e00-\u9fff][\u4e00-\u9fff])。
"""

import os
import glob
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL_CNS = os.path.join(BASE_DIR, "languages", "cns")
ROOT_CNS = os.path.abspath(os.path.join(BASE_DIR, "..", "languages", "cns"))

# 相邻汉字无空格匹配：两个连续 CJK 汉字
ADJACENT_CJK_PATTERN = re.compile(r"[\u4e00-\u9fff][\u4e00-\u9fff]")

def check_dir(dir_path):
    violations = []
    total_lines = 0
    if not os.path.exists(dir_path):
        return 0, []
    
    for csv_file in sorted(glob.glob(os.path.join(dir_path, "*.csv"))):
        fname = os.path.basename(csv_file)
        with open(csv_file, "r", encoding="utf-8-sig", errors="ignore") as f:
            for lineno, line in enumerate(f, 1):
                total_lines += 1
                line_clean = line.strip()
                if not line_clean:
                    continue
                if "|" in line_clean:
                    key, text = line_clean.split("|", 1)
                else:
                    key, text = "", line_clean
                
                m = ADJACENT_CJK_PATTERN.search(text)
                if m:
                    violations.append((fname, lineno, key, text, m.group(0)))
    return total_lines, violations

def check_all_cns():
    """供外部脚本调用的接口，返回 (bool, message)"""
    total_l, viol_l = check_dir(LOCAL_CNS)
    total_r, viol_r = check_dir(ROOT_CNS)
    total_viol = len(viol_l) + len(viol_r)
    if total_viol == 0:
        return True, f"[PASS] 中文间距校验 (D16) 通过：共扫描 {total_l + total_r} 行，0 违规。"
    else:
        return False, f"[FAIL] 中文间距校验 (D16) 失败：发现 {total_viol} 处违规行 (相邻汉字无空格)！"

def main():
    print("=== [Check CNS Spacing] 开始检查中文显示字符串汉字间距 (D16) ===")
    total_l, viol_l = check_dir(LOCAL_CNS)
    total_r, viol_r = check_dir(ROOT_CNS)

    print(f"Local CNS ({LOCAL_CNS}): 扫描 {total_l} 行，违规行数: {len(viol_l)}")
    print(f"Root CNS  ({ROOT_CNS}): 扫描 {total_r} 行，违规行数: {len(viol_r)}")

    all_viol = viol_l + viol_r
    if all_viol:
        print(f"\n[FAIL] 发现共 {len(all_viol)} 处违规行（相邻汉字无空格）样例 (最多贴10条):")
        for fn, ln, k, txt, matched in all_viol[:10]:
            print(f"  * [{fn}:{ln}] {k} -> {txt[:50]} (命中未加空格片段: '{matched}')")
        return 1
    else:
        print(f"\n[PASS] 全部 {total_l + total_r} 行汉字间距完全合规（违规数: 0）！")
        return 0

if __name__ == "__main__":
    sys.exit(main())
