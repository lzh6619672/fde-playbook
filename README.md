# fde-playbook

面向 FDE（Forward Deployed Engineer）/ AI 交付工程师岗位的公开作品集：5 个可运行的小 Lab，覆盖客户现场最常被问到的五件事——**集成、工具层、权限与评测、网关、离线交付**。

> 状态：W1 脚手架已建，Lab 1-5 按 8 周计划逐步上线（见下方进度表）。

## 进度

| Lab | 主题 | 周 | 状态 |
|---|---|---|---|
| 01 | 集成客户端：分页 / 429 退避 / 令牌桶 / 脏数据规整 | W2 | 未开始 |
| 02 | MCP 工具层：只读 + 写确认 + 幂等 + 审计 | W3 | 未开始 |
| 03 | 权限感知 RAG + 评测（golden set / 拒答 / 越权泄露率） | W4 | 未开始 |
| 04 | 多协议 LLM 网关：配额 / 限流 / 主备切换 / SSE | W5 | 未开始 |
| 05 | 离线交付：compose + 幂等 install + 回滚 + runbook | W6 | 未开始 |

## 环境

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

## 目录

```
labs/01-integration/   异步分页客户端、令牌桶限流器、脏数据 CLI（W2）
labs/02-mcp/           MCP server、YAML 系统适配器、审计（W3）
labs/03-rag-eval/      权限感知 RAG、50 条评测集、eval/report.md（W4）
labs/04-gateway/       OpenAI 兼容网关、配额、压测报告（W5）
labs/05-offline/       离线包、install.sh / healthcheck.sh / rollback.sh、runbook（W6）
notes/                 每周复盘（notes/w01.md …）
```

## 每个 Lab 的完成标准

1. `README.md`：怎么跑、设计取舍、已知限制
2. 测试全绿（`pytest -q`）
3. 5 分钟讲解录音（本地保管，不入库）
