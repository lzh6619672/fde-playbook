# Lab 01 — 实用集成客户端（W2）

**目标**：一个像生产代码的 HTTP 客户端——会分页、会退避重试、会限流、脏数据不静默丢。

## 交付
- `client.py`：async 分页（cursor）、429 听 Retry-After、5xx 指数退避 + 抖动、4xx 不重试、最大重试、结构化日志
- `ratelimit.py`：async 令牌桶（支持并发、单调时钟）
- `normalize.py`：脏 JSON 规整 CLI（`user_id` 顶层/account/profile；金额多种写法；坏记录进 `rejects.jsonl` 带原因）
- `tests/`：MockTransport 模拟 429→200、两页 cursor、cursor 死循环、500 耗尽
- `README.md`：运行方式 / 3 个取舍 / 已知限制

## 验收
- `pytest -q` 全绿
- 60 分钟内能独立重写「分页 + 429 重试」
- 讲得清：为什么 4xx 不重试、为什么要抖动、为什么金额不用 float
