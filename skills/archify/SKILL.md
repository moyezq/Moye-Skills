---
name: archify
description: >-
  画项目原型图：按层拆成可点击跳转的独立 HTML，块上写真实路径，线只画运行时
  真会走的调用。交付到项目 docs/architecture/。也画流程、时序、数据流、状态、
  ERD、类图、树、时间线、瀑布图；用户要做成一页 / explainer 时出一页说明；
  要看本地仓库耦合、循环、分层违规时做 Code Analysis。说架构图、原型图、画一下、
  模块怎么连、数据流、时序、结构说明、做成一页时用。不改块的视觉样式。不要把图画进工作区
  .archify。不是项目目标架构文档，不是知识库词条，不是仪表盘。
---

# 架构图

把系统画成可检查的独立 HTML。`bin/`、渲染器、schema、例子都在这份 `SKILL.md` 所在目录，拷走这一整个目录即可用。需要 Node.js 18+。块的视觉样式用自带渲染器，不改。源码原型图按层拆文件、块上写路径、交付进项目的 `docs/architecture/`。

`<本目录>` = 这份 `SKILL.md` 所在目录。命令里写成绝对路径。工作目录是用户的目标项目根，不是本目录。任意机器、任意 harness 都这样跑：

```text
node <本目录>/bin/archify.mjs ...
```

## 何时用

用户要看模块怎么连、画架构图 / 原型图、数据流、时序、做成一页，看项目或模块的现状结构、文件职责、一次改动的影响范围，或要本地仓库的耦合 / 循环分析。

## 何时不用

写项目目标架构文档、知识库词条、只改文案。仪表盘类页面。对话里用伪代码 / Mermaid 讲清即可、且用户没要独立 HTML。

## 结构说明

用户要看现状结构、模块边界、文件职责、一次改动的影响范围时，按「其它图种」那张表选一种：模块边界用 `architecture`，文件职责用 `tree`，改动范围在 `architecture` 的候选里用 diff 形态表达。只在对话里讲清就用伪代码、调用树或 Mermaid，不落盘。

要留文件时交付到 `docs/architecture/`，文件名带场景：`overview.html`、`<模块名>-overview.html`。这类文件讲的是现状；目标态仍写在项目的 `system-draft.md`、`backend-architecture.md`、`frontend-architecture.md`、`DESIGN.md`，改现状图不改目标结构。

## 画源码原型图

先读 [diagram-logic.md](references/diagram-logic.md)，再写 candidate。

**完成标准**：总图与各层 HTML 都在交付目录；总图能点进有的那几层；每层能回到总图；块上能对上仓库路径。

1. 目标项目 = 用户点名的那个目录。
2. 交付目录：已有 `docs/` → `docs/architecture/`；没有 → 在项目下建 `docs/architecture/`。用户点名了路径，用点名的。
   - HTML：`docs/architecture/<名>.html`
   - JSON：`docs/architecture/src/<名>.architecture.json`
   - 校验回执：`docs/architecture/.review/`
3. 工作目录用目标项目根。`meta.output` 写成 `docs/architecture/<名>.html`（POSIX 相对路径，不要盘符、不要 `\`）。
4. `meta.locale` 用 `zh-CN`。`meta.quality_profile` 用 `showcase`，除非用户要密的 `standard`。
5. 按 diagram-logic 拆总图和各层文件，同目录 `href` / `parentHref` 互跳。
6. 真实仓库：边读源码边跟 [Repository authoring](references/repository-authoring.md)；`meta.repository` 钉免凭证来源和 40 位 commit；关键块带仓库内相对路径 `sources`；`finalize` 带 `--repo-root <项目根>`。
7. 新 Architecture 用 `"layout": {"mode": "auto"}`，不要手写坐标。字段形状对照 `examples/web-app.architecture.json`。排版默认读 [Authoring defaults](references/authoring-defaults.md)。
8. 写完直接 `finalize`，candidate 运行期间不要改：

```text
node <本目录>/bin/archify.mjs finalize architecture <json> <html> --quality showcase --json --out-dir docs/architecture/.review/1
```

有源码证据时加上 `--repo-root <项目根>`。`--quality` 与 `meta.quality_profile` 一致。

通过回执表示 validate、deliver、check、browser-check 都过了。非零退出不是成功：读精简 stdout 或 `evidence.summaryReceipt`，按 [failed finalize](references/delivery-contract.md#failed-finalize-and-candidate-repair) 修，再跑完整 `finalize`。到过 `browser-check` 之后，每次重跑换 `--out-dir docs/architecture/.review/<n>`。

Architecture 线交叉时读 [Architecture layout repair](references/architecture-layout-repair.md)，只动位置和尺寸，不改节点、关系、标签、证据。只做一轮摆位。

## 其它图种

问的不是源码原型图时，按下表选一种，读对应 schema 和例子再写 candidate。例子只教形状，不抄事实。

| 种类 | 用来画 | Schema | 例子 |
|---|---|---|---|
| `architecture` | 组件、服务、边界 | `schemas/architecture.schema.json` | `examples/web-app.architecture.json`；部署用 `examples/production-deployment.architecture.json` |
| `workflow` | 流程、审批、CI | `schemas/workflow.schema.json` | `examples/agent-tool-call.workflow.json` |
| `sequence` | 调用链、请求生命周期 | `schemas/sequence.schema.json` | `examples/cache-miss-request.sequence.json` |
| `dataflow` | 管道、血缘 | `schemas/dataflow.schema.json` | `examples/product-analytics.dataflow.json` |
| `lifecycle` | 状态迁移 | `schemas/lifecycle.schema.json` | `examples/deployment-release.lifecycle.json` |
| `erd` | 表、键、基数 | `schemas/erd.schema.json` | `examples/orders.erd.json` |
| `tree` | 单亲包含、目录树 | `schemas/tree.schema.json` | `examples/payment-platform.tree.json` |
| `class` | 类、接口、关系 | `schemas/class.schema.json` | `examples/payments.class.json` |
| `timeline` | 什么时候发生 | `schemas/timeline.schema.json` | `examples/payment-incident.timeline.json` |
| `waterfall` | 时间花在哪 | `schemas/waterfall.schema.json` | `examples/checkout-request.waterfall.json` |

拿不准跑：`node <本目录>/bin/archify.mjs guide "<场景>" --json`。

Architecture 以外的种类还要读该模式 schema 和 `schemas/common.schema.json`。加字段、枚举前先读 schema。`finalize` 把 `architecture` 换成对应种类。交付目录规则与原型图相同。

Mermaid 只取拓扑和含义，写成新的 JSON，不机械搬样式。`flowchart`/`graph` → `workflow` 或组件图用 `architecture`；`sequenceDiagram` → `sequence`；`stateDiagram` → `lifecycle`；`erDiagram` → `erd`；`classDiagram` → `class`。

## 点击跳转

- 目标只能是同目录 `文件名.html`（可带 `?` / `#`）。不要 `../`、`/`、协议。
- 节点 `href` 等于一条 `drilldowns`（标签默认用节点名）。两者都写时以 `drilldowns` 为准。
- 一层子图：`meta.parentHref` 指回总图，顶栏出现返回。
- 样子见 `examples/drilldown-overview.architecture.json` 与成对的子图例子。

用户点名 Share Cards、动效、深链、演示模式时才读 [viewer-runtime.md](references/viewer-runtime.md)。

## 一页说明（explainer）

用户要做成一页、用页面讲、explainer 时读 [Explainer authoring](references/explainer-authoring.md)，写完整 `candidate.archify.md`，再：

```text
node <本目录>/bin/archify.mjs finalize explainer candidate.archify.md <html> --json
```

对话里短答、只改图、用户说只要文字，不出 explainer。每轮最多一页。用户点名「只在我要求时做页面」才改全局规则里的 `[archify explainer: on-demand]`。

## 本地仓库分析

用户要查耦合、循环、分层违规、大文件、重构范围时：

```text
node <本目录>/bin/archify.mjs code-analysis prepare <项目根> --out <分析目录> --locale zh-CN
```

可加 `--language ts|py|java|go|rust`。不写 architecture JSON。细则 [USAGE.md](modules/code-analysis/docs/USAGE.md#agent-entry-and-investigation)。普通画图任务不要顺手跑分析。Architecture `finalize` 回执若带 `codeAnalysisOffer`，用中文问一句，等人说要再跑。

## 其它入口

- 已有冻结 candidate：直接 `finalize`，修则走上面第 8 步。
- 故事 / 导览 / 导出视频：用户点名再读 [Story authoring](references/story-authoring.md)。
- PR 差图：用户点名再读 [PR review authoring](references/pr-review.md)。
- 品牌标：用户点名某个真实产品标再读 [Brand marks](references/brand-marks.md)。
- 诊断：`node <本目录>/bin/archify.mjs doctor`

README 里的图默认交静态 SVG：`node <本目录>/bin/export-svg.mjs <diagram.html> <image.svg> auto`。用户要可点 HTML 再交 HTML。

交付失败、闸门、导出、打开预览： [Delivery contract](references/delivery-contract.md)。字段、几何、工作流视口： [Authoring contract](references/authoring-contract.md)。

## 怎么回话

用用户的语言，尽量短。图本身承载内容。

- 原型图：先给总图 HTML 的 Markdown 链接（绝对路径；路径有空格时用 `<...>`）。可点进各层时，总图下面列各层链接。
- 讲系统时加一两句关键结论，不要复述图上已经能看见的。
- 交代读图方式：这张是源码还是部署、故意没画什么。
- 不要复述命令、修复轮次、哈希、质量档。有人问验过没有，回一句「自动检查已过；未做目视审查」。

explainer：不打开页面也能读懂结论（一两句），最后一行才是链接，例如 `[查看说明](/abs/path/page.html)`。
