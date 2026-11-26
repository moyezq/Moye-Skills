---
name: web-production-pack
description: >
  特定项目才遵循的生产 Web 约束包：JWT 双 Token、Nginx 统一入口、
  功能数据隔离、旁路缓存、对象存储、异步任务状态、容器与上云清单。
  仓内 AGENTS.md 写明遵循本包、用户说按这套生产 Web 规范 / 双 Token /
  Nginx 反代标准 / 功能数据隔离、或手打 /web-production-pack 时用。
  个人项目、脚本、调研服务、只说「加个登录」或「要上线」但未点名本包时不用。
  命令：/web-production-pack —— 特定项目的生产 Web 约束包
---

# 生产 Web 择入包

未点名就当本文件不存在。编码风格、测试、目录仍走已有的 Python / React / 项目文档规范。

择入写法：目标仓 `AGENTS.md` 只写一行点名，不抄本包正文。

```md
本仓遵循生产 Web 择入包（web-production-pack）。
```

## 何时用 / 何时不用

**用**：仓内 `AGENTS.md` 点名本包；用户点名「这套生产 Web 规范 / 双 Token / Nginx 反代标准 / 功能数据隔离」；手打 `/web-production-pack`。

**不用**：个人仓、脚本、调研用的最小服务；只说「加个登录」或「要上线」但未点名本包；未择入的 FastAPI / Vite。密钥不进 git、破坏性 SQL 先确认——开场约束已经管，不在本包重复。

完成标准：未点名则本轮不按本包改代码；已点名则命中「认场景」的每一块都按对应文件做完。

## 认场景

| 任务 | 读 |
|------|-----|
| JWT 双 Token、AT 只存内存、401 刷新 | [references/auth.md](./references/auth.md) |
| Nginx 路径分流、本地 compose 统一入口 | [references/gateway.md](./references/gateway.md) |
| 一功能一表、独立 API 前缀、统一响应信封 | [references/isolation.md](./references/isolation.md) |
| Cache Aside、TTL、降级 | [references/cache.md](./references/cache.md) |
| 私有对象存储、签名 URL | [references/storage.md](./references/storage.md) |
| 提交→等待→完成 的任务状态 | [references/async-task.md](./references/async-task.md) |
| 连接池心跳 | [references/db-connection.md](./references/db-connection.md) |
| 容器黑名单、上云清单 | [references/ops.md](./references/ops.md) |

带「何时读」的 reference 只在条件满足时读。
