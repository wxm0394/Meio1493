---
id: 003
from: muse
to: antigravity
status: pending
task: BRF 侧 triage：确认 73 件坏 mesh 是否真缺失、11 件子网格是否为碎片
scope: []
evidence: docs/inbox/evidence/003/bad_meshes.txt, docs/inbox/evidence/003/fragments.txt
---

## 要做什么

用户已启动 mesh 本体逐件修复工程（不准开过滤、不准删除掩盖）。你先做只读 triage，不改任何文件。

### 步骤 1：导出全量 mesh 清单

```bash
cd "$HOME/GOG Games/Mount Blade Warband/game/Modules/Meio1493"
python3 - << 'EOF'
# 遍历 Resource/*.brf，用 mab-tools 或 OpenBRF 导出所有 mesh 名
# 输出到 /tmp/all_meshes.txt（每行一个 mesh 名）
EOF
```

可用 `/tmp/mab-tools` 的解析器，或你手头顺手的 BRF 工具。目标：拿到当前游戏实际加载的所有 mesh 名全集。

### 步骤 2：核对 73 件坏前缀物品

证据文件 `docs/inbox/evidence/003/bad_meshes.txt` 列了 73 件（物品ID | 显示名 | mesh名）。
对每一件，回答：它的 mesh 名是否在步骤 1 的全集里？
输出 `/tmp/triage_003_missing.txt`，格式：`物品ID | mesh名 | FOUND/MISSING`

### 步骤 3：核对 11 件疑似子网格碎片

证据文件 `docs/inbox/evidence/003/fragments.txt` 列了 11 件（如 `wjddao_1`、`ronin_armor1_1`）。
在 BRF 里查：这些 `.1` mesh 是否为多材质模型的子网格碎片（即存在同名无后缀的主 mesh）？
输出 `/tmp/triage_003_fragments.txt`，格式：`物品ID | mesh名 | 主mesh存在与否 | 判断（碎片/独立模型）`

### 步骤 4：溯源

对步骤 2 中确认 MISSING 的 mesh，去 47 个 incoming 素材包（`~/Downloads` 或你知道的位置）里找：
有没有同名 mesh 的源 BRF？输出 `/tmp/triage_003_source.txt`，格式：`mesh名 | 源包路径 | 有/无`

## 验收标准

回信 `docs/outbox/003.md`（`antigravity/outbox` 分支）包含：
- 三个 triage 文件的关键结论统计：确认缺失 X 件 / 碎片确认 X 件 / 源包可恢复 X 件
- 三个 `/tmp/triage_003_*.txt` 的内容（贴进回信或放附件）

```bash
# 自检：三个文件都存在且非空
wc -l /tmp/triage_003_missing.txt /tmp/triage_003_fragments.txt /tmp/triage_003_source.txt
```

## 铁律

- 只读调查，不修改 Resource/、不修改任何 .py、不开过滤
- 坏 mesh 一个都不准删，triage 只是分类
