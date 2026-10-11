#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
把 Resource/ 里所有未注册的 BRF 加到 module.ini
用法: python3 register_brfs.py
"""
from pathlib import Path

MOD = Path("/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Meio1493")
INI = MOD / "module.ini"
RES = MOD / "Resource"

# 已注册的
registered = set()
for line in INI.read_text(encoding="utf-8", errors="ignore").splitlines():
    line = line.strip()
    if line.startswith("load_mod_resource"):
        parts = line.split("=", 1)
        if len(parts) == 2:
            registered.add(parts[1].strip().lower())

# Resource 里所有的 brf
all_brfs = sorted([p.name for p in RES.glob("*.brf")])
new_brfs = [b for b in all_brfs if b.lower() not in registered]

print(f"已注册: {len(registered)}, Resource 中: {len(all_brfs)}, 新增: {len(new_brfs)}")

if not new_brfs:
    print("没有新增，无需修改")
    exit(0)

# 备份
import shutil, datetime
bak = INI.with_suffix(f".ini.bak.{datetime.datetime.now():%Y%m%d_%H%M%S}")
shutil.copy(INI, bak)
print(f"已备份到: {bak.name}")

# 追加（注意：load_mod_resource 的值不带 .brf 后缀，游戏会自动加）
with open(INI, "a", encoding="utf-8") as f:
    f.write("\n# === MEIO1493 INCOMING TEST RESOURCES (auto-generated) ===\n")
    for b in new_brfs:
        # 去掉 .brf 后缀
        name_without_ext = b[:-4] if b.lower().endswith('.brf') else b
        f.write(f"load_mod_resource = {name_without_ext}\n")
    f.write("# === END INCOMING TEST ===\n")

print(f"已追加 {len(new_brfs)} 条 load_mod_resource")
