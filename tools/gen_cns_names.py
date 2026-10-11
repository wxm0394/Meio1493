#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/gen_cns_names.py
依据实际配置装备，统一生成 module_troops.py 中的英文名单复数与 languages/cns/troops.csv 中的中文名。
保证：每行含 id、英文名、英文复数、中文名、实际装备摘要。不再手写。
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TROOPS_PY = os.path.join(BASE_DIR, "module_troops.py")
CSV_CNS_LOCAL = os.path.join(BASE_DIR, "languages", "cns", "troops.csv")
CSV_CNS_ROOT = os.path.abspath(os.path.join(BASE_DIR, "..", "languages", "cns", "troops.csv"))

def is_cjk(ch):
    """判断字符是否为中文字符 (CJK Unified Ideographs)。"""
    return "\u4e00" <= ch <= "\u9fff"

def spaced(text):
    """
    依 D16 规范，在中文显示字符串中相邻汉字之间插入单个空格。
    不处理英文/数字 ID、标点符号及 {s0}、{reg0} 等动态占位符。
    """
    if not text:
        return text
    res = []
    for i, ch in enumerate(text):
        res.append(ch)
        if i < len(text) - 1:
            next_ch = text[i + 1]
            if is_cjk(ch) and is_cjk(next_ch):
                res.append(" ")
    return "".join(res)

# 63 个兵种的精确规格表 [id, en_single, en_plural, cns_name, equip_summary]
TROOP_SPECS = [
    # 1. 六角家 (Swadian 树，10个兵种)
    ("swadian_recruit", "Rokkaku Ashigaru Recruit", "Rokkaku Ashigaru Recruits", "六角足轻新兵", "竹枪+木棒+粗布小袖+草鞋"),
    ("swadian_militia", "Rokkaku Yari Ashigaru", "Rokkaku Yari Ashigaru", "六角枪足轻", "袋枪+短刀+小袖+阵笠"),
    ("swadian_footman", "Rokkaku Nobushi Jizamurai", "Rokkaku Nobushi Jizamurai", "六角野伏地侍", "菊池长枪+太刀+草木腹卷+阵笠"),
    ("swadian_skirmisher", "Rokkaku Yumi Ashigaru", "Rokkaku Yumi Ashigaru", "六角弓足轻", "和弓+竹矢+腰刀+小袖+阵笠"),
    ("swadian_crossbowman", "Rokkaku Koga Thrower", "Rokkaku Koga Throwers", "六角甲贺飞刀乱波", "投掷飞刀+太刀+小袖+折乌帽子(无弩轻装)"),
    ("swadian_infantry", "Rokkaku Kannonji Spearman", "Rokkaku Kannonji Spearmen", "六角观音寺枪侍", "大身长枪+备前太刀+黑漆腹卷+阵笠"),
    ("swadian_sergeant", "Rokkaku Yari Phalanx Master", "Rokkaku Yari Phalanx Masters", "六角枪阵师范", "重装长身枪+名工太刀+大铠+筋兜"),
    ("swadian_sharpshooter", "Rokkaku Koga Jonin", "Rokkaku Koga Jonin", "六角甲贺上忍", "重和弓+强矢+太刀+黑腹卷+折乌帽子"),
    ("swadian_man_at_arms", "Rokkaku Veteran Samurai", "Rokkaku Veteran Samurai", "六角精锐马回", "太刀+大身枪+胴丸+筋兜+战马"),
    ("swadian_knight", "Rokkaku Hatamoto Master", "Rokkaku Hatamoto Masters", "六角旗本骑兵", "名工宝刀+野太刀+大身枪+大铠+龙纹战马"),

    # 2. 越中神保家 (Vaegir 树，10个兵种)
    ("vaegir_recruit", "Jinbo Ashigaru Recruit", "Jinbo Ashigaru Recruits", "神保足轻新兵", "竹枪+手斧+粗布小袖+草鞋"),
    ("vaegir_footman", "Jinbo Yari Ashigaru", "Jinbo Yari Ashigaru", "神保枪足轻", "袋枪+太刀+素白小袖+阵笠"),
    ("vaegir_skirmisher", "Hojozu Bowman", "Hojozu Bowmen", "放生津弓射手", "和弓+竹矢+短刀+小袖+阵笠"),
    ("vaegir_archer", "Hojozu Trained Bowman", "Hojozu Trained Bowmen", "放生津轻弓足轻", "重和弓+竹矢+腰刀+小袖+阵笠"),
    ("vaegir_veteran", "Jinbo Snow Infantry", "Jinbo Snow Infantry", "神保雪原步卒", "袋枪+手斧+素白腹卷+阵笠+防雪脚绊"),
    ("vaegir_infantry", "Jinbo Nagamaki Monk", "Jinbo Nagamaki Monks", "神保长卷阵僧", "大长卷+太刀+僧侣着物+白头巾"),
    ("vaegir_guard", "Jinbo Veteran Samurai", "Jinbo Veteran Samurai", "神保甲胄武士", "大身枪+太刀+绀青腹卷+筋兜"),
    ("vaegir_marksman", "Hojozu Master Archer", "Hojozu Master Archers", "放生津弓名人", "重和弓+黑羽强矢+名刀+绀青腹卷"),
    ("vaegir_horseman", "Hojozu Retainer", "Hojozu Retainers", "神保骑马随从", "袋枪+太刀+绀青小袖+战马"),
    ("vaegir_knight", "Hojozu Gokoshu Cavalry", "Hojozu Gokoshu Cavalry", "神保五御前骑兵", "名刀+大身枪+绀青大铠+鹿角战马"),

    # 3. 畠山家 (Khergit 树，6个兵种)
    ("khergit_tribesman", "Hatakeyama Ashigaru Recruit", "Hatakeyama Ashigaru Recruits", "畠山足轻新兵", "竹枪+木棒+粗布小袖+草鞋"),
    ("khergit_skirmisher", "Hatakeyama Yumi Ashigaru", "Hatakeyama Yumi Ashigaru", "畠山弓足轻", "和弓+竹矢+短刀+小袖+阵笠"),
    ("khergit_horseman", "Yusa Assault Samurai", "Yusa Assault Samurai", "游佐突击武士", "袋枪+太刀+黑腹卷+战马"),
    ("khergit_horse_archer", "Hatakeyama Tetsubo Monk", "Hatakeyama Tetsubo Monks", "畠山铁棒破甲僧兵", "狼牙棒+铁钉锤+太刀+僧袍+黑腹卷(无马钝器步兵)"),
    ("khergit_veteran_horse_archer", "Saika Elite Bowman", "Saika Elite Bowmen", "杂贺精锐弓众", "重和弓+强矢+太刀+黑腹卷+乌帽子(徒步强弓)"),
    ("khergit_lancer", "Hatakeyama Vanguard Master", "Hatakeyama Vanguard Masters", "畠山先锋骑兵", "袋枪+备前太刀+黑漆大铠+战马"),

    # 4. 越前朝仓家 (Nord 树，9个兵种)
    ("nord_recruit", "Asakura Ashigaru Recruit", "Asakura Ashigaru Recruits", "朝仓足轻新兵", "竹枪+木棒+粗布小袖+草笠"),
    ("nord_footman", "Asakura Yari Ashigaru", "Asakura Yari Ashigaru", "朝仓枪足轻", "袋枪+太刀+素白小袖+铁阵笠"),
    ("nord_trained_footman", "Asakura Jizamurai", "Asakura Jizamurai", "朝仓地侍步卒", "大身枪+太刀+褐黄腹卷+铁阵笠"),
    ("nord_warrior", "Asakura Tachi Group", "Asakura Tachi Groups", "朝仓刀番侍从", "太刀两柄+褐黄腹卷+立上乌帽子"),
    ("nord_veteran", "Ichijodani Hoko-shu", "Ichijodani Hoko-shu", "一乘谷奉公众", "大身枪+备前太刀+野太刀+金漆胴丸"),
    ("nord_champion", "Asakura Soteki Vanguard", "Asakura Soteki Vanguard", "朝仓宗滴精锐武士", "名工宝刀+野太刀+金漆大铠+大星筋兜"),
    ("nord_huntsman", "Asakura Yumi Ashigaru", "Asakura Yumi Ashigaru", "朝仓弓足轻", "和弓+竹矢+短刀+小袖+阵笠"),
    ("nord_archer", "Asakura Yumi Samurai", "Asakura Yumi Samurai", "朝仓弓武士", "重和弓+竹矢+太刀+金漆腹卷+阵笠"),
    ("nord_veteran_archer", "Ichijodani Master Bowman", "Ichijodani Master Bowmen", "一乘谷弓名人", "重和弓+雕翎强矢+太刀+金漆腹卷+乌帽子"),

    # 5. 周防大内家 (Rhodok 树，9个兵种)
    ("rhodok_tribesman", "Ouchi Ashigaru Recruit", "Ouchi Ashigaru Recruits", "大内足轻新兵", "竹枪+手斧+草绿小袖+竹笠"),
    ("rhodok_spearman", "Ouchi Yari Ashigaru", "Ouchi Yari Ashigaru", "大内枪足轻", "袋枪+太刀+草绿小袖+阵笠"),
    ("rhodok_trained_spearman", "Ouchi Keigo-shu Marine", "Ouchi Keigo-shu Marines", "大内警固水军众", "手斧+标枪+太刀+海贼皮甲+圆盾"),
    ("rhodok_veteran_spearman", "Ouchi Samurai", "Ouchi Samurai", "大内长枪侍", "大身枪+太刀+若草腹卷+铁阵笠"),
    ("rhodok_sergeant", "Ouchi Kango Elite Guard", "Ouchi Kango Elite Guards", "大内勘合严守众", "重装长枪+名工太刀+若草大铠+筋兜"),
    ("rhodok_crossbowman", "Ouchi Yumi Ashigaru", "Ouchi Yumi Ashigaru", "大内弓足轻", "和弓+竹矢+短刀+小袖+阵笠"),
    ("rhodok_trained_crossbowman", "Ouchi Yumi Samurai", "Ouchi Yumi Samurai", "大内弓武士", "重和弓+竹矢+太刀+若草腹卷+阵笠"),
    ("rhodok_veteran_crossbowman", "Ouchi Master Bowman", "Ouchi Master Bowmen", "大内弓名人", "重和弓+强矢+太刀+若草腹卷+立上乌帽子"),
    ("rhodok_sharpshooter", "Ouchi Sue Vanguard Cavalry", "Ouchi Sue Vanguard Cavalry", "大内陶氏先锋具装马回", "名工太刀+大身枪+若草大铠+龙纹战马(具装骑兵)"),

    # 6. 但马山名家 (Sarranid 树，10个兵种)
    ("sarranid_recruit", "Yamana Ashigaru Recruit", "Yamana Ashigaru Recruits", "山名足轻新兵", "竹枪+木棒+粗布小袖+草鞋"),
    ("sarranid_footman", "Yamana Yari Ashigaru", "Yamana Yari Ashigaru", "山名枪足轻", "袋枪+太刀+朱红小袖+铁阵笠"),
    ("sarranid_veteran_footman", "Tajima Jizamurai", "Tajima Jizamurai", "但马地侍步卒", "大身枪+太刀+朱红腹卷+阵笠"),
    ("sarranid_infantry", "Tajima Iron Shieldman", "Tajima Iron Shieldmen", "但马铁盾矿工众", "刺槌+鹤嘴镐+太刀+厚皮圆盾+朱头巾"),
    ("sarranid_guard", "Takeda Mountain Samurai", "Takeda Mountain Samurai", "山名山岳突击武士", "大身枪+太刀+绯红腹卷+一文字兜"),
    ("sarranid_skirmisher", "Inaba Huntsman Bowman", "Inaba Huntsman Bowmen", "因幡山野猎弓手", "粗木和弓+竹矢+短刀+小袖+阵笠"),
    ("sarranid_archer", "Inaba Trained Bowman", "Inaba Trained Bowmen", "因幡健斗弓足轻", "重和弓+竹矢+太刀+朱红腹卷+阵笠"),
    ("sarranid_master_archer", "Inaba Master Bowman", "Inaba Master Bowmen", "因幡弓名人", "重和弓+强矢+太刀+绯红腹卷+乌帽子"),
    ("sarranid_horseman", "Yamana Veteran Defender", "Yamana Veteran Defenders", "山名大盾步战重侍", "名刀+大身枪+塔盾+大铠(徒步大盾)"),
    ("sarranid_mamluke", "Yamana Pavise Shield Samurai", "Yamana Pavise Shield Samurai", "山名大盾长枪武士", "名工太刀+大身枪+重型塔盾+绯红大铠+筋兜(徒步坚城武士)"),

    # 7. 细川京兆家 (Hosokawa 树，9个兵种)
    ("hosokawa_ashigaru_recruit", "Hosokawa Ashigaru Recruit", "Hosokawa Ashigaru Recruits", "细川足轻新兵", "竹枪+粗布小袖+菅笠+草鞋"),
    ("hosokawa_ashigaru", "Hosokawa Ashigaru", "Hosokawa Ashigaru", "细川足轻", "袋枪+太刀+素白小袖+铁阵笠"),
    ("hosokawa_yari_ashigaru", "Hosokawa Yari Ashigaru", "Hosokawa Yari Ashigaru", "细川枪足轻", "袋枪+薙刀+太刀+细川紫绀腹卷+阵笠"),
    ("hosokawa_yumi_ashigaru", "Hosokawa Yumi Ashigaru", "Hosokawa Yumi Ashigaru", "细川弓足轻", "和弓+竹矢+太刀+素白小袖+阵笠"),
    ("hosokawa_samurai_retainer", "Hosokawa Samurai Retainer", "Hosokawa Samurai Retainers", "细川武士侍从", "太刀+薙刀+袋枪+细川紫绀腹卷+笠錏兜"),
    ("hosokawa_yumi_samurai", "Hosokawa Yumi Samurai", "Hosokawa Yumi Samurai", "细川弓武士", "重和弓+强矢+太刀+高贵直垂+紫绀腹卷+乌帽子"),
    ("hosokawa_samurai", "Hosokawa Samurai", "Hosokawa Samurai", "细川武士", "名工太刀+野太刀+薙刀+细川紫威大铠+紫漆筋兜"),
    ("hosokawa_master_bowman", "Hosokawa Master Bowman", "Hosokawa Master Bowmen", "细川弓名人", "名弓+强矢+太刀+细川紫威大铠+紫漆大星筋兜"),
    ("hosokawa_hatamoto_cavalry", "Hosokawa Hatamoto Cavalry", "Hosokawa Hatamoto Cavalry", "细川旗本骑兵", "名工宝刀+野太刀+薙刀+细川紫威大铠+紫漆大星筋兜+武士战马/鹿角战马"),
]

def update_module_troops():
    with open(TROOPS_PY, "r", encoding="utf-8") as f:
        content = f.read()

    changes = 0
    for tid, sname, pname, cname, equip in TROOP_SPECS:
        # 正则匹配形如: ["tid", "Old Single", "Old Plural",
        pattern = re.compile(r'(\[\"' + re.escape(tid) + r'\",\s*\")[^\"]+(\",\s*\")[^\"]+(\",)')
        m = pattern.search(content)
        if m:
            old_str = m.group(0)
            new_str = f'["{tid}", "{sname}", "{pname}",'
            if old_str != new_str:
                content = content[:m.start()] + new_str + content[m.end():]
                changes += 1

    with open(TROOPS_PY, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[module_troops.py] 更新完成，共修正 {changes} 处兵种英文名。")

def update_csv_files():
    spec_dict = {f"trp_{tid}": spaced(cname) for tid, sname, pname, cname, equip in TROOP_SPECS}
    spec_plural = {f"trp_{tid}_pl": spaced(f"{cname}们") for tid, sname, pname, cname, equip in TROOP_SPECS}

    for path in [CSV_CNS_LOCAL, CSV_CNS_ROOT]:
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8-sig") as f:
            lines = f.readlines()

        new_lines = []
        found_keys = set()
        for line in lines:
            parts = line.strip().split("|")
            if len(parts) == 2:
                key = parts[0]
                if key in spec_dict:
                    new_lines.append(f"{key}|{spec_dict[key]}\n")
                    found_keys.add(key)
                elif key in spec_plural:
                    new_lines.append(f"{key}|{spec_plural[key]}\n")
                    found_keys.add(key)
                else:
                    new_lines.append(f"{key}|{spaced(parts[1])}\n")
            else:
                new_lines.append(line)

        # 补齐未找到的条目
        for k, v in spec_dict.items():
            if k not in found_keys:
                new_lines.append(f"{k}|{v}\n")
        for k, v in spec_plural.items():
            if k not in found_keys:
                new_lines.append(f"{k}|{v}\n")

        with open(path, "w", encoding="utf-8-sig") as f:
            f.writelines(new_lines)
        print(f"[{os.path.basename(path)}] 兵种中文名称同步完成 (汉字空格化): {path}")

def regenerate_all_cns():
    """
    依照 D16 规则，重新生成所有已修改的 CSV 行：
    势力、兵种、领主、贵妇、据点、称号、援军。
    """
    print("[gen_cns_names] 正在重新生成所有日本化 CSV 行 (汉字间空格 D16)...")
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from apply_cns_japan import update_cns_csv
    update_cns_csv()
    update_csv_files()

def main():
    print(f"=== [gen_cns_names] 启动 63 兵种规格对齐与真实装备命名自动化 ===")
    update_module_troops()
    regenerate_all_cns()
    print("\n【4大典型错配兵种对照检查】:")
    for tid, sname, pname, cname, equip in TROOP_SPECS:
        if tid in ["swadian_crossbowman", "khergit_horse_archer", "sarranid_mamluke", "rhodok_sharpshooter"]:
            print(f"  * {tid:24} -> 英文: {sname:30} 中文: {spaced(cname):20} 实际装备: {equip}")

if __name__ == "__main__":
    main()
