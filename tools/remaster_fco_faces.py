#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/remaster_fco_faces.py
方案一：基于 FCO 原生 9 款贴图的同 UV 妆容与气质精制工具
1. 保持 FCO 官方高模 UV 展开 100% 不动，从物理根源上消除黑痕与拉扯。
2. 为 9 款女性贴图赋予差异化的角色定位、健康红润气色与唇部色彩，彻底打破“寺院尼姑素颜感”。
3. 输出高规格 DXT5 + 10 级 mipmaps DDS 贴图。
"""

import os
import shutil
import subprocess
import numpy as np
from PIL import Image
import scipy.ndimage as ndimage

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MOD_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "../.."))
TEX_DIR = os.path.join(MOD_DIR, "Textures")

H, W = 512, 512
yy, xx = np.indices((H, W), dtype=np.float32)

# 唇部掩膜 (中心 X=256, Y=276, 半径 rx=25, ry=24)
lip_d = ((xx - 256.0) / 25.0) ** 2 + ((yy - 276.0) / 24.0) ** 2
base_lip_mask = np.clip(1.0 - lip_d, 0.0, 1.0)
base_lip_mask = ndimage.gaussian_filter(base_lip_mask, sigma=2.5)

# 脸颊红晕掩膜 (左脸 X=208, Y=145; 右脸 X=304, Y=145, rx=36, ry=30)
chk_l = ((xx - 208.0) / 38.0) ** 2 + ((yy - 145.0) / 32.0) ** 2
chk_r = ((xx - 304.0) / 38.0) ** 2 + ((yy - 145.0) / 32.0) ** 2
base_chk_mask = np.clip(1.0 - chk_l, 0.0, 1.0) + np.clip(1.0 - chk_r, 0.0, 1.0)
base_chk_mask = np.clip(base_chk_mask, 0.0, 1.0)
base_chk_mask = ndimage.gaussian_filter(base_chk_mask, sigma=8.0)

# 9 款脸谱参数配置:
# (贴图名, 风格描述, 整体肤色微调[dR, dG, dB], 唇色微调[dR, dG, dB, strength], 腮红微调[dR, dG, dB, strength], 质感/噪点因子)
PRESETS = [
    {
        "name": "cokjanwomanfacemixed",
        "style": "和风姬武士 / 贵族少女 (樱花粉润、皓齿红唇)",
        "skin_adj": (6.0, 3.0, 4.0),
        "lip_adj": (42.0, -6.0, 15.0, 1.1),      # 樱花粉唇
        "chk_adj": (24.0, 6.0, 3.0, 1.0),        # 少女微醺腮红
        "contrast": 1.02,
    },
    {
        "name": "cokjanwomanfaceasian1",
        "style": "町家良家 / 温婉少妇 (温暖气色、豆沙朱红)",
        "skin_adj": (8.0, 4.0, 2.0),
        "lip_adj": (46.0, -2.0, 6.0, 1.15),      # 豆沙朱红唇
        "chk_adj": (26.0, 8.0, 2.0, 1.1),        # 苹果肌红润
        "contrast": 1.03,
    },
    {
        "name": "cokjanwomanfaceasian2",
        "style": "市井平民 / 活力民女 (日晒暖麦、珊瑚暖橙)",
        "skin_adj": (12.0, 6.0, -4.0),           # 阳光健康微暖色
        "lip_adj": (38.0, 10.0, -8.0, 1.05),     # 珊瑚暖橙唇
        "chk_adj": (28.0, 12.0, 0.0, 1.15),      # 日光微晕
        "contrast": 1.04,
    },
    {
        "name": "cokjanwomanfacebrown",
        "style": "海滨海女 / 山野猎女 (深金麦色、野性健康红润)",
        "skin_adj": (16.0, 8.0, -6.0),           # 深暖色日光透感
        "lip_adj": (32.0, 6.0, 4.0, 1.0),        # 饱满肉粉深唇
        "chk_adj": (30.0, 10.0, -2.0, 1.2),      # 强健红晕
        "contrast": 1.05,
    },
    {
        "name": "manfacenewasian1",
        "style": "女将 / 飒爽侍卫 (轮廓立体、血色裸唇)",
        "skin_adj": (4.0, 2.0, 1.0),
        "lip_adj": (28.0, 4.0, 2.0, 0.9),        # 沉稳自然血色裸唇
        "chk_adj": (15.0, 4.0, 1.0, 0.8),        # 微弱低调气色
        "contrast": 1.04,
    },
    {
        "name": "cokjanwomanfaceasian3",
        "style": "田园农女 / 朴实少女 (温暖麦香、蜜桃粉唇)",
        "skin_adj": (10.0, 6.0, -2.0),
        "lip_adj": (40.0, 4.0, 8.0, 1.1),        # 蜜桃粉唇
        "chk_adj": (25.0, 9.0, 1.0, 1.1),        # 朴素红润
        "contrast": 1.03,
    },
    {
        "name": "cokjanwomanfaceasian4",
        "style": "名门闺秀 / 茶道名媛 (凝脂透白、经典端庄朱砂红)",
        "skin_adj": (5.0, 3.0, 5.0),
        "lip_adj": (52.0, -10.0, 4.0, 1.25),     # 鲜明典雅朱砂红
        "chk_adj": (20.0, 4.0, 4.0, 0.95),       # 典雅微腮
        "contrast": 1.02,
    },
    {
        "name": "cokjanwomanfaceasian5",
        "style": "町人商女 / 灵动少女 (柔和蜜色、玫瑰红润)",
        "skin_adj": (9.0, 5.0, 0.0),
        "lip_adj": (44.0, -4.0, 12.0, 1.1),      # 玫瑰水红唇
        "chk_adj": (26.0, 7.0, 3.0, 1.05),       # 活泼红晕
        "contrast": 1.03,
    },
    {
        "name": "cokjanwomanfacemixed2",
        "style": "京都艺匠 / 典雅佳人 (凝润茜色、饱满柔美)",
        "skin_adj": (6.0, 4.0, 3.0),
        "lip_adj": (48.0, -6.0, 10.0, 1.2),      # 茜色饱满唇
        "chk_adj": (22.0, 5.0, 3.0, 1.0),        # 典雅红晕
        "contrast": 1.02,
    },
]

def remaster():
    print("=== [方案一] 开始执行 9 款 FCO 原生贴图同 UV 妆容重制 ===")
    for p in PRESETS:
        name = p["name"]
        dds_file = os.path.join(TEX_DIR, name + ".dds")
        backup_file = os.path.join(TEX_DIR, name + "_backup_clean.dds")
        if not os.path.exists(backup_file):
            shutil.copy2(dds_file, backup_file)
            print("  - [备份] 创建纯净原版备份: %s" % (name + "_backup_clean.dds"))

        # 从干净备份读取
        src_im = Image.open(backup_file).convert('RGBA')
        arr = np.array(src_im, dtype=np.float32)

        # 1. 对比度微调
        c = p["contrast"]
        mean_lum = 150.0
        arr[:, :, :3] = (arr[:, :, :3] - mean_lum) * c + mean_lum

        # 2. 基础肤色微调
        dr, dg, db = p["skin_adj"]
        arr[:, :, 0] += dr
        arr[:, :, 1] += dg
        arr[:, :, 2] += db

        # 3. 腮红图层叠加
        cr, cg, cb, c_strength = p["chk_adj"]
        chk_layer = base_chk_mask * c_strength
        arr[:, :, 0] += chk_layer * cr
        arr[:, :, 1] += chk_layer * cg
        arr[:, :, 2] += chk_layer * cb

        # 4. 唇部唇彩图层叠加
        lr, lg, lb, l_strength = p["lip_adj"]
        lip_layer = base_lip_mask * l_strength
        arr[:, :, 0] += lip_layer * lr
        arr[:, :, 1] += lip_layer * lg
        arr[:, :, 2] += lip_layer * lb

        # 5. 限制阈值并保存
        arr = np.clip(arr, 0.0, 255.0).astype(np.uint8)
        tmp_png = "/tmp/fco_remaster_%s.png" % name
        Image.fromarray(arr).save(tmp_png)

        # 6. 转码为标准 DXT5 带 mipmaps DDS
        cmd = ['convert', tmp_png, '-define', 'dds:compression=dxt5', '-define', 'dds:mipmaps=9', dds_file]
        subprocess.check_call(cmd)
        if os.path.exists(tmp_png):
            os.remove(tmp_png)

        print("  [OK] %-24s: %s" % (name, p["style"]))

    print("\n[SUCCESS] 全部 9 款女脸贴图重制完成！")

if __name__ == '__main__':
    remaster()
