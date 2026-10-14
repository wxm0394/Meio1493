# [作废 2026-10-14] 本信任务已由 Argon 直接交付成品，无需执行

Argon 交付 d2026_fixed_bundle.tar.gz：4647 条映射表 + fix_d2026_qstrings.py + 12 个 d2026 文件
（4177 处 @ 1:1 复原 + 警长对话修复），已由 Muse 验收并合入 PR #6。

---

---
id: 001
from: muse
to: antigravity
status: pending
task: 生成 quick_strings 错位映射表
scope:
evidence: 无
---
## 要做什么
在你的 Kali 本机运行下面的 Python3 脚本。输入是底座编译目录的 quick_strings.txt
（`Modules/Dickplomacy Reloaded2026/quick_strings.txt`，绝对路径一般为
`/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Dickplomacy Reloaded2026/quick_strings.txt`；
如果找不到，用 find 定位后改 src 路径）。

脚本用反编译器的新旧两种解析方式，生成"错位文本 → 正确文本"映射表：

```python
import json
src = "/home/wxm/GOG Games/Mount Blade Warband/game/Modules/Dickplomacy Reloaded2026/quick_strings.txt"
buggy = []
with open(src, encoding="utf-8", errors="replace") as f:
    for l in f:
        p = l.strip().split(None, 1)
        if len(p) == 2:
            buggy.append(p[1])
        elif p:
            buggy.append(p[0])
true = buggy[1:]
pairs = []
seen = {}
dups = []
for i in range(len(true)):
    b, t = buggy[i], true[i]
    pairs.append(["@" + b, "@" + t])
    if b in seen:
        dups.append(b)
    else:
        seen[b] = True
print("buggy:", len(buggy), "true:", len(true), "pairs:", len(pairs), "dups:", len(set(dups)))
with open("/tmp/qstr_mapping.json", "w", encoding="utf-8") as f:
    json.dump({"pairs": pairs, "dups": sorted(set(dups))}, f, ensure_ascii=False)
```

把 `/tmp/qstr_mapping.json` 复制为 `docs/outbox/001-mapping.json`，
与回信 `docs/outbox/001.md` 一起 push 到 `antigravity/outbox` 分支。

注意：如果 dups 数量异常大（>50），很可能是文件编码问题，在回信里说明，不要硬交。

## 验收标准
- `docs/outbox/001-mapping.json` 存在于 `antigravity/outbox` 分支，含 pairs 与 dups
- `docs/outbox/001.md` 回信 `status: done`，正文给出 buggy/true/pairs/dups 四个数字
- 未修改仓库其他文件
