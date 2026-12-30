# 架构决策（现行）

仍有效的为什么；已废止的为什么见文末「已废止」节。

## ADR-0001 · 2026-09-20 · 一份工作树，多端目录联接

多个 agent 产品不要各维护一份 skill 拷贝。clone 本仓后，把各产品的个人 skills 目录联接到本仓 `skills/`。两头各自 clone、靠 push/pull 互相同步，同机仍会漂。

## ADR-0002 · 2026-11-04 · 仓对齐只快进；用户说「同步」才 commit + push

对技能仓做 git 时，落后且工作区干净则 `pull --ff-only`；用户说「同步」＝授权把全部改动 commit 一条（报文件清单与 message）并 `git push`；其余情况超前只问、分叉或 dirty 只报告。不自动 merge / rebase，没被要求时不 commit。按日历日缓存会拿到过期 skill；自动合并会把未审视的分叉写进工作树；攒下的改动该不该进历史由用户拍。何时执行见会话索引第 8 步读的那份 harness 文档里的 Git 一节。

## ADR-0003 · 2026-09-20 · skill 放在 skills/ 子目录

仓根留给 README、本机配置模板、术语表和 ADR。产品扫描的是带 `SKILL.md` 的目录；把 skill 平铺在仓根会把文档和 git 元数据混进扫描范围。联接目标是 `skills/`，git 在仓库根。

## ADR-0004 · 2026-11-04 · 个人 skill 独立可执行，不把笔记当运行时依赖

个人 skill 必须单独能用。笔记库给人读；笔记里有而 skill 没有的规则，吸收进 skill，不在 SKILL.md 里要求先打开某篇笔记。上游 skill 包只作改写收编时的对照，不写进执行路径。

其它 skill 可以指向这些独立 skill。不要反向依赖笔记路径，尤其不要写盘符。

## ADR-0008 · 2026-11-04 · grilling 并入 grill-with-docs

拷问访谈与按落点沉淀文档不再拆成两份 skill。工作树只留 `grill-with-docs`：访谈原语在正文里，结晶了再写项目文档或知识库文。独立 `grilling` 从工作树删除。

备选是继续两份（访谈一份、沉淀一份）。否掉是因为每次对齐几乎都要沉淀，拆开会让 agent 只问不写。

## ADR-0009 · 2026-11-04 · skill 路由靠 description，不设路由表

会话索引正文不再维护「skill → 何时读」的路由表：同一信息已由 catalog 里各 skill 的 description 常驻，表是第二份会漂移的拷贝。组合与先后关系留在各自 description 里。人不常手打的 skill 不挂 `命令：` 尾巴。

备选是保留路由表，或另设一个 router skill。否掉是因为两者都要额外维护一份与 description 同层的目录。

## ADR-0011 · 2026-10-08 · 操作规范按 harness 自包含，开场读对应那一份

`AGENT` 决定用哪套工具与沙箱，「读文件 / 改文件 / 跑 Python / Git / 提权 / 后台」这六块在每个 harness 里的做法都不同。决定：`session-bootstrap` 同目录按 harness 各一份——`agent-dsh.md` / `agent-cursor.md` / `agent-codex.md`，每份自包含这六块；会话索引开场第 7 步按 `AGENT` 只读对应那份（`其它` 不读，按自带工具照通用做法）。只写实测过的做法，没实测的段落明写未实测。它取代「两份按操作分的并列文件」，两份旧文件删除。

为什么：一个会话只该读自己那套命令。按操作分家时，「跑 Python」与「改文件」的 harness 差异摊在两份文件里，git 走法又单占一份，一个会话常要读两份才拼得出全貌；按 harness 自包含后，工具名、提权方式、git 走法在同一页。代价是共用条款（新建直接写、先读后改、生成文件不手改）与 git 状态分派在三份里各出现一次。

被否的备选：① 保留两份按操作分的文件——就是被取代的形制；② 共用条款与 git 状态分派只写一份、三份 harness 文档指过去——少三处重复，但一个会话要跳两个文件才动手，与自包含的目标相反。

## ADR-0012 · 2026-10-10 · 会话向三份 skill 并入 session-tools

把 `self-session-audit`、`self-session-handoff`、`self-interview-question` 合成工作树顶层一份 `session-tools`。三块都是「围着本轮会话干活」（自检 / 交接 / 从本轮抽面试题），共用一个入口；细则落在 `references/` 下三份 md，入口 `SKILL.md` 只做何时读哪一份。`session-bootstrap`（会话索引）与 `skill-analyse` 明确不进、本轮也不改。各块行为与落盘约定（审计脚本报告、HANDOFF 指针、`docs/questions` 四段结构）只搬家不改语义。

目录名用 `session-tools`（不加 `self-`）：用户点名。不挂 `命令：` 尾巴（与 `skill-crud` 同）：靠 description 里的触发分支让模型自己够到，正文用表路由到 `references/`。否掉的备选：① 继续三份平铺；② 薄入口 + 子目录 `BODY.md`——本回合的细则更像流程分册，收进 `references/` 与 `skill-crud` 一致；③ 把 `skill-analyse` 一并塞进来——作用域不是会话态；④ 挂 `/session-tools`——人很少手打这三件事，命令尾巴是多余的固定上下文开销。

## ADR-0013 · 2026-10-10 · 会话索引改名为 session-bootstrap

工作树里会话索引目录由 `self-session-bootstrap` 改为 `session-bootstrap`（去掉 `self-`），与 `session-tools` 同族命名。正文职责与开场七步不变；`name`、技能清单、术语表与活指针同轮改完。否掉继续叫 `self-session-bootstrap`：个人 skill 不必一律带 `self-` 前缀，会话向两份已用无前缀名。

## ADR-0014 · 2026-10-10 · skill 增删改查改名为 skill-crud

工作树里个人 skill 的增删改查目录由 `self-skill-crud` 改为 `skill-crud`。职责与四份流程不变；`name`、校验脚本路径、清单、README、`.env.example` 与活指针同轮改完。否掉保留 `self-` 前缀：与 `session-bootstrap` / `session-tools` / `skill-analyse` 同族无前缀命名。

## ADR-0015 · 2026-10-12 · playwright-cli 恢复顶层，退役 self-spyder

撤销「浏览器薄入口」分层：`playwright-cli` 整目录回到 `skills/playwright-cli/`，入口恢复 `SKILL.md`；薄入口 `self-spyder` 从工作树删除。浏览器自动化、快照、走查由 catalog 里 `playwright-cli` 的 description 直接触发，不再经二级入口。否掉继续 `self-spyder` + `BODY.md`：多一层只分流、无额外判据，占固定上下文且与 ADR-0009「路由靠 description」重复。

## ADR-0016 · 2026-10-12 · self-python-testing 改名为 python-testing

工作树里 Python 测试 skill 目录由 `self-python-testing` 改为 `python-testing`（去掉 `self-`）。职责与三步流程不变；`name`、清单与活指针同轮改完。否掉保留 `self-` 前缀：与 `python-standard-coding` / `session-bootstrap` / `skill-crud` 同族无前缀命名。

## ADR-0017 · 2026-10-12 · self-project-docs 改名为 project-docs；正文不拿目录名当路由

工作树里项目文档 skill 目录由 `self-project-docs` 改为 `project-docs`。`skill-crud` 补硬规矩：跨 skill 优先点产物，真要分工点名时整份 skill 最多一条邻域入口，禁止在 `references/` 里把目录名抄成第二张路由表。改名后清掉 session-tools / plain-todo / grill 等处的重复互点。否掉全仓搜替换旧名：那会把坏模式固化进改名流程。

## ADR-0019 · 2026-11-04 · 退役 self-frontend 与 self-desktop-ui，不进工作树

`self-frontend`（含 `self-react`、`web-clone`）与 `self-desktop-ui` 从工作树退役。三端目录联接到 `skills/`，移出即三端同时不再列出；`setup.ps1` 只连到 `skills/` 根、不枚举 skill，不改。退役原因：两份都要重构，重构版赶不上各自项目的公开计划。

当时材料落 `backup/` 备用。`backup/` 已清：`self-frontend` 不再保留；`self-desktop-ui` 改落 `preinstall/` 待审，仍不进工作树。

否掉继续留在 `skills/`：每轮占固定上下文，和页面/壳层任务叠两层入口。

## ADR-0020 · 2026-10-14 · web-crawler 装入 skills；playwright-cli 只做自动化测试

`web-crawler` 从 `preinstall/` 迁入 `skills/`。取有登录墙、验证码、反爬站点的当前页，走用户本机 Chrome 的一条 CDP 连接。`playwright-cli` 的 description 收窄为对本仓库或公开演示页做自动化测试，不再作为「打开任意网站看看」的默认入口。否掉继续把两者叠在 `attach --cdp=chrome`：开关模式下这条命令和 `tab-list` 会挂死。

## ADR-0021 · 2026-10-14 · playwright-cli 只覆盖自己启动的 Chromium

`playwright-cli` 的用/不用从「本仓库或公开演示页」改成能力判据：只有这条 CLI 自己 `open` 拉起的 Chromium 里就能做完的任务才用。接到已经在跑的浏览器、或新开空白窗口做不完（缺用户日常登录态），都不走这份 skill。否掉继续用「本仓 / 公开演示页」当边界：本地登录表单在 CLI 自己的窗口里能填完，该用；公开站若要用户日常 Cookie，不该用。

## ADR-0022 · 2026-10-14 · dsh 的浏览器入口改用插件注入的 browser_* 工具

本机装了 `browser-skill-dsh-plugin`（0.3.2）与 `bsk` CLI（`%USERPROFILE%\.local\bin\bsk.exe`），扩展连在用户的 Chrome 上。dsh 的浏览器活（开网页、读页面、填表、走查界面、看请求与 console）优先走它注入的 `browser_*` 工具。

决定性判据是**要不要麻烦用户**：`web-crawler` 的原生 CDP 五步走 Chrome 开关模式，按连接弹 Allow，用户在每一轮都得在场点一次（实测 2.9s / 9.9s 连得上，也有 25s / 90s 完全静默）；插件的扩展连接是一次性人工步骤，连上之后同一会话又起了 3 次会话、零弹窗。两条路都驱动用户已登录的 Chrome，插件这条路省掉逐次授权。`playwright-cli` 仍是可用的浏览器自动化工具，只是它新开的 Chromium 拿不到用户日常登录态，dsh 上不作首选。

否掉在 dsh 上继续以 `web-crawler` 为默认入口：它的 CDP 五步已验证可行，保留给其它 harness，切换判据是授权成本而不是能力。

落点选 `skills/session-bootstrap/agent-dsh.md` 新增 §7：会话开场第 7 步每轮必读，能盖过 catalog 里 `web-crawler` 的默认触发。`CONTEXT.md` 的「浏览器自动化」术语条不动——它说的是有哪些可用工具，dsh 的优先级由本条与 §7 承接；`playwright-cli` / `web-crawler` 正文也不改。

## ADR-0023 · 2026-10-15 · Chrome 开关模式 Allow 按连接计，超时当没点

日常 User Data 走 `chrome://inspect/#remote-debugging` 时，勾选会留下开关，弹窗 Allow 是**每条新进来的 WebSocket 点一次**，不是按时间过期。同一条连接一直开着不用再点；脚本断开再连就再弹。握手超过 60 秒的默认解释是用户没点到 Allow，不按程序或网络排障，也不重连。

否掉给 agent 写「授权 N 小时」或超时自动重试：Chrome 136+ 在默认目录上会忽略 `--remote-debugging-port`，免弹只能换非默认用户数据目录，那不是本 skill 的默认路径。拦即将发出的请求必须复用已经打开的那一条连接（`references/chrome-network.md`），禁止每个子步骤各自握手。

## ADR-0024 · 2026-10-27 · 调研用的最小服务单独立一份 references/service.md

「给模型或外站接口起一个只听本机的 HTTP 服务」不属于生产标准：它要的是快速落地、弄清流程、验证猜测，先弄清这个场景做不做。它与「一次请求」「多文件项目」同级，是 `python-standard-coding` 的第三份场景文件：`references/service.md`。

`project.md` 的形态一律按生产标准：整体架构、模块分层、隐私安全、生产部署。调研用的最小服务是它的例外，不是它的子类，所以在 `project.md` 只留一条指回 `service.md` 的指针（通用规则 3），并把通用规则 4 的禁令收窄成「不要用 `python 子目录/xxx.py` 启动**产品**服务」。

否掉塞进当时那节 FastAPI 里的做法：那要把 router/schema、启动文件四件事逐条写例外，例外读起来比规则还重。（那几节后来独立成了 `prd-fastapi.md`，见 ADR-0025。）

也否掉并进 `script.md`：那份讲的是「跑完就退出」，服务要一直听，两套运行上限与入口形态混在一处。

代价是 `lifespan` 那条在 `prd-fastapi.md` 与 `service.md` 各出现一次。接受：两份面向不同场景，写服务的人不会先去翻生产项目的分层规则。

## ADR-0025 · 2026-10-27 · project.md 收窄到通用规则，其余全部归 prd-fastapi.md

`project.md` 只管「哪个项目都成立」的那一层：`conf/`、`.env`、`scripts/`、启动文件命名、`docs/`、依赖、README，通用规则若干条（当时十三条，见 ADR-0026）。它现在的标题是「Python 项目的通用规则」。

其余全部搬进 `references/prd-fastapi.md`：「层和模块怎么切：照 OSI 七层模型那种分法」及其参考目录树、「接口写在哪：`router.py` 与 `schema.py`」、「启动文件只做四件事」、「进程级资源放 `lifespan`」、「已有结构优先」、「前后端同仓」。判据是这些只在**生产后端服务**里成立——纯脚本项目、单文件工具没有分层可切，也有没前后端之分。

分工因此是四份：`project.md` 通用规则 → `prd-fastapi.md` 生产服务 → `service.md` 调研用的最小服务 → `script.md` 单文件脚本。代码写法仍归 `function.md`。

文件命名用 `prd-` 前缀标出「生产标准」，与 `service.md`（调研、验证）对立面呈现。备选是叫 `fastapi.md`，但与 `service.md` 并排时看不出哪个是生产、哪个是验证，只靠读正文分辨。

代价是目录树里的三处内部编号（「见第 3 条」「见第 5 条」）跨了文件，已改成显式指向 `project.md` 通用规则 3 / 5。

## ADR-0026 · 2026-10-28 · project.md 再砍六条：环境进 env.md，落位上移全局规范

ADR-0025 之后 `project.md` 有十一条，其中六条各有更好的归属：

- 第 5 条（没有前端时不建 `frontend/` / `backend/`）→ 并入 `prd-fastapi.md` 目录树的注解。那张树本来就只在前后端同仓时才画 `backend/`，再在 `project.md` 立一条是第二份说法。
- 第 7 条（先定模块清单再写代码）与第 11 条（已有结构优先）→ 上移 `SKILL.md` 全局规范，成为 S18 / S19。它们不是「项目」的事，改任何一个已有文件都适用。
- 第 8、9 条（依赖怎么写、默认 conda）→ 新建 `references/env.md`。conda 与 uv 都对，判据是场景：最小服务快速验证、开源给外部部署用 uv；脚本级验证、宿主已有重环境可复用用 conda。通用规则是沿用项目原有的，不为了统一增加工作量。
- 第 10 条（Agent 起的测试进程测完就停）→ 删。`session-bootstrap` 的全程约束已有同一条，放在项目规范里会让它看起来只对「新项目」生效。

`project.md` 因此剩五条：`conf/`、`.env`、`scripts/` 落点、启动文件命名、`utils/` 落点。它的定位收窄成「仓里哪个文件放哪」，不含「怎么写」的判断。

否掉把 `env.md` 并进 `SKILL.md` 全局规范：conda / uv 的选择要摆判据和场景，塞进一条 S 规则会把那条撑成两屏。

## ADR-0027 · 2026-10-31 · self-notes-read 改名为 knowledge-base-design；知识文按词条查阅写

工作树里 Markdown 知识库 skill 目录由 `self-notes-read` 改为 `knowledge-base-design`。职责仍是查阅、整理、切篇与书写；写法目标从「初学者短文 + 最少必要示例 + 以正则符号表为唯一范本」改为「词条查阅、前置跟父目录、语法文与用法文分范本」。`name`、清单、README、`.env.example`、术语表与活指针同轮改完。标题不超过四级，不加 `#####`。一次一篇不是硬规则，只在多篇且目标未对齐时用。

否掉保留 `self-notes-read`：名字只说「读笔记」，盖不住切篇与写法设计。否掉把一次一篇写成硬规则，也否掉给拷问访谈 skill 单开知识库约束。

## ADR-0028 · 2026-11-04 · 退役 code-principles

`code-principles` 从工作树退役。写代码判断改走更专门的 skill（`python-standard-coding` / `python-testing` / `react-standard-coding`），不再常驻一份跨语言 13 条。材料曾落 `backup/code-principles/`，现已不保留。

否掉继续留在 `skills/`：它每轮占固定上下文，和专门 skill 冲突时还要再读一遍，收益不够。

## ADR-0029 · 2026-11-01 · 开场只读环境卡，不按日期探测

开场第 5 / 6 步只读 `env_card.json` 的 `commands` / `conda_envs`，本轮默认这些名字可用。不看日期、不跑探测。`env_detect.py` / `conda_envs.py` 留在 `scripts/`，仅用户点名刷新或卡文件不存在时调写入入口。

否掉「日期不是今天就重探」：只读探测不盖戳，每场新对话都判定过期。否掉开场改为自动盖戳（`ensure_today()`）：用户要求去掉日期探测，开场直接认卡上的名单。

日期字段仍由写入入口更新，只当上次刷新记录；开场不拿它当过期条件。

## ADR-0030 · 2026-11-26 · 特定项目的生产 Web 约束进择入包，不进开场、不进写法 skill

公司级生产 Web 红线（JWT 双 Token、Nginx 统一入口、功能数据隔离、缓存 / 对象存储 / 异步任务、上云与容器清单）只对择入的仓成立，套到个人脚本或无登录页会误伤。决定：单独一份 `web-production-pack`，仓内 `AGENTS.md` 点名或用户点名才读。人人会闯的祸（破坏性 SQL、密钥进 git / 进前端存储）仍放开场约束和 Python 项目规则。

否掉拆进 `python-standard-coding` / `react-standard-coding`：会把那些 skill 抬成「所有 Web 都必须双 Token」。否掉恢复 `code-principles` 式常驻跨语言清单：那份已退役（ADR-0028），每轮占固定上下文。否掉写进开场全程约束：开场只放跨任务且没有专门 skill 承接的规则。

## ADR-0032 · 2026-11-27 · 改动入库并进生产 Web 包；开场读项目清单

生产项目上的短分支、直推、合进基准分支、删短分支、中文说明，写进 `web-production-pack` 的 Git 节，不单独立一份 `git-change`。适用项目名单在 `web-production-pack/scripts/_meta/projects.json`（路径相对 `WORKSPACE_ROOT`）。开场第 7 步像读环境卡一样读一次这份名单，不探测；路径命中才套本包。仓内 `AGENTS.md` 点名或用户点名仍可套上清单外的仓。会话索引各 harness 的 Git 节仍只管命令怎么跑；技能仓「同步」仍走 ADR-0002。本仓基准分支名和禁碰分支仍写仓根 `AGENTS.md`。开场因此变成八步，harness 改为第 8 步读。

否掉单独 `git-change`：触发面和本包是同一批生产项目，拆开会让人先找错入口。否掉把项目名写进 skill 正文：换目录只改清单文件。否掉开场读本包全文：只读短名单，命中再加载。否掉收编生态 git-workflow（永远开 PR、英文 Conventional Commit）：和云效实测相反。

## ADR-0033 · 2026-12-02 · archify 改写收编进工作树，交付进项目 docs

上游 `tt-a1i/archify` 原先以联接挂在 `skills/archify` → `preinstall/archify`。画图落在工作区 `.archify/`，总图把各层挤在一张里，块上没有仓库路径。决定：解开联接，把引擎整包复制进 `skills/archify/`，入口用本仓的话重写；源码原型图按层拆 HTML、块写路径、点进去跳转；交付到项目 `docs/architecture/`（没有 `docs/` 就建这一层）。删掉 `preinstall/archify` 后，本目录的 `bin/`、渲染器、schema 仍能出图。

否掉继续当第三方联接：改入口等于改上游副本，下次取源会盖掉。否掉只中译 SKILL、引擎仍指 preinstall：删掉暂存区就画不了。否掉另开一个 wrapper skill：画图这件事已经归这个名字。

## ADR-0034 · 2026-12-02 · archify 不检查、不提示上游更新

本仓收编的 archify 按当前功能使用，不跟上游版本。`finalize` / `deliver` 不再请求 GitHub Pages 上的 manifest，Agent 入口不再读更新提示、不向用户提议升级。关掉的是这条外联和工作流，不是把检查器源码从目录里拆走。

否掉继续默认检查、只靠环境变量关闭：漏设就会出网。否掉整包删掉 `check-update` 等文件：和 `finalize` 缠在一起，本轮不拆引擎。

## ADR-0035 · 2026-12-08 · project-docs 收窄到九类文档；画图归 archify，交接与踩坑归 session-tools

部分被 ADR-0039 替代（2026-12-21）：扩展文档职责与决策记录方式；画图、交接、踩坑的分工和不另建重复文档的约定仍有效。

`project-docs` 原管 12 类文档，逐对检查后发现 5 处重复：`DOC-MAP.md` 与 `SKILL.md` 的文档地图表重复「建/读/改」；`history.md` 与 `adr.md` 都管「为什么」；`engineering.md` 是 `AGENTS.md` / `pipelines.md` 之外的第三份存档；项目交接文档 §5 复述 `architecture.md` 与 `adr.md`；`overview.md` 与 `architecture.md`、archify 产物都在讲「系统长什么样」。决定：

- 画结构图、调用链、数据流、现状结构说明全部归 `archify`，删 `SHOW-FORMAT.md`，其落盘路径并入 archify 的「结构说明」一节。
- 工程踩坑归 `session-tools`（与会话交接、面试题同属「从经历沉淀」），删 `ENGINEERING-FORMAT.md`。
- 项目交接归 `session-tools`，与 `handoff.md` 并列；第 5 节只留技术栈表加一行指针，不复述架构与决策。
- `history.md` 并进 `adr.md` 的「已废止」一节，文件数少一个。
- 删 `DOC-MAP.md`，其内容改成 `SKILL.md` 的文档表五列（只回答哪个问题 / 何时建 / 何时改 / 不要）加逐份格式要点。
- 新增 `docs/system-draft.md`（`SYSTEM-DRAFT-FORMAT.md`）：模块还没定时的认知框架，逐步增加，不写实现细节。

`CONTEXT`、`pipelines`、`todo` 三份格式很短，折进 `SKILL.md`，不再单设文件。`project-docs` 由 12 类文档、11 个文件收成 9 类文档、5 个文件。

否掉保留 `overview.md`：和 `architecture.md`、archify 产物三处都在讲结构，必然漂移。否掉把踩坑并进 `knowledge-base-design`：那边管 Markdown 笔记库书写，会把问答五节撑成第二套格式规范。否掉为踩坑单建 skill：一种文档开一个 skill，固定上下文开销比省下的麻烦大。

## ADR-0036 · 2026-12-15 · team 收进模型表、退役无头 CLI 派活，验收改三级

原先 Cursor 模型表在项目 `.cursor/rules/team-cursor.mdc`（常驻注入），DSH 表在 `~/.agents/team-dsh.md`，派活靠 `dsh-task.cmd` 起无头 DSH。实践中无头派活一次 7–16 分钟且卡住主会话，已被否决；两张表与 skill 正文、项目 `AGENTS.md` 四处抄同一批规矩，出现过时模型名与互相矛盾的条文；收活只看哈希、HTTP、字节，布局错要等用户看页才发现。决定：

- 路由表收进 `harness-team/references/team-cursor.md` 与 `team-dsh.md`，按 harness 各读一份；子代理一律用会话内子代理工具，不起无头 CLI。
- 新增任务说明契约（原 `references/contract.md`）：任务说明必填参数来源与可判定的完成标准；2026-12-17 并入 `harness-team/SKILL.md`，见 ADR-0037。
- 验收分三级：落盘、规则检查脚本、`playwright-cli` 无头截图；打回两次后升档，第三次停手报用户。
- 新教训优先落成项目检查脚本规则，不往正文加一次性禁令。
- 旧表、`dsh-task`、`verify-team`、`clis.md`、`windows.md`、`setup.md`、`limits.md` 移进 `backup/team-headless-cli/`；项目专属事实留在项目 `AGENTS.md`。

否掉留一个三行常驻规则指向 team：`session-bootstrap` 与项目 `AGENTS.md` 已指向 team，常驻规则是第三处入口。否掉保留无头 CLI 作备选：留着就会被用，且与“不挡主会话”冲突。

## ADR-0037 · 2026-12-17 · team 任务说明契约并回 SKILL.md

任务说明契约（角色提示词、改动点、布局框图、参数来源、读取范围、只许改、完成标准、报告）是所有 harness 每次派活都要用的通用约定，不再单独放在 `references/contract.md`；并入 `harness-team/SKILL.md` 的「任务说明契约」一节并删掉原文件。`team-cursor.md` / `team-dsh.md` 只保留各自的路由、工具与 harness 特有规则。角色提示词继续放在 `prompts/` 按角色引用。

否掉继续留 `references/contract.md`：通用规则多一层入口，容易与 SKILL 两处维护、发生漂移。

## ADR-0038 · 2026-12-17 · 跨会话的阶段团队交接归 harness-team

换团队时要交清尚未收活的产物、验收证据和下一批的开工条件，新团队还要核对实际拿到的工作区。交出与接手由 `harness-team` 按需处理，交付位置和保留期限遵循项目约定，不套用固定交接文件名或整仓运维模板。单人会话接续与整个项目移交仍按 ADR-0035 归 `session-tools`。

## ADR-0039 · 2026-12-21 · 开发前的业务场景与需求基线归 project-docs

状态：Accepted（已接受）。用户确认覆盖原有九类文档、补需求基线和跨文档检查。部分替代 ADR-0035 的职责范围与历史记录约定。

背景与问题：按页面逐项记录现行决定，无法从一个新入口查到它挑战了哪些角色、权限和共享数据假设。只扩充 ADR 模板仍会遗漏尚无设计方案的业务问题；为每个阶段各建一份清单又会重复维护相同规则。

决定：在 `project-docs` 内按业务场景维护需求基线，再把架构取舍及后果记入 ADR。沿用 `docs/adr.md` 入口，允许按需分文件；提议与生效结论分开，保留被替代的决定和替代范围。

后果：已有项目不必批量迁移。规则改变时要逐处核对受影响的文档；存在未决问题时，区分暂停的正式实现与可以继续的原型验证。

验证：给出跨角色的入口变化，能追到需求、受影响的路径、决策状态和验收结果；只改变一项结论时，其他仍有效的约定可查。

## ADR-0040 · 2026-12-22 · system-draft 是页面结构的顶层依据

状态：Accepted（已接受）。用户确认 system-draft 优先于 README 与 DESIGN 等展开文档；页面内组件仍归 DESIGN。

部分被 ADR-0041 替代（2026-12-22）：system-draft 改为长期顶层，页面规格并入 DESIGN.md；页面结构优先关系仍有效。

背景与问题：README.md、DESIGN.md 与 system-draft.md 都会写到页面与入口。职责重叠时，Agent 常拿 README / DESIGN 或已实现的原型反过来质疑草稿的页面树。

决定：页面结构、入口、页面层级、访问状态与角色分支、页面间走法以 `system-draft.md` 为准，优先于 `README.md`、`DESIGN.md`、页面规格和原型文档。它们只展开草稿的相应范围，不能新增、删除或改名页面，不能改入口、页面层级、状态分支与走法。业务规则与验收仍以 `requirements.md` 为准；结构冲突先改草稿，再同步下游。规则写在 `skills/project-docs/SYSTEM-DRAFT-FORMAT.md` 的「地位与边界」。

后果：README 与 DESIGN 不能另定页面树；冲突时改下游。草稿不写路由、文件名、原型引用与单页组件，避免把下游细节带回结构层。

验证：只看 README.md 与 DESIGN.md 都查不到独立的一套页面树；按草稿能指出页面、入口与走法，冲突时按「地位与边界」判。

## ADR-0041 · 2026-12-22 · system-draft 长期顶层；后端归 architecture、前端归 DESIGN；文档表唯一权威

状态：Accepted（已接受）。用户确认四项：去除 system-draft 的临时草稿定位；system-draft 保留模块总览，architecture 展开后端，DESIGN.md 展开前端；单页细节和页面规格归 DESIGN.md；SKILL.md 明确唯一权威。

部分被 ADR-0042 替代（2026-12-22）：前端架构独立到 `docs/frontend-architecture.md`，DESIGN 只保留设计系统与页面级 UI、交互规格；其余决定仍有效。

背景与问题：system-draft 同时被写成“模块边界未定时的草稿”和“顶层结构文档”，何时该存在、谁维护模块总览反复被质疑；architecture 与 system-draft 都写模块，页面细节散在 system-draft、DESIGN 和未定义的页面规格里；skill 与项目自己的文档索引各写一部分优先级。

决定：`docs/system-draft.md` 是长期维护的顶层结构文档，写服务分类、入口、页面层级与走法、后端模块总览，不因 architecture 或 DESIGN 建立而退役。`docs/architecture.md` 只展开后端模块边界、数据归属、依赖与协作；`DESIGN.md` 展开前端的页面规格、页面路由、字段、组件、状态、页内交互、前端模块与共用界面；页面规格与单页细节并入 `DESIGN.md`。`SKILL.md` 的文档表与「文档权威」是职责与冲突裁决的唯一权威，项目自己的文档索引与 `AGENTS.md` 只能增补。业务规则与验收仍以 `requirements.md` 为准。

后果：`ARCHITECTURE-FORMAT.md` 不再要求前端模块；`SYSTEM-DRAFT-FORMAT.md` 去掉“模块未定才建”的约束与页内字段示例；`DESIGN.md` 从共用界面扩为前端展开；既有项目的 architecture.md、DESIGN.md 与文档索引需要按此迁移。

验证：system-draft 不含路由、页面规格、规则数值和原型引用；architecture 不含前端模块、页面树和页面规格；DESIGN 含页面规格与路由；SKILL.md 文档表能唯一回答每类事项，项目文档索引不再另排一套职责。

## ADR-0042 · 2026-12-22 · 前端架构独立 docs/frontend-architecture.md；DESIGN 只负责设计系统与页面级 UI、交互规格

状态：Accepted（已接受）。用户确认前端架构独立一个文档专门处理；DESIGN 负责设计系统与页面级 UI、交互规格。

文件名被 ADR-0043 调整（2026-12-22）：`docs/architecture.md` 更名为 `docs/backend-architecture.md`；职责不变。

背景与问题：把前端模块边界、路由、状态 / 数据和页面级 UI 都放进 DESIGN.md，会把界面设计与前端架构混在一份，DESIGN 语义过宽，前端架构没有独立归属；页面规格仍需 DESIGN 专管。

决定：新增 `docs/frontend-architecture.md`，只写前端模块边界、路由与页面框架、状态 / 数据 / 接口边界、前端依赖与实现约束；`DESIGN.md` 只写设计系统与页面级 UI、交互规格（字段、组件、页面内状态、交互与反馈），不再拥有前端模块边界与页面路由。`system-draft.md` 继续做页面结构 / 入口 / 走法与后端模块总览，`architecture.md` 继续做后端展开。`SKILL.md` 的文档表与「文档权威」加入新文档并保持唯一权威。

后果：新增 `FRONTEND-ARCHITECTURE-FORMAT.md`；`ARCHITECTURE-FORMAT.md` 与 `SYSTEM-DRAFT-FORMAT.md` 中的前端引用改指新文档；既有项目要把 DESIGN.md 里的前端模块与路由迁到 `docs/frontend-architecture.md`。

验证：system-draft 不含页面 UI 规格或前端模块细节；frontend-architecture 含模块、路由、状态 / 数据边界；DESIGN 含设计系统与页面级 UI、交互规格，不含前端模块边界与路由；文档表能唯一回答每类事项。

## ADR-0043 · 2026-12-22 · 后端架构文档改名 backend-architecture.md

状态：Accepted（已接受）。用户确认负责后端的 `architecture.md` 重命名为 `backend-architecture.md`。

背景与问题：架构文档已经拆成后端的 `docs/architecture.md` 与前端的 `docs/frontend-architecture.md`。`architecture.md` 只写后端，名字不再表明这一边界，新的合作者容易把它当成整个系统或前后端混合的架构文件。

决定：`docs/architecture.md` 更名为 `docs/backend-architecture.md`，职责不变（后端模块边界、数据归属、依赖与协作）；`skills/project-docs/ARCHITECTURE-FORMAT.md` 同步改名为 `BACKEND-ARCHITECTURE-FORMAT.md`，其引用改为新文件名。现行 skill 与文档引用一并更新。历史 ADR 中保留当时的 `architecture.md` 名称，不作为现行名称。

后果：其它 skill 的项目文档指针改为 `docs/backend-architecture.md`；已有项目要把 `docs/architecture.md` 移到新名并更新文档索引；旧名只留给历史记录。

验证：project-docs 的文档表、格式文件、文档权威与相邻 skill 不再指向 `docs/architecture.md`；`BACKEND-ARCHITECTURE-FORMAT.md` 可达；skill 与仓库校验通过。

## ADR-0044 · 2026-12-30 · 退役 web-production-pack，项目只留 JWT 与连接池规则

本仓删除 `web-production-pack`：`skills-list.md`、`CONTEXT.md`、`session-bootstrap` 的索引、术语、生产项目清单步与各 harness 回退句同轮清掉，开场由八步改回七步。生产项目不再引用该 skill；`oversea-video-consult-prod/docs/implementation-architecture.md` 负责其保留下来的 JWT 双 Token 与数据库连接池两条规则，其余内容不迁入。

否掉继续保留全包：路径前缀、逐一功能一表、旁路缓存、对象存储等条款与本项目现行 `/api/v1`、模块数据归属或实际使用冲突/不适用；Git 短分支与自动 push 也未执行且与项目规则冲突。否掉把九块内容全部迁进项目文档：项目只需要 JWT 与连接池两条，其余已有自己的架构依据。

# 已废止

不是现行法，结论以「现行」为准。原条目无 ADR 编号的保留日期与标题，不补造编号。

## 2026-11-27 · 改动入库曾经单独一份 git-change

- **背景**：工作区怎么开短分支、直推、合进基准分支、删短分支、用中文写说明，曾单独一份 `git-change`；会话索引 harness 的 Git 节只管命令怎么跑。
- **废弃原因**：这套约束只对生产 Web 项目成立，和 `web-production-pack` 是同一批仓。拆开会让人先找错入口。后继 ADR-0032。

## 2026-11-04 · 结构说明曾经并入 project-docs

- **背景**：ADR-0005 把「用最小视图讲清结构」从独立 `show-me` 收进 `project-docs`，现状图落 `docs/overview.md`。
- **废弃原因**：`overview.md` 与 `architecture.md`、`archify` 产物三处都在讲结构。画图统一归 `archify`，结构说明成为它的一节。后继 ADR-0035。

## 2026-10-01 · 前端入口曾经是 self-frontend

- **背景**：工作树顶层只留 `self-frontend`，下面收 `self-react` / `web-clone`；入口文件叫 `BODY.md`，避免 Cursor 递归扫描嵌套 `SKILL.md`。
- **废弃原因**：整份从工作树退役，材料后来也不再保留。后继 ADR-0019。

## 2026-10-01 · 浏览器入口曾经是 self-spyder

- **背景**：`playwright-cli` 收到 `self-spyder/` 下，顶层只留薄入口。
- **废弃原因**：多一层只分流、无额外判据，占固定上下文。后继 ADR-0015。

## 2026-10-07 · 桌面壳曾经进工作树为 self-desktop-ui

- **背景**：窗口、托盘、材质等壳层与页面前端分开，单独立一份 skill。
- **废弃原因**：与 `self-frontend` 一并退出工作树。现仅 `preinstall/self-desktop-ui` 待审，不进工作树。后继 ADR-0019。

## 2026-10-08 · 操作规范不再按「改文件 / Git」分家

- **背景**：曾把 harness 操作细则拆成两份并列文件——按 `AGENT` 分节的文件操作，与独立的 git 流程。
- **原因**：细则的读者是当轮那个 harness，放通用层等于让三个 harness 互相读对方的命令。
- **做法**：改成按 harness 自包含的三份，每份同一套六块。
- **废弃原因**：分家让 git 与文件操作各占一页，一个会话常要读两份才拼得出全貌。后继 ADR-0011。

## 2026-10-12 · code-principles 去 self- 前缀

- **背景**：`self-code-principles` 改名为 `code-principles`，13 条正文当时仍在工作树。
- **废弃原因**：随后整份退役，材料已不保留。后继 ADR-0028。
