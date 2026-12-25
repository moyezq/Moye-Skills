---
name: session-tools
description: >
  本轮会话自检、单人换会话交接、整个项目移交、工程踩坑记录与面试题提取。
  用户要求统计操作或 token、检查 skill 加载、换会话继续工作、交接整个项目、
  记录工程事故或提取面试问答时使用。不负责跨会话团队阶段交接。
---

# 会话工具

四件事各一份细则。先认场景，再只读对应那一份。

## 认场景

跨会话把当前阶段交给下一团队，或接手上一团队的阶段工作 → 走 `harness-team` 的团队交接，不套用下表两种交接模板。

| 情形 | 读 |
|---|---|
| 自检本轮操作 / token / skill 加载 | `references/audit.md` |
| 写会话交接，或从上个会话的交接接续 | `references/handoff.md` |
| 写项目交接文档（写给接手人） | `references/project-handover.md` |
| 记这个项目踩过的工程坑 | `references/engineering.md` |
| 本轮经历 → 可迁移面试题 | `references/interview.md` |

完成标准：已说出是哪一件，且已 Read 上表对应文件；没有用本文件代替那几份执行。

## 何时不用

- 新对话开场、全程硬约束 → 会话索引（禁止改它）
- 分析上游/本地 skill、写 analyse 报告 → skill 分析报告
- 记这个项目决策/术语/目标结构 → 写 `CONTEXT.md` / `docs/adr.md` / `docs/system-draft.md` / `docs/backend-architecture.md` / `docs/frontend-architecture.md` / `DESIGN.md`
- 项目需要记页面结构、入口与走法或模块总览 → 写 `docs/system-draft.md`
- 写笔记库 → 知识库文档
