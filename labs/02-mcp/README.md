# Lab 02 — MCP 工具层（W3）

**目标**：把「读」和「写」两类工具接进 MCP，写操作没有确认就必须失败。

## 交付
- `server.py`：FastMCP，5 个工具——`list_rooms` / `get_schedule` / `search_students`（读），`create_repair_ticket` / `book_room`（写）
- `systems.yaml`：系统 → 动作映射（参数 schema / `risk: read|write` / `confirm` / `idempotency_key`）
- 安全：密钥只读环境变量；日志脱敏；写操作 dry-run 预览 + `confirm=True` 才执行；审计写 `audit.jsonl`
- `tests/`：读正常 / 写未确认被拒 / 幂等键不重复写 / 审计完整
- `README.md` + 架构图 + 5 分钟 demo 录音（不入库）

## 验收
- 任意 MCP 客户端能发现并调用工具
- 未带 `confirm` 的写请求 100% 被拒
