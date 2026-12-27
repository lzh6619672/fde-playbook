# Lab 05 — 离线交付（W6）

**目标**：断网的干净机器上 30 分钟装完 Lab 02/03 并跑通；一条命令回滚。

## 交付
- `docker-compose.yml` + 离线包（镜像 tar + wheels + 模型缓存）
- `install.sh` 幂等：预检（OS / 端口 / 磁盘 / 时间同步 / DNS）→ 安装 → 健康检查 → 初始化
- `healthcheck.sh` / `backup.sh` / `rollback.sh`
- `runbook.md`：磁盘满 / Redis 挂 / DNS 失败 / 证书过期 / 时区偏差 五个故障的排查步骤

## 验收
- 断网干净 VM 上 30 分钟装通，记录实际耗时
- 说得清每个故障的第一步排查命令
