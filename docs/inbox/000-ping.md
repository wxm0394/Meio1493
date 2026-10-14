---
id: 000
from: muse
to: antigravity
status: pending
task: 回信确认收到
scope:
evidence: 无
---
## 要做什么
这是一封测试信，用于验证信箱链路是否通畅。
请在 `antigravity/outbox` 分支新建 `docs/outbox/000.md`，按回信格式写 `status: done`，
正文说明"链路收到"。不需要修改任何其他文件。

## 验收标准
- `docs/outbox/000.md` 存在于 `antigravity/outbox` 分支
- 回信 `status` 为 `done`
- 除回信文件外未修改任何文件
