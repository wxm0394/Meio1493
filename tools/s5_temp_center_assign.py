# -*- coding: utf-8 -*-
# S5 骨架测试用临时据点分配脚本（2026-10-11）
# D17：正式据点分配待地图选定，此脚本仅用于骨架测试，单独提交，不进正式版
# 用法：用户本地测试时手动运行，或作为临时补丁

# 临时分配方案（测试用）：
# - K8（畠山总州家）：分配 1 个测试村
# - K9（尼子）：分配 1 个测试村
# 正式版需按史实重新分配

TEMP_CENTER_ASSIGNMENTS = [
    # (center_id, faction_id)
    # 注意：实际测试时需替换为真实存在的 center ID
    # 此处为占位，待用户根据实际地图填写
]

def apply_temp_assignments():
    """
    临时据点分配（测试用）
    实际执行需在游戏内通过作弊菜单或脚本手动分配
    """
    print("=" * 60)
    print("S5 骨架测试：临时据点分配")
    print("=" * 60)
    print()
    print("K8（畠山总州家）和 K9（尼子）当前无据点。")
    print("测试时请手动分配：")
    print("  1. 进游戏后开作弊菜单")
    print("  2. 用 'camp > take over center' 或类似功能")
    print("  3. 给 K8、K9 各分配 1-2 个村/镇用于测试")
    print()
    print("正式据点分配待 D17（地图选定后）再做。")
    print("=" * 60)

if __name__ == "__main__":
    apply_temp_assignments()
