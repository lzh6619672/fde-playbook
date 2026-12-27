# Lab 03 — 权限感知 RAG + 评测（W4）

**目标**：交出一份 `eval/report.md`——hit@3、拒答正确率、**越权泄露率 = 0**。

## 交付
- `data/corpus/`：50-100 篇合成校园制度文档，元数据 `school / role_allow / sensitivity / doc_id`
- `rag/`：分块（512 tokens、重叠 64）、BM25 + 向量 + RRF、ACL pre-filter、强制引用 `[doc_id#chunk]`、无证据固定拒答
- `eval/cases.jsonl`：50 条（30 可答 / 10 无答案 / 10 权限外）
- `eval/report.md`：指标 + 失败样例 + 原因分析 + 下一轮改进

## 验收
- `python -m eval.run` 可复现
- 越权泄露率 = 0
- 说得出：为什么必须 pre-filter；LLM judge 怎么校准；泄露率不为 0 为什么是阻断项
