# Moye-Skills

一套个人向的 Agent Skill 库：把「怎么判断、怎么做」写成可复用规范，Cursor / dsh / Codex 共用一份正文。

Markdown 为主，部分能力按需依赖 Python、Node.js、浏览器与外部 MCP 工具。

## 页内目录

[项目介绍](#项目介绍) · [项目功能](#项目功能) · [不支持或需要额外条件](#不支持或需要额外条件) · [快速开始](#快速开始) · [怎么工作](#怎么工作) · [项目结构](#项目结构)

## 项目介绍

Agent Skill 是给 AI 读的规范：命中任务时它被读进上下文，替掉每次重讲一遍的口头约定。本仓把这些规范按作用域拆开，每份只管一层——会话怎么开场、代码怎么写、文档落在哪、需求怎么问清。

三端共用靠**目录联接**，不是拷贝：`setup.ps1` 把 Cursor / dsh / Codex 各自的个人 skills 目录指向本仓 `skills/`，所以只有一份正文，改一处三端同时生效。本仓以规范文档为主，随 skill 携带按需运行的辅助脚本；每个 skill 的工具与前置条件见下面的能力边界。

## 项目功能

- **多 Agent 共用一份规范**：开场、写法、文档与协作规矩写在同一份工作树，三端通过目录联接读取，不维护多份副本。
- **需求对齐与项目文档**：按轮次先问清目标、边界和落点，再把术语、ADR、目标架构、主流程与待办写进项目文档。
- **Python 与 React 开发规范**：覆盖文件落点、类型标注、函数与容器、环境依赖，以及 React + Vite + TypeScript 的目录、路由、状态与请求写法。
- **自动化测试与质量检查**：先选定测试边界，再把测试约定写进 spec；pytest 用例按成本区分自动执行与人工执行。
- **多角色团队协作与交接**：主 Agent 拆任务、派子代理、按三级验收收活，支持团队阶段交接与单人会话接续。
- **浏览器操作、调研与知识整理**：浏览器自动化测试、取当前登录页、结构可视化、调研文档与 Markdown 知识库整理。
- **Skill 管理与分析**：个人 skill 的增删改查、上游 skill 收编，以及给 skill 项目写 analyse 分析报告。

## 不支持或需要额外条件

- **Windows 安装脚本**：`setup.ps1` 用 PowerShell 创建目录联接；在 Linux / macOS 上需要手动建立指向 `skills/` 的符号链接。
- **Python 脚本能力**：校验、知识库辅助脚本等按需使用 Python；没有 Python 时这些脚本不能运行。
- **archify 出图**：需要 Node.js 18+，并随 skill 目录自带渲染器。
- **浏览器能力**：`playwright-cli` 需要可用的 `playwright-cli` 或 npm/npx，没有时只能按安装说明补装；`web-crawler` 需要可接入的 Chrome / Edge 和远程调试开关，接入用户已有浏览器时还要用户配合一次授权。
- **逆向分析**：`reverse-engineer-anything` 需要可用的 REA MCP 或按需安装 `rea-agents`；不同目标还需要对应分析引擎。
- **知识库**：`knowledge-base-design` 的今日笔记脚本要求 `.env` 配置 `NOTES_ROOT`，未配置时直接报缺键退出。
- **远端同步**：`.env` 可配 `GITHUB_PAT`；未配置时远端 fetch / pull / push 交用户终端执行。

## 快速开始

### Ⅰ 装上并跑通（必需，约 5 分钟）

```powershell
git clone git@github.com:moyezq/Moye-Skills.git
cd Moye-Skills
copy .env.example .env
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

`.env`（模板 [.env.example](.env.example)）必须填三个产品目录：`CURSOR_SKILLS`、`DSH_SKILLS`、`CODEX_SKILLS`；没装的产品留空，那一项会被跳过。

`setup.ps1` 把这三个目录做成指向本仓 `skills/` 的**目录联接**（同名目录已存在就先备份成 `<名字>.bak-<日期>`；联接指向别处则重建）。看到 `ok <产品目录> -> <本仓>\skills` 就是接上了，然后**重启 Cursor / dsh**——目录联接只在启动时读一次。

dsh 还附带一步：`DSH_SKILLS` 配了、且 `~/.dsh`（或 `$env:DSH_HOME`）存在时，脚本会把 [templates/dsh-agents.md](templates/dsh-agents.md) 写进 `~/.dsh/AGENTS.md`，内容是「默认用中文思考和回答」的语言偏好。该文件已存在时只追加这一段（带 `<!-- dsh-cn-language -->` 标记），重复跑不会重复追加；写不进去只打印一行 `skip`，不影响目录联接。

验收：新开一个对话，说一句招呼语，`session-bootstrap` 应按会话索引报出当前 Agent、系统和工作目录；问「这段 Python 函数怎么抽」时应触发 `python-standard-coding`。

### Ⅱ 配齐完整能力（让 Agent 自己填）

这些是「本机上有什么」的事实，不影响 Ⅰ 跑通；需要时开新会话让 Agent 探测后写入 `.env`：

- `GITHUB_PAT`：fine-grained PAT，权限 `Contents: Read and write`；配置后 dsh 会话可自行 fetch / pull / push。
- `NOTES_ROOT`：Markdown 笔记库根目录，供 `knowledge-base-design` 使用。
- `NPM_CACHE`：npx 缓存目录，供 `skill-crud` 取源脚本使用；未配时回落到 `WORKSPACE_ROOT` 下的 `.npm-cache`。
- `SKILLS_ROOT` / `WORKSPACE_ROOT`：本仓根 / 本仓所在目录；skill 正文不写死盘符与用户名，要用绝对路径就取这两个键。

### Ⅲ 试一次

1. 说一句纯招呼语（如「你好」）—— `session-bootstrap` 报出当前 Agent、系统、工作目录与仓库声明的命令。
2. 说「先问清楚再动手」—— `grill-with-docs` 按轮次提问，每轮只问当前前沿能答的。
3. 说「用浏览器把这一步点一遍」（CLI 自己开 Chromium 就能做完）—— `playwright-cli` 驱动测试浏览器并留下快照。
4. 说「看看这个已登录页上有什么」—— `web-crawler` 按当前 Agent 的浏览器规范处理。
5. 说「总结成面试题」—— `session-tools` 从本轮开发提取可迁移面试题。

触发靠各 skill 的 `description`：命中就读，没命中就直接点它的名字。完整命令清单从各 `SKILL.md` 的 `命令：` 尾巴提取，包含不进入模型目录的用户专用 skill（如 `/plain-todo`）。

## 怎么工作

- **一份正文，三端共用**：正文只有 `skills/` 一棵树；三端各自扫描个人 skills 目录，而三个目录都指向本仓 `skills/`——改一处三端同时生效。
- **触发靠 description，材料靠指针**：`description` 常驻在对话目录里，命中才读正文；正文只留每条路径都要的步骤，细则推到 `references/` 按需读。
- **选择与行为按需加载**：脚本与自动化验收按对应 skill 的规则执行；产品与业务最终验收由用户负责。
- **叫法与决策有落点**：规范名称进 `CONTEXT.md`，仍有效的为什么进 `docs/adr.md`，已废止的决策也收在 `docs/adr.md` 的「已废止」节。

## 项目结构

```text
Moye-Skills/
├── README.md          # 你正在读的这份
├── setup.ps1          # 把三端个人 skills 目录联接到本仓 skills/
├── templates/         # setup.ps1 写到 dsh 的语言偏好正文
├── .env.example       # 本机配置模板，复制成 .env 再填
├── skills/            # 工作树：skill 正文，三端共用
├── skills-list.md     # 薄索引：全部个人 skill，一行一个
├── CONTEXT.md         # 术语表：本系统特有叫法的规范名称
├── docs/              # 内部说明与决策沉淀，日常使用不必读
├── analyse/           # 按需生成的分析报告目录
└── preinstall/        # 按需生成的上游 skill 取源暂存区，等人审
```
