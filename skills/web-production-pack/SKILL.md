---
name: web-production-pack
description: >
  特定项目才遵循的生产 Web 约束包：JWT 双 Token、Nginx 统一入口、
  功能数据隔离、旁路缓存、对象存储、异步任务状态、容器与上云清单，
  以及改动入库（短分支 / 直推基准分支 / 中文说明）。
  开场已读工作区生产项目清单；本轮路径落在清单目录下时用。
  仓库里 AGENTS.md 写明遵循本包、用户说按这套生产 Web 规范 / 双 Token /
  Nginx 反代标准 / 功能数据隔离、或手打 /web-production-pack 时也用。
  个人项目、脚本、调研服务、技能仓库、只说「加个登录」或「要上线」
  但未点名本包、且路径不在清单内时不用。
  命令：/web-production-pack —— 特定项目的生产 Web 约束包
---

# 生产 Web 择入包

路径不在开场清单里、仓库里也未点名、用户也未点名 → 当本文件不存在。编码风格、测试、目录仍走已有的 Python / React / 项目文档规范。

**清单**：事实源是 `scripts/_meta/projects.json` 的 `roots`（相对 `.env` 的 `WORKSPACE_ROOT`，不写盘符）。开场第 7 步已读则本轮不重读。增删适用项目只改那份文件。本轮要改的文件路径跟 `WORKSPACE_ROOT` + 各 `roots` 做前缀匹配。

择入写法：目标仓库 `AGENTS.md` 只写一行点名，不抄本包正文。清单外的项目仍可靠这一行套上本包。

```md
这个项目遵循生产 Web 择入包（web-production-pack）。
```

## 何时用 / 何时不用

**用**：本轮路径落在开场已读的 `roots` 下；仓库里 `AGENTS.md` 点名本包；用户点名「这套生产 Web 规范 / 双 Token / Nginx 反代标准 / 功能数据隔离」；手打 `/web-production-pack`。

**不用**：清单外的个人仓库、技能仓库、笔记库、脚本、调研用的最小服务；只说「加个登录」或「要上线」但未点名本包、路径也不在清单里。密钥不进 git、破坏性 SQL 先确认——开场约束已经管，不在本包重复。

完成标准：未命中则本轮不按本包改代码、不按本包做 Git 入库；已命中则「认场景」里点到的每一块都按对应文件做完。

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
| 提交、开短分支、合进基准分支、删短分支、写说明 | [references/git.md](./references/git.md) |

带「何时读」的 reference 只在条件满足时读。
