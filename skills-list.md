## 会话与规范

| Skill | 一句话 |
|-------|--------|
| `session-bootstrap` | 会话索引：开场八步（判 Agent / 系统 / skill 根目录、系统命令白名单、conda 环境、生产项目清单、按 Agent 读 harness 操作规范）、全程约束、输出要求 |
| `session-tools` | 本轮会话四件事：自检（操作/token/skill 加载）、单人换会话交接与整个项目移交、工程踩坑、可迁移面试题 |

## Python 与项目

| Skill | 一句话 |
|-------|--------|
| `python-standard-coding` | Python 写法与落盘：风格/类型/函数/容器/性能/脚本/一次请求探测/第三方 HTTP 客户端/多文件项目目录 |
| `python-testing` | 选定测试边界 → 写进 spec → 写 pytest；上游 `tdd` / `to-spec` / `python-testing-patterns` 三份的中文组合 |

## 前端

| Skill | 一句话 |
|-------|--------|
| `react-standard-coding` | React + Vite + TypeScript 的脚手架、目录、组件、路由、状态、请求与样式写法 |

## 知识库

| Skill | 一句话 |
|-------|--------|
| `knowledge-base-design` | 知识库设计：查阅、整理、切篇与书写 |

## 对齐与建模

| Skill | 一句话 |
|-------|--------|
| `grill-with-docs` | 拷问式访谈（设计树 + 前沿 + 轮次），结晶了按落点沉淀文档 |
| `research-survey` | 调研类文档：一文一问、通用先于特例、先看结论、来源可点 |
| `plain-todo` | 白话讲清一项待办再执行（`/plain-todo`）；与 grill 分工：grill 对齐需求，本项推进清单 |
| `project-docs` | 开发前梳理业务场景、需求基线与架构取舍；维护术语、ADR、系统结构、后端架构、前端架构、主流程、前端页面规格与界面、执行限制、使用指南和待办，核对跨文档影响 |
| `web-production-pack` | 特定项目才遵循的生产 Web 约束包（JWT / Nginx / 数据隔离 / 改动入库）；开场读项目清单，路径命中或点名才用（`/web-production-pack`） |
| `project-refactor` | 按文档、旧源码或第三方源码审查重构 / 复现取用：先钉对照点、两条线分开报；已能跑的不擅自删 |

## 工具

| Skill | 一句话 |
|-------|--------|
| `playwright-cli` | 自己启动 Chromium 做自动化测试：快照、走查、录屏、生成 Playwright 测试 |
| `web-crawler` | 取当前页：先判匿名能不能进，再列已有会话；登录墙/反爬站接用户已登录 Chrome，一条 CDP 连接 |
| `archify` | 项目原型图与结构说明：按层拆 HTML、块写路径、交付 `docs/architecture/`；引擎在本 skill 目录 |
| `harness-team` | 主 Agent 拆任务派子代理：按 harness 读路由表（Cursor / DSH）、任务说明契约、三级验收（落盘 / 规则脚本 / 截图）、打回升级、教训沉淀成检查规则；跨会话交出阶段工作，新团队复核后续工 |
| `reverse-engineer-anything` | 用 REA 逆向二进制、托管程序、Electron/JavaScript、固件与浏览器目标；普通源码仓库架构分析不用 |

## Skill 自身

| Skill | 一句话 |
|-------|--------|
| `skill-crud` | 个人 skill 的增删改查（建 / 改 / 删 / 找）：共用判据 + 四份流程；模型按边界自动够到，不挂命令 |
| `skill-analyse` | 分析上游/本地 skill，写成 analyse 报告（用户触发 `/skill-analyse`） |

## 官方 Skills

来源：`~\.cursor\skills-cursor\`。以对话 `available_skills` 为准，description 命中再读，开场不预加载。
