#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一键解压 incoming/opensource 所有素材包
用法: python3 extract_incoming.py
BRF -> ../../Resource/  (即 Meio1493/Resource/)
DDS -> ../../Textures/  (即 Meio1493/Textures/)
"""
import os
import sys
from pathlib import Path

try:
    import rarfile
    rarfile.UNRAR_TOOL = "/tmp/rar/unrar"  # 如有 unrar 二进制可指定
    HAS_RAR = True
except ImportError:
    HAS_RAR = False
    print("警告: 未安装 rarfile，rar 包将跳过 (pip install rarfile)")

import zipfile

try:
    import py7zr
    HAS_7Z = True
except ImportError:
    HAS_7Z = False
    print("警告: 未安装 py7zr，7z 包将跳过 (pip install py7zr)")

BASE = Path(__file__).parent
# 游戏目录的 Resource/Textures（源码在 Meio1493_source/，游戏在上一级的 Meio1493/）
OUT_R = BASE / "../../../Resource"
OUT_T = BASE / "../../../Textures"
OUT_R.mkdir(parents=True, exist_ok=True)
OUT_T.mkdir(parents=True, exist_ok=True)

count_r, count_t = 0, 0
seen = set()

def save(name, data):
    global count_r, count_t
    base = Path(name).name
    if base in seen or not base:
        return
    seen.add(base)
    nl = name.lower()
    if nl.endswith('.brf'):
        (OUT_R / base).write_bytes(data)
        count_r += 1
    elif nl.endswith('.dds'):
        (OUT_T / base).write_bytes(data)
        count_t += 1
    elif nl.endswith('.sco'):
        # 场景文件也拷到 Resource
        (OUT_R / base).write_bytes(data)
        count_r += 1

def process(p):
    suf = p.suffix.lower()
    # 先尝试 zip (有些 7z 伪装成 zip)
    if suf == '.zip':
        try:
            with zipfile.ZipFile(p) as zf:
                for info in zf.infolist():
                    if not info.is_dir():
                        save(info.filename, zf.read(info.filename))
            return
        except zipfile.BadZipFile:
            pass  # 掉到 7z 处理
    if suf == '.7z' or suf == '.zip':
        if not HAS_7Z:
            print(f"  跳过 (无py7zr): {p.name}")
            return
        with py7zr.SevenZipFile(p, mode='r') as zf:
            for name in zf.getnames():
                try:
                    data = zf.read([name])[name].read()
                    save(name, data)
                except:
                    pass
        return
    if suf == '.rar':
        if not HAS_RAR:
            print(f"  跳过 (无rarfile): {p.name}")
            return
        with rarfile.RarFile(p) as rf:
            for info in rf.infolist():
                if info.is_dir():
                    continue
                try:
                    save(info.filename, rf.read(info.filename))
                except:
                    pass

n = 0
for root, dirs, files in os.walk(BASE):
    # 跳过千里1.8 (已是解压状态，单独处理)
    if '千里1.8' in root:
        continue
    for f in files:
        p = Path(root) / f
        if p.suffix.lower() in ('.rar', '.zip', '.7z'):
            n += 1
            print(f"[{n}] {p.relative_to(BASE)}")
            try:
                process(p)
            except Exception as e:
                print(f"  失败: {e}")

# 千里1.8 直接拷贝
import shutil
for f in (BASE / "千里1.8/Resource").glob("*.brf"):
    if f.name not in seen:
        shutil.copy(f, OUT_R / f.name); seen.add(f.name); count_r += 1
for f in (BASE / "千里1.8/Textures").glob("*.dds"):
    if f.name not in seen:
        shutil.copy(f, OUT_T / f.name); seen.add(f.name); count_t += 1

print(f"\n完成: BRF/SCO={count_r}, DDS={count_t}")
print(f"Resource -> {OUT_R}")
print(f"Textures -> {OUT_T}")
