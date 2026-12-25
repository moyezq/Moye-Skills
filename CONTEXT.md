# 个人 Skills 系统

个人 skill 的术语表：正文只在工作树一份，远程事实源是技能仓。agent 开场读会话索引。这里只收本系统特有的叫法。

## Language

**技能仓**：
GitHub 上的 `Moye-Skills` 仓库，个人 skill 的单一远程事实源。
_Avoid_: 两份 skill, 同步目录, skills 备份

**工作树**：
本仓 `skills/` 目录。各产品的个人 skills 路径用目录联接指向它，不是第二份拷贝。
_Avoid_: 双 clone, 同步一份到另一端, 仓根平铺

**skill 根目录**：
加载本文件时给出的那一层，即**单个 skill 自己的目录**（`<工作树>/<名字>/`）。各 skill 正文里的 `<skill根目录>` 都指这一层，`scripts/`、`references/`、各 harness 文档都在它下面。
_Avoid_: 拿它指工作树, 把它当 skills 仓根

**本机配置**：
未进仓的 `.env`，只放各产品 skills 目录的本机路径。模板是 `.env.example`。
_Avoid_: 写进 README 的盘符路径

**仓对齐**：
要对技能仓做 git 时，按会话索引第 8 步读的那份 harness 文档（`agent-dsh.md` / `agent-cursor.md` / `agent-codex.md`）里的 Git 一节执行。不是开场动作，不是刷新环境卡。生产项目清单内的仓按 `web-production-pack` 的 Git 节入库。
_Avoid_: 开场对齐, 开场探测, 日探测

**基准分支**：
该仓当前开发和生产所依据的那条 git 分支。名字写在仓根 `AGENTS.md`；没写就问。开分支、合并、直推都以它为准。
_Avoid_: 把 origin/HEAD 或 main 默认当生产, 主线（未定义时）

**会话索引**：
新对话开场必须加载的那一份 skill（`session-bootstrap`）。它是开场步骤、进程级硬约束、个人 skills 命令清单的同一份正文。开场读这一份。开场第 7 步读生产项目清单（`web-production-pack/scripts/_meta/projects.json`）。各 harness 的操作规范在 `session-bootstrap/` 下按 `AGENT` 各一份：`agent-dsh.md`、`agent-cursor.md`、`agent-codex.md`，开场第 8 步读对应那份。
_Avoid_: 规范总览, 开场检查单, skills 总文档, session-tools, self-session-bootstrap（旧名）

**session-tools**：
工作树顶层 skill：本轮会话自检、交接（写/接）、从本轮抽可迁移面试题。入口 `SKILL.md` 路由；细则在 `references/` 下三份 md。不是会话索引（`session-bootstrap`）；不是 skill 分析报告（`skill-analyse`）。
_Avoid_: self-session-audit, self-session-handoff, self-interview-question（并入后的旧名）, 会话工具包

**会话标题**：
开场拟的索引行，格式 `MMDD | type | Title`。写在第一条回复顶上；产品若无能改会话名的工具，由人复制。
_Avoid_: 聊天名, 话题标签

**环境卡**：
本机可用命令名与 conda 环境名的清单。开场只读这份卡，不按日期重探。
_Avoid_: 两拍, 两拍结果, env_available.json, session_env.json, 环境扫描, which, 日缓存

**刷新环境卡**：
用户点名刷新，或卡文件不存在时，才跑的命令探测或 conda 环境名探测，并写入环境卡。
_Avoid_: 日探测, 开场探测, 可用性探测, 两拍

**命令白名单**：
以环境卡 `commands` 为准、允许在 Shell 里调用的第三方命令集合。开场正文也称「系统命令白名单」。
_Avoid_: 白名单（当用来单指这份清单时）, PATH, 可用命令列表, 两拍结果

**产物落地**：
探测脚本、抓包转储、会话副本、日志的固定去处 `$env:TEMP`（dsh 给本会话建的可写临时目录，随会话回收）：结论先进项目 `docs/`，再删源文件；同一形状用到第二次才留下。不是工作区里的 `.playwright-cli/`，也不是产品数据目录下的 `scripts/`。
_Avoid_: 临时目录, 归档目录, 清理任务

**self-***：
个人编写、经工作树共用的 skill。与 Cursor 产品 skill（`skills-cursor`）相对。仅一端会读的 skill 仍算 self-*，何时 Read 由各自的 description 定。目录名不必带 `self-` 前缀（如 `session-bootstrap`、`skill-crud`）。
_Avoid_: 自定义 skill, 个人规范

**skill-crud**：
工作树顶层 skill：个人 skill 的增删改查（建 / 改 / 删 / 找）。入口 `SKILL.md` 认场景；细则在 `references/`。
_Avoid_: self-skill-crud（旧名）

**择入约束**：
特定项目才遵循的生产 Web 红线，事实源是 `web-production-pack`。开场已读工作区生产项目清单，路径命中则用；仓内 `AGENTS.md` 点名、用户点名或手打 `/web-production-pack` 也用。清单外且未点名当不存在。
_Avoid_: 公司规范（当用来单指这份包时）, 通用固定板块, opt-in-web-production, code-principles（当用来指这份包时）

**web-production-pack**：
工作树顶层 skill：择入约束的正文。JWT 双 Token、Nginx 统一入口、功能数据隔离、缓存 / 对象存储 / 异步任务 / 容器与上云、改动入库。适用项目名单在 `scripts/_meta/projects.json`，开场读一次。个人项目、脚本、技能仓、清单外且未点名的仓不用。
_Avoid_: opt-in-web-production, 公司规范（当用来当 skill 名时）, git-change（旧名）

**knowledge-base-design**：
工作树顶层 skill：Markdown 知识库的设计、查阅、整理与书写。入口 `SKILL.md`；写法框架在 `references/writing.md`。
_Avoid_: self-notes-read（旧名）, 笔记库查阅

**命令**：
description 末尾的 `/名字`，人打它触发该 skill。需要展示命令清单时从技能工作树顶层各 `SKILL.md` 的 frontmatter 提取，包含 `disable-model-invocation` 的用户专用 skill；不另存手写清单。人不常手打的 skill 可以不挂这条尾巴。
_Avoid_: 路由表, 触发条件表, 叠用关系

**固定上下文开销**：
每轮都躺在上下文里、不触发也照烧的 token 与注意力。skill 的 description、`AGENTS.md` 的一行都花这份预算。
_Avoid_: 常驻成本（旧名）, 上下文负载, 常驻 token

**指针**：
一句话带上「何时去够它」的条件。两类不要混：**触发向**（`description`：何时够到本 skill）与 **材料向**（正文里点名 `references/` 等：读哪份细则）。材料路径只进正文，不进 description。
_Avoid_: 上下文指针, 引用（当用来混指这两类时）

**渐进披露**：
正文只留每条路径都要的步骤，把只有部分路径需要的细则推到单独文件、靠指针够到。为的是保住顶层的可读层级，不是省 token。对应英文 progressive disclosure。
_Avoid_: 逐层往下推（旧名）, 信息层级, 披露参考

**完成标准**：
一个步骤干完的条件，写清「完成」与「未完成」的边界。既可核查又穷尽的那种最强。
_Avoid_: 验收标准, 判据（当用来指步骤终点的那个条件时）

**锚词**：
模型预训练里已有的紧凑概念，在正文里当词反复出现，用最少的 token 锚住一整片行为。
_Avoid_: 引导词, leading word

**无效指令**：
模型默认就会照做的指令，花了固定上下文开销换零行为改变。判据是「改不改默认行为」，相对模型、不相对读者。
_Avoid_: 废话指令（旧名）, 空操作, no-op

**提前收工**：
步骤没做完，agent 自己宣布完成。根因通常是完成标准模糊，先打磨边界；边界不可约模糊且确实观察到提前收工，才把后续步骤推出视野。
_Avoid_: 抢跑（旧名）, 提前完成, premature completion

**浏览器自动化**：
playwright-cli 自己启动 Chromium 就能点完的界面测试时读 `playwright-cli`。要接到已经在跑的浏览器、或依赖用户日常登录态取当前页时读 `web-crawler`。
_Avoid_: 浏览器入口, self-spyder（旧名）

**清单**：
给人看的薄索引（`skills-list.md`）：路径、分组、一句话。不复述何时 Read。
_Avoid_: 触发条件, 何时读

**skill 分析报告**：
技能仓 `analyse/<skill名>.md`：给人读的上游/本地 skill 拆解（简介、安装与命令、源码结构、核心原理、分步举例）。由用户触发的 `skill-analyse` 产出。不是笔记库，不是 `SKILL.md`。
_Avoid_: 外部文档（分析报告文头只写来源）, 知识库文

**结构说明**：
把项目、模块或代码文件收成能说清关键点的可视化：模块边界、文件职责、数据流、一次改动的影响范围。交付走 `archify`，落盘在项目 `docs/architecture/`；只在对话里讲清可用伪代码、调用树或 Mermaid。讲的是现状，不是目标态，不是可交互仪表盘。
_Avoid_: 最小视图（旧名）, overview, show-me, 状态图（当用来指这份产物时）

**系统结构文档**：
`docs/system-draft.md`：项目顶层系统结构——服务分类、入口、页面层级与走法、后端模块总览。持续维护，可逐步补充。不是需求规格。
_Avoid_: 系统结构草稿（旧称）, design-draft（旧名）, 概要设计, 设计稿, 原型图

**后端架构**：
`docs/backend-architecture.md`：后端的模块边界、数据归属、依赖与协作。
_Avoid_: architecture.md（旧名，当用来指本文时）

**前端架构**：
`docs/frontend-architecture.md`：前端的模块边界、路由、状态 / 数据 / 接口边界与实现约束。
_Avoid_: 前端设计（当用来指这份文档时）, 界面架构

**项目交接**：
写给接手人的 `<项目名>项目.md`：这是什么、现在什么状态、代码在哪、怎么发版、出事看哪。与会话交接（本轮工作态，`docs/HANDOFF.md`）不同。格式在 `session-tools` 的 `references/project-handover.md`。
_Avoid_: 交接文档（当用来指会话交接时）, 交接说明

**工程踩坑**：
这个项目业务流程里真实发生过的工程事故，一条一个完整事件、问答呈现，落在 `docs/engineering.md`。写法在 `session-tools` 的 `references/engineering.md`。不是 ADR，不是会话交接。
_Avoid_: 问题记录, 故障日志, bug 记录

**原型图**：
用 `archify` 画出的、按层拆开可点击跳转的独立 HTML，交付在项目 `docs/architecture/`。整份 skill 目录自带引擎，拷走即可用。
_Avoid_: 工作区 .archify, 把源码层和部署层画成一张

**对照点**：
审查或重构时这次跟什么比：项目文档、旧系统源码、旧系统同一页或同一接口、抓包或接口活样本、克隆下来的第三方源码里要对上的文件或函数。无效或没有可比差异就停。不按自己仓的 git 区间或某次 commit 来对照。
_Avoid_: 固定点, fixed point, baseline, commit, 分支 diff（当用来指这次比较对象时）

**两条线**：
审查时编码标准与需求分开写，不合成一个总分。编码标准问写法对不对；需求问有没有按要做的事来做。
_Avoid_: 双轴, 规范/规格（两个「规」并排会看混）

**已经做好**：
本轮已经做完的，以及仓里已经能跑的。想取消或拿掉必须先讨论，不能默默删。
_Avoid_: 遗留, 技术债（当用来给未点名就删找理由时）

**改写收编**：
把上游 skill 里需要的能力用本仓的话重写成个人 skill，经工作树共用。不是原样拷贝、不是全书中译、不是往产品目录另装一份。
_Avoid_: 本地化, 原样灌入, 中译后使用

**独立 skill**：
不依赖笔记库就能执行的个人 skill。笔记里有、skill 没有的规则，写进 skill；别的 skill 可以指向它，它不能指向笔记才能开工。
_Avoid_: 指向笔记, 技能包当运行时依赖

**信任上游**：
按调用方已固定的字段名与结构直接访问，不为未知形状写多重类型判断和默认值。
_Avoid_: 过度兜底, 防御性取值

**空壳函数**：
只被一处调用一次、除了起名别无规则的函数或方法。
_Avoid_: 薄包装（旧名）, helper, 私有方法（当用来指这种一次性包装时）

**一步处理**：
单文件脚本里一次请求或一次明确的数据变换，加上取字段、打印、本步产出。一步一个函数，函数名说清它做什么，不加 `step` 前缀；步号只出现在注释、日志前缀、落盘文件名。
_Avoid_: stepN, 数据跳, run, fetch_all, 主流程函数, 函数粒度, 阶段（当用来表示感觉上的分块而非一步处理时）

**契约**：
样例 JSON、`scheme`、联调 POST body 钉死的字段名、路由和配置名。改代码前先统一，不要半套新名。
_Avoid_: OpenAPI, 类型定义（当用来指这整链时）

**归纳日期**：
知识库文档头里的 `YYYY-MM-DD`。等于今天且用户未点名该文件/主题时，跳过 Read 全文。
_Avoid_: 修改时间, mtime

**外部文档**：
文首标 `> 外部文档` 的第三方总结稿。默认近原稿，须保留 `来源`；无明确修改授权不按本库文风整篇改写。
_Avoid_: 参考资料, 课件来源（截图/口播是材料，不是这一类）

**知识链**：
指向可吸收进正文的讲解页。有价值内容写入对应章节后再删链接。
_Avoid_: 资源链（下载页、Releases、数据集、外部文档的来源须保留）
