---
name: project-docs
description: >
  项目文档。管仓库里 CONTEXT、adr.md、architecture.md、pipelines.md、system-draft.md、todo.md、README、AGENTS.md、DESIGN.md 什么时候建、什么时候读、什么时候改、什么时候必须照做。
  写或改根目录 README、用户嫌 README 难读时必读 README 人读写法。
  写或改 docs/system-draft.md、还没确定要哪些模块先搭框架时必读系统结构草稿写法。
  写或改 docs/todo.md、待办方向时必读 todo 写法。
  讨论术语、写目标架构、定这个项目给 AI 的规矩、改启动方式或 UI 规范时用。
  写代码若改了规范名称、决策、模块状态、主流程实现细节、端口入口或这个项目的禁令，同一轮改对应文件，不要攒着不改到下轮。
  触发词：项目文档、CONTEXT.md、ADR、architecture.md、pipelines.md、todo.md、待办、目标架构、系统结构草稿、模块目录位置、术语、使用指南。不是笔记库。需求未对齐时先做拷问式访谈。不要一决策一个 ADR 文件。可交互分析面板走官方 canvas。
---

# 项目文档

管仓库里给人、给 AI 看的文档：**什么时候建、读、改、必须照做**。术语一经落定就写下规范名称；难逆转的决策记 ADR；多模块项目动手前先写目标架构；主流程实现细节写 pipelines。

仅仅「读 CONTEXT.md 查词」不是本 skill；本 skill 管的是**改文档并让代码遵守它**。

## 何时用 / 何时不用

**用**：讨论术语；写或编辑下面「文档表」里的任何文件；多入口 / 多模块 / 对照实验环境动手前写目标架构；模块还没定时先搭系统结构草稿。项目里已有这些文件之一，且本轮代码改了规范名称、为什么、模块、启动方式、这个项目给 AI 的禁令或主流程实现细节。

**不用**：只读词、查定义；笔记库文；画结构图、调用链、数据流（走 `archify`）；写会话交接、项目交接、抽面试题、记工程踩坑（走 `session-tools`）。单文件脚本不必建目标架构文档和 UI 文档。

完成标准：本轮若改了某份文档所管的事，对应文件在同一轮已改。不把「下轮规范再改文档」当成完成。本轮写或改根目录 `README.md` → 已按 [README-FORMAT.md](./README-FORMAT.md) 过一遍；`docs/adr.md` → [ADR-FORMAT.md](./ADR-FORMAT.md)；`docs/architecture.md` → [ARCHITECTURE-FORMAT.md](./ARCHITECTURE-FORMAT.md)；`docs/system-draft.md` → [SYSTEM-DRAFT-FORMAT.md](./SYSTEM-DRAFT-FORMAT.md)。

## 文档表（先看这张表）

一份文档只回答一个问题。同一个问题出现在两处时，只改唯一的那一处。

| 文件 | 只回答这一个问题 | 何时建 | 何时改 | 不要 |
|---|---|---|---|---|
| `CONTEXT.md` | 这个东西在这个项目里叫什么 | 第一个本项目特有术语落定 | 规范名称定了，或代码让定义过时 | 实现细节、开关名、怎么跑 |
| `README.md` | 这是什么、怎么跑起来 | 第一条可跑通路径之后，或用户要使用指南 | 端口、入口脚本、环境、密钥注入、功能清单变了 | 当术语表或 `docs/` 索引用；贴配置表、端口表、路由表 |
| `AGENTS.md` | AI 在这个项目不许做什么、例外在哪 | 全局 skill 管不到的项目禁令出现 | 新禁令拍板；某类检查的目录位置定下来 | 抄全局 skill；没有例外建空文件 |
| `DESIGN.md` | 界面长什么样 | UI 超过单页问答，或用户要定视觉规范 | 设计 token 或基础交互变了 | 单页问答为「完整」建设计系统 |
| `docs/system-draft.md` | 系统大概由哪几块组成、前端大概哪些页面、后端大概哪些模块 | 模块还没定，先搭认知框架 | 想到新块、新页面、新步骤，在对应节加一小块 | 函数签名、表字段、接口参数、配置取值 |
| `docs/architecture.md` | 目标态有哪些模块、哪些明确不做 | 多入口 / 多模块 / 对照实验，动手写代码之前 | 核心功能、模块清单、不做变了；模块状态变了 | 另建 `PROJECT-SPEC.md`；把现状图、主流程逐步实现抄进来 |
| `docs/adr.md` | 现在为什么这样选 | 第一条难逆转、没上下文会费解、有真实备选的决策 | 只追加；旧条按删除 / 挪到已废止 / 重写三种动法 | 一决策一个文件；把冲突旧条留在现行节 |
| `docs/pipelines.md` | 一条主流程每一步落在哪、上限多少 | 主流程能按层讲清，且细节会撑大 `architecture.md` | 判定、上限、字段落点变了；节点名变了 | 抄模块树、`.env.example`、OpenAPI；写「原来 / 现在」对照 |
| `docs/todo.md` | 这一阶段接下来做什么 | 已有 `architecture.md`，出现第一条方向 | 人点名「下一步」；Agent 只勾选与补方向 | 写明确不做；一条写成验收计划；未点名就按清单改代码 |

读与遵守：改代码前按序读 `AGENTS.md`、`docs/architecture.md`、`docs/adr.md` 的现行节；新代码进预定目录，不用已废模块名。`adr.md` 的「已废止」一节不是现行法。

## 根目录三份的格式

### CONTEXT.md

规范名称。术语加一两句定义，多义项收进 `_Avoid_`；只收本项目上下文特有的词。

✅

```md
**Order**：
客户提交后形成的一次购买请求。
_Avoid_: Purchase, transaction
```

❌ 把「超时」「重试」这类通用编程概念收进来。

多限界上下文：根目录 `CONTEXT-MAP.md` 列出各上下文与关联，各自在自己的目录放 `CONTEXT.md`。只有根 `CONTEXT.md` 就是单上下文。

### AGENTS.md

只收两样：这个项目的例外（禁止的库、必须走的路径），以及反复要用的检查落在项目里哪一处（回归比对、指纹、结构扫描写成项目里的测试或脚本）。全局 skill 已规定的写法不抄。

### DESIGN.md

只收配色、间距、基础交互这些设计 token 与界面规矩。改界面先读它。

## docs/ 两份的格式

### pipelines.md

按主流程从上到下：每层一句职责，下面是改代码时必须知道的判定、上限、字段落点、失败怎么走。每个主流程一节的开头放一张 Mermaid 图，节点写「中文 英文名」。

```mermaid
flowchart TD
  抽页["抽页 PdfPageExtract"] --> 原始页["原始页 raw_pages"]
  原始页 --> 入库{"入库有原始页?"}
```

✅ 判型顺序是文件头 → 扩展名 → Content-Type
❌ 把模块树再抄一遍；把 `.env.example` 再抄一遍

### todo.md

固定四节，标题照抄：`## 下一步`（人点名，最多 3 条）、`## 业务流程待完善`、`## 功能开发未实现`、`## 项目缺陷未修`。一条一行勾选列表，方向即可，不写验收与方案。

「下一步」只由人点名。Agent 可以勾选已完成、在三类节补一句可能的后续方向；改已有措辞或删行先问。

## 通用规矩

- 宁缺毋滥，用到再建，不按清单一次建齐；不建空文件。
- 文件名全小写。
- 每份开头只说本文干什么，不挂一串指针。
- 同一含义只在一处权威；跨文件只写结论，不复制对方的清单。
- 不建 `PROJECT-SPEC.md`、`ARCHITECTURE.md`、`docs/adr/` 目录，也不建 `docs/` 下的接口手册、运行手册、部署手册。接口看运行中的 OpenAPI 与 README 的 `curl`；配置看 `.env.example`。

## 文件结构

```text
/
├── AGENTS.md
├── README.md
├── CONTEXT.md
├── DESIGN.md          # 按需
└── docs/
    ├── system-draft.md  # 按需
    ├── adr.md
    ├── architecture.md
    ├── pipelines.md
    └── todo.md          # 按需
```

格式文件：[README-FORMAT.md](./README-FORMAT.md)、[ADR-FORMAT.md](./ADR-FORMAT.md)、[ARCHITECTURE-FORMAT.md](./ARCHITECTURE-FORMAT.md)、[SYSTEM-DRAFT-FORMAT.md](./SYSTEM-DRAFT-FORMAT.md)。

## 会话中怎么做

### 对照术语表挑战

用户用的词和 `CONTEXT.md` 冲突时立刻指出：「术语表把 X 定义为 …，但这里像在指 Y，是哪一个？」

### 打磨模糊用词

一词多义时给出规范词：「account 是 Customer 还是 User？这是两个东西。」

### 用场景加压

发明试探概念边界的场景，逼概念边界说精确。

### 与代码交叉核对

用户说「某功能是这样」时，对代码。本轮把目标架构里「未做 / 暂时不做」做成了已有能力，同一轮改 `architecture.md`。本轮改了主流程的判定、上限或字段落点，同一轮改 `pipelines.md`。

### 就地更新 CONTEXT.md

术语一解决就更新，不要攒着不改。`CONTEXT.md` 只收规范名称：代码变了若**定义**过时，改定义，不要把开关名写进术语表。

### 文档自洽

每份文件写清自己职责内的内容，不要用「详见某某」代替本文件该有的步骤、禁令或验收。跨文件链接只指向本文列出的那几份，不堆导航。同一含义仍只在一处权威；不要为「禁交叉引用」把术语表抄进 README。

### ADR：原则上只增加

三条同时成立才记：难逆转；没上下文会费解为什么；有真实备选。缺任一就跳过。新决策追加在现行节末尾。已有条目只在明显过期、重复、与新决策冲突时才动，按 [ADR-FORMAT.md](./ADR-FORMAT.md) 选删除、挪到已废止、或重写。

### 目标架构先行

多入口 / 多模块 / 对照实验环境：动手写代码之前先有 `architecture.md` 的核心功能、核心模块、暂时或明确不做。多个系统组合**分开**写架构，除非写的是系统之间怎么通信。第一条可跑通路径不是设计终点。目录怎么摆见 Python 仓库结构规范（邻域入口：`python-standard-coding` → `references/prd-fastapi.md`）。有 UI 文档时，改界面先读 `DESIGN.md`。
