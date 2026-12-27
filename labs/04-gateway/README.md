# Lab 04 — 多协议 LLM 网关（W5）

**目标**：一个 OpenAI 兼容端点，背后两个 provider，配额、限流、切换、审计俱全。

## 交付
- `app.py`：`POST /v1/chat/completions`，SSE 流式 + 中断处理，tool call 透传
- `quota.py`：租户 / 用户 × 日 / 月 / 总量原子计数，超限 429；RPM 限流
- `router.py`：主 429/5xx 切备、超时、熔断、请求 ID 贯穿
- 防重放（nonce + timestamp + 签名）+ 审计日志
- `tests/`：主 429→备成功 / 配额耗尽→429 / 流式中断可恢复 / 审计字段完整
- `loadtest/report.md`：50 并发 × 10 分钟，p50 / p95 / 错误率 / 估算成本

## 验收
- 压测报告有真实数字
- 能画出：鉴权 → 配额 → 路由 → 上游 → 流式回传 → 审计 整条链路
