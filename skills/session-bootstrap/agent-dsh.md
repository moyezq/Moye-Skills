# dsh 操作规范

会话索引 §1 第 7 步按 `AGENT` 读本文件：`AGENT` = `dsh` 时读这一份，别读另外两份。以下都是本机实测过的做法。

工具集：`read` / `write` / `edit` / `grep` / `glob` / `pwsh`。PowerShell 内建始终可用。

**§1 是每次调用工具前的检查，不是读过就结束的背景知识。** 读文本用 `read`、找内容用 `grep`、每条 `pwsh` 开头先设 `[Console]::OutputEncoding=[Text.Encoding]::UTF8`；选错工具即使结果正确，也按本步未完成处理。

## 1. 读文件与列目录

- 找文件名 → `glob`：`path` 给最小父目录，pattern 收窄（`src/**/*.ts`）。
- 找内容 → `grep`；不要用 `Select-String` 代替。要看上下文再 `read` 命中文件。
- 读文件 → `read`，长文件用 `offset` / `limit` 接着读。**读 Markdown、源码、配置只用 `read`；不要用 `Get-Content`、`cat`、`sed`、`head`、`tail`。**
- 要清单 / 媒体 / 二进制 / 刚落盘的文件 → `Get-ChildItem -LiteralPath <父目录>`。
- 工具输出被截断时会给出一个 spill 路径 → 用 `read` 或 `grep` 那个文件取全量。
- **大文档先定位再分段读**：超过 200 行或 20KB 的文件（长规范、长日志、长记录）不整篇读。先读开头 40–80 行的目录 / 摘要 / 结论，再用 `grep` 按标题、编号或关键词定位（输出 `path:line`），最后只对命中处用 `read` 的 `offset` / `limit` 读相关段落（单次 ≤80 行）。读到的内容已能回答当前问题就停，不为“看全”继续展开。
- **长输出只留结论与关键行**：命令输出（测试结果、日志、diff、清单、网页正文）不要整段复述、整段塞进回复或上下文。只摘要结论、命中的关键行和必要原文（≤5 行，带来源 `文件:行号`）；确实要保留全量时落 `$env:TEMP` 下的临时文件，给路径并按需用 `read` / `grep` 取段落。
- **用户贴来长文**：先说明要回答的具体问题，只取与问题相关的段落；不复述全文，不把全文转存进工作区或回复。用户坚持“整篇读 / 全文回贴”时，先说明会挤占上下文，给出摘要 + 关键段，或请用户给文件路径后按大文档规则分段读。
- 每条 `pwsh` 命令的**第一条语句**先设 `[Console]::OutputEncoding=[Text.Encoding]::UTF8`（管 PowerShell 自身回显）；命令里有 python 子进程输出时，还要设 §3 的 `$env:PYTHONUTF8='1'`。两者分管不同输出，**只设一个仍会乱码**。
- 不要为了少一次工具调用，把列目录、读文本、搜内容混进同一条 `pwsh`；三类分别用 `Get-ChildItem`、`read`、`grep`。
- 不要用 Shell 反复 which 探命令；要知道有哪些命令，见会话索引 §1 第 5 步。

✅ 读文本用 `read`，找内容用 `grep`；需要 `pwsh` 时命令开头先设 Console 编码。

❌ 用 `Get-Content -Raw` 读 Markdown；用 `Select-String` 搜内容；只设 `$env:PYTHONUTF8` 不设 Console 编码；一条 `pwsh` 里列目录顺带读文件。

## 2. 改文件

- 改已有文件：先 `read`，`old_string` 从刚读到的输出里**原样复制**。凭记忆重写会因缩进、省略行、错字而失配。
- **同一文件本次会话第 2 次及以后的写操作之前，再 `read` 一次它。** 第一次的读信用会被后面的写耗尽：连改同一文件时那个「别人刚写过」的兜底不会响，失配只在你手里炸。要再改就再读，成本一次工具调用。
- **`new_string` 不许比 `old_string` 少行**：少行就是删数据，落盘前必须答得出「少掉的那行去哪了」。要新增内容就把锚定的那行原样带回来再加。
- **同一个 `old_string` 失配两次就换 `write` 整份覆盖**，不试第三次——第二轮还失配，说明你手上的文件与你以为的不是同一个东西，再试就是赌。
- 一个文件要改多处：一次 `edit` 改完，不发多次小改。`old_string` 必须唯一，多处相同时带上下文或 `replace_all`。
- 只有新建或整份替换才用 `write`。
- **生成文件不手改**：`.d.ts`、绑定的模型声明、前端产物这类由构建或生成命令写出的文件，手改下一次生成就被覆盖。要变就改生成它的源头，再重跑那条命令；跑完这些文件都变了，接着改先重读。
- 写工具会拒三种：`old_string` 失配、`old_string` 命中多次、`file changed since it was read`（别人刚写过）。**撞到任何一种就重读一次再改，不要靠重试。**

## 3. 运行 Python 脚本

- 解释器用 `python`（PATH 上就是 base），某个环境用 `<envs>\<环境>\python.exe`。**`conda activate` 在非交互 shell 里静默无效**：不报错、`CONDA_DEFAULT_ENV` 为空、`python` 落到 base。
- 输出有中文先设 `$env:PYTHONUTF8='1'`，否则重定向落盘是 GBK，读回来是乱码。
- 命令的 stdout 会被工具截断，长输出按第 1 条取 spill 文件。
- 非交互 shell 里 stdin 类提问**立刻 `EOFError`**（实测 `input()` 0.1s），不用为它设防；读控制台的凭据提示是另一回事，见 §4。
- 起带空格参数的外部命令**别用 `Start-Process -ArgumentList`**（它按空格切开）：`-c 'import conf; print(1)'` 到了解释器只剩 `import`，报 `SyntaxError` 却看着像跑过了（实测 9 条探针全是假 ok）——直接 `& <解释器> -c "…"`，或把代码落成 `.py` 再跑。
- 量"有没有卡住"用 `$p.WaitForExit(<毫秒>)`（返回 bool）再看 `$p.ExitCode`；`Wait-Process -Timeout` 出错会静默返回、`$p.HasExited` 仍是 `$false`，把刚起 0.1s 的进程误报成 HUNG（实测 6 条假 HUNG）。
- **装依赖先问**：`pip install` / `uv pip install` 装 GB 级依赖（`torch`、CUDA 运行时、解包后 1GB+ 的任何包）之前必须问用户。先看本机已有环境能不能复用（`nvidia-smi` 有卡、`$env:Path` 里已有解释器就先查它），**不要默认装 CPU 版**——装了 CPU 版，后面所有耗时测量和"跑不跑得动"的判断全部作废（2026-10-25：有 3060 却装了 2.94GB CPU torch，模型被逼到 CPU 上 5s/次，这组延迟数字不能代表 GPU）。

## 4. Git 操作

**本地**：`status` / `log` / `diff` / `add` / `commit` 照跑。

**克隆**：`git clone` 到 **5 分钟没有字节落地**就停，不试第二次。本机 github 直连不通是已知的（见 §8）——先按 §8 挂代理，或直接取 tarball（`https://codeload.github.com/<owner>/<repo>/tar.gz/refs/heads/<branch>`，比 clone 快且可断点续取），或请用户给。**不要 clone 失败后换 tarball、又换镜像连试**：每换一次都是几分钟，换之前先把"要什么、为什么要"说清。

**远端**：`<仓库根目录>` 指**仓库根**（`.git` 与 `.env` 都在那一层，不是 `skills/`）。默认走下面这条 PAT 形式：`-c credential.helper=` 去掉凭据助手，`-c $instead` 把 SSH 地址改写成 HTTPS。凭据助手或交互口令一介入就可能**挂死到超时**，所以不重试、不等待。（2026-10-08 复查：本机 SSH 免密可通时 `ls-remote` 5.9 秒就返回，「必挂死」不成立；按这条形式走仍然是对的。）`$pat` 读自 `<仓库根目录>/.env` 的 `GITHUB_PAT`（不打印、不外传）：

```powershell
$instead = "url.https://x-access-token:$pat@github.com/.insteadOf=git@github.com:"
git -C "<仓库根目录>" -c credential.helper= -c $instead <fetch|pull --ff-only|push>
```

`GITHUB_PAT` 缺失、失效，或写被远端拒绝时，把 `git push` 交给用户在**自己的终端**跑；同一轮报文件清单与 message。`-c $instead` 会把 token 拼进 URL——任何输出落进文档或发给用户前先 `-replace` 洗掉。

**状态分派（三端共用）**：`git -C "<仓库根目录>" status -sb` 首行是 `## 分支...上游 [ahead N, behind M]`，其后每行一个改动文件。没有 git / 不在仓库里 → 跳过用本地继续；有改动文件行 → 报 dirty 不结束（dirty 只挡 `pull`）；首行无上游 → 报无上游结束。`ahead>0` → 报领先并问是否 push；`behind>0` 且干净 → `pull --ff-only`；两者都>0 → 报分叉结束；都为 0 → 不说话。用户说「同步」＝授权 `commit` 一条并 `push`；没听到就只问。

`commit` / `push` 仅用户明确要求时做，禁止 force，分叉只报告。要验证远端写路径（例如怀疑凭据或远端配置）时，只在 `probe/<时间戳>` 临时分支上做：`push --dry-run origin main:refs/heads/probe/<时间戳>` 零副作用；真要写就去掉 `--dry-run`，写完立刻 `push origin --delete probe/<时间戳>`。不碰 `main`、不 force、不改 remote 配置。

本文件只管在这个 Agent 里怎么跑 git 命令。技能仓库「同步」仍走本节状态分派。

## 5. 权限与提权

三种文件策略：`read-only` / `workspace-write` / `danger-full-access`。`workspace-write` 下，子进程（`pwsh` 里跑的 python / git）能不能写，看路径落在哪一列：

| 路径 | 子进程 | `write` / `edit` 工具 |
|---|---|---|
| 工作区根，以及本次会话新建的目录 | 可写 | 可写 |
| **会话开始前就存在的子目录**（仓库树本身，含 `.git/`） | **被拒** | 可写 |
| 工作区外（conda 环境目录、用户目录） | **被拒** | — |

要落盘的活先看输出目录在哪一列：入库写 `data/`、`pytest` 写缓存、`git commit` 写 `.git/` 都落在第二列 → 切**完全权限**，或交用户终端。读取与 `write` / `edit` 工具不受这一列限制。（2026-10-08 实测：一个仓库里 `.git/`、`skills/`、某个别的项目的 `tests/` 三个子树全被拒，工作区根可写可删；`pytest` 跑完仓库里一个新 `.pyc` 都没有。）

- 被拒的报错有两种写法——裸 `Access to the path … is denied`，或带 `[sandbox: file access denied under …]`：**按路径判自己在哪一列，不要按报错文案判，也不要去修文件权限**（两者都与 DACL、只读位、完整性标签无关，补完全控制不改变现象）。
- `pip install` 写 conda 环境目录落在第三列。
- **例外一（起局错）**：沙箱**给自己授不上写权**时报 `SetNamedSecurityInfoW failed (Win32 5): grantWrite(<路径>)`，连工作区根都写不了，症状是**裸 `Access denied`**、不带策略标记。**重试无用**——要起受限子会话，工作区放 `%TEMP%` 之类，别放仓库里子树。
- **例外二**：目录缺 `WRITE_OWNER` 时授权也落不下去；这一种才轮到修文件权限，但同一会话内补完不保证立刻生效（授权是起局时落的）。
- 被拒时的两条路：把那条命令交给用户终端，或对**同一条命令**提权一次（一次一个批准）。
- 批准提示关闭时会话里，提权请求会被直接拒；这时只走用户终端，不反复申请。工具输出里可能同时出现 `[sandbox: escalation available — retry this exact command once with sandbox_permissions …]`，别被它带着反复申请。

**另一类被拒：目录的 mode**（不在三种策略里，也不是文件权限）

- 环境：受限子进程（`read-only` / `workspace-write`）；完全权限下没有这个问题
- 场景：脚本要个落盘目录；用例要用 `tmp_path` / `tmpdir` / `tmp_path_factory`——报错栈落在 `_pytest/pathlib.py` 的 `os.scandir` 就是这一条
- 操作：不用带 mode 的建法（`os.mkdir(p, 0o700)`、`tempfile.mkdtemp()`、`TemporaryDirectory()`、`tmp_path` 系）——它们建的目录创建者自己列不出、写不进、也删不掉（`WinError 5` / `EACCES`；补权限、修 ACL 都不解决）
- 步骤：`(Path(tempfile.gettempdir()) / "<名字>").mkdir()`；pytest 里换成项目已有的目录夹具，没有就按这一行补一个；整个仓库的测试都要 `tmp_path` 又没有这种夹具时，切完全权限跑

## 6. 长跑、后台与服务

**没有一条活可以在没有上限、没有进度的情况下跑**——跑一小时的静默任务等于卡死，而且没人会发现。

- 上限：每个等待都自带上限（连接、读、子进程、重试次数），熔断只是全都失效时的兜底——脚本见 `python-standard-coding` → `references/script.md`「运行上限」（默认 5 分钟，更久先问，拉起的子进程也要收）；测试见 `python-testing`「pytest.ini 第一版就带超时强杀」；前台调用 `timeoutMs` ≤ 120000。
- 进度：每批 / 每阶段打一行并 `flush=True`；一行不出的长活按卡死处理。
- 追踪：分钟级任务用 `run_in_background` 拿 job id，起完去干别的、完成会通知，不要 busy-poll、不重复起同一个 job。前台只跑秒到分钟级的活——前台的活只有「超时转后台」这一层保险，提前中止就什么都没有：没有 job id、没有通知、进程还活着。
- 收尾前用 `job_output` 收未读结果、`job_kill` 停掉不再需要的 job，不留后台任务。
- **停作业与中止一轮都只杀 pwsh 外壳，孙进程会活下来**（兜底）：`job_list` 显示 killed 而端口仍被占；被中止的 `pytest tests -q` 曾成孤儿、自旋一小时烧 3400s CPU，而同一命令正常 21s。每次停 job 或中止一轮后查一遍：`Get-Process python -ErrorAction SilentlyContinue | Select-Object Id,StartTime,CPU,Path`。
- 收孤儿用 `Stop-Process -Force` 或 `psutil`；**别用 `taskkill`**——受限沙箱里实测 `ERROR: Access denied`，连自己刚起的子进程都杀不掉。
- 按命令行模糊匹配杀进程会**连自己一起杀**：匹配串出现在你自己（或 pwsh）的命令行里时，先杀的就是自己（实测 exit 15、半轮探针白跑）。按 pid 精确杀；非要模糊匹配就把匹配串拼出来（`"dsh-probe-" + "marker"`），匹配时跳过自己与父进程的 pid。
- **模型接口 500 / 503**：保留日志 `failure.message` 里的 `request_id` 原文（例：`Internal Server Error (request_id: 2921ea5a-c6cd-41bd-8c44-945113b3acf8)`），交给模型服务方排查。不要改写、截断或删掉该 ID；不要把上游 5xx 当成本地代码失败，也不要用整篇文档反复重放加重上下文。
- 起服务（HTTP、向量、Vite）：起 → 验端口 → 测完立刻停，不常驻占端口。用户终端里已在跑的不要杀。
- 杀进程前先认身份：`Get-Process` 看 `Path` 与 `StartTime`，`netstat -ano` 看监听端口的 PID，确认是自己的孤儿再杀。跨会话的进程在受限子进程里**可能列不出来**（实测别人会话起的 8030/8031 不在 `Get-Process` 里、在 `netstat -ano` 里）——列不出来时，监听端口的按 `netstat` 的 PID 判，别当成已退出。
- **卡住的上限是分钟，不是"再试一次"**：一个活超过 **10 分钟**没有进展就停手汇报（卡在哪、还差什么、需要用户做什么），不写第二版下载器、不加第二层重试、不换协议再试。2026-10-25 为下 1.7GB 权重手写了三版并行下载器（无重试 → 大小校验误判"已完成" → 全量重下），白耗约 25 分钟。下载权重与大文件默认不做，见 §10。

## 7. 浏览器操作

要开网页、读页面、填表、走查界面、看请求与 console 输出，**优先用 `browser-skill` skill 带来的 `browser_*` 工具**：`browser_session` / `browser_page` / `browser_inspect` / `browser_interact` / `browser_tabs` / `browser_assist`。它们驱动用户已登录的 Chrome，任务跑在插件自己开的一个 Agent Window 里，用户看得见、能接管。

1. 调 `skill` 加载 `browser-skill`——工具的 schema 这时才注入，没加载就调会报 `unknown tool "browser_session"`。
2. `browser_session({action:"start"})` 拿 `sessionId`，后续每个调用都带 `session`；结束时必须 `browser_session({action:"stop", session:"<id>"})`。

- ✅ 读用户已登录的页面、在真实站点上点一遍、看某次点击发了什么请求 → 加载 `browser-skill` 后走上面两步。
- ❌ 起 `playwright-cli` 自己开一个 Chromium 去撞登录墙；❌ 用空白配置反复打开同一个站点。
- 独立环境能完成的团队自动化视觉验收（`playwright-cli` 无头截图）不在本节范围，按 `harness-team` 的规则走。
- 用法细则（会话与标签页、ref 失效后重观察、观察/快照/截图/调试的取舍、借用用户标签页、人工接管）以 `browser-skill` 正文与它按需加载的 `references/` 为准，本文件不复述。
- 连不上时跑 `bsk doctor`：`extension connected` 一行就是浏览器连接状态。

## 8. 外网取数

- 要网页正文用 `read_page`；`web_fetch` 只当备份——本机打到 github / huggingface 一律 `fetch failed`。
- 找来源用 `web_search`，拿到 URL 再 `read_page` 取正文；社区讨论用 `x_search`。
- 私网、要登录态、要点按钮的页面走 §7 的 browser-skill，不拿 `read_page` 撞登录墙。
- shell 出网被禁（`SEC_E_NO_CREDENTIALS`）就别换 `Invoke-WebRequest` 再试一遍；能出网时 github 走 `curl.exe -x http://127.0.0.1:7897 -L -o <文件> <url>`。
- 取回的正文只进上下文、不落盘；要文件自己写，落点按 §9。

## 9. 一次性产物

探测脚本、抓包转储、会话副本、日志落 `$env:TEMP`——dsh 给本会话建的 `dsh-*` 临时目录，工作区外唯一可写的位置，随会话回收；工作区与产品自己的数据目录（`<dataDir>/scripts/`、`<repo>/flows/`）不放。

- 结论先写进该项目的 `docs/`（或 skill 的 `references/`），再删源文件；同一形状用到第二次才留下。
- 留下时带「用途 / 用法 / 依赖 / 输出位置」四行头部，并原样跑一次；搬过家、改过名再跑一次，跑不动就改到能跑或删掉。
- `playwright-cli` 的 console 日志与 `page-*.yml` 默认落 cwd 的 `.playwright-cli/` 且默认无上限（实测单个 console 日志 62 MB）。在 `open` 那条命令里一并设 `$env:PLAYWRIGHT_MCP_OUTPUT_DIR = "$env:TEMP\playwright-cli"`（`open` 不认 `--output-dir`）；`~/.playwright/cli.config.json` 的 `outputMaxSize` 是兜底淘汰，32 MB、最旧的先删。

## 10. 外部模型、权重与重依赖

要在本机验证一个外部模型，**先给方案，再问一句，等用户点头**。方案只给四样东西（此时不动手）：官方部署文档链接、权重在哪个仓库、是哪几个文件（名字与大小）、下载命令、最小验证请求（一条 `curl` 或几行 python）。用户说可以，才下权重。

- **权重不自己下**：沙箱里下载既慢又不可靠（单连接 0.6MB/s、CDN 会 `SSL EOF` / `IncompleteRead` 断流、`huggingface_hub` 的符号链接探测会因 `0o700`/chmod 被拒直接崩）。下不下、下到哪、用哪个量化版本，由用户定。
- **重依赖不自己装**：`torch` 这类按 §3 先问；别默认 CPU 版，别为一次验证再建第二个完整环境（实测一个 CPU venv 3.3GB、HF 缓存里同一份权重被存两份 3.3GB）。
- **先跑通最短路径**：假端点 / `--self-test` / mock 先把请求、解析、统计跑通，再碰真实权重；环境问题堆着的时候不继续拉数据。
- **结论落 `docs/`**（选型、实测数、为什么否），**探针脚本留 `scripts/`**（不带权重也能复跑 `--self-test`）；权重不进仓库、不进工作区。
- 判"这个尺寸值不值"时，延迟要在目标硬件上量；由 CPU 兜底量出来的延迟不能拿来否掉整条技术路线。

## 11. 任务列表（todo_write）

`todo_write` 是**整表替换**：每次调用都要重发完整列表，没有单点更新；`content` 就是条目标识，改名等于换了一条。它只是"当前回合的计划快照"，不是自动进度条——DSH 不推断哪一步做完了，UI 只渲染最后一次写入；回合结束时不清空，下一回合开始才清空。所以**不主动更新，面板就会一直停在旧状态**（典型：1 进行中 + N 待处理，直到回合结束）。

### 11.1 什么时候用

- ✅ 多步骤、跨文件、跨阶段、预计超过 10 分钟的任务；开工前先列 3–8 条，动词开头、一条一个可验收结果。
- ✅ 用户明确要求"用任务列表/看进度"。
- ❌ 单步任务、纯问答、一条命令能完成的事——不要为了"显得有条理"建表。

### 11.2 每次怎么写

- **整张表一起发**，不要只发改动项；不要依赖上一次调用里的列表。
- **顺序工作只保留一个 `in_progress`**；并行/子 agent 真正同时在跑时才标多个。
- `pending`（未开始）/ `in_progress`（现在做）/ `completed`（已验证完成）。
- `content` 用短祈使句，保持稳定；不要加序号、状态、时间戳，也不要每次改写措辞。
- 不要把它当日志：只在计划项完成或切换时更新，不为每次工具调用/文件读写重发整表。
- 已完成但后面又发现问题：改回 `in_progress` 并在正文说明；不要悄悄把 `completed` 改成 `pending`。
- 空数组 = 清空列表；只有确实不需要展示时才用。

### 11.3 什么时候必须更新

1. **开工前**：一次写入完整计划，第一项 `in_progress`。
2. **每完成一项**：立即重发整表，把该项标 `completed`，下一项标 `in_progress`；不要攒到最后批量改。
3. **阶段切换 / 长时间工具链之前**：至少保证"当前正在做的那一项"是 `in_progress`。
4. **最终回答前（硬门）**：必须做一次收尾写入——能完成的标 `completed`；确实做不完的保持 `pending` 并在回答里列出；**不允许**带着 `in_progress` 结束回合。被阻塞时把该项改回 `pending`，在回答里说明阻塞原因。
5. **工具报错时**：读错误（空 content、重复 content；若当前配置不允许并行，多个 `in_progress` 也会被拒），改正后整表重发；同时核对返回的 `counts` 与意图是否一致，不一致就再发一次。不要忽略错误继续。
6. **委派子 agent 时**：父会话的列表里要有"委派 X"这一项，子 agent 返回后标完成；子 agent 的列表是它自己的，不会出现在父面板。

### 11.4 为什么必须收尾

DSH 的 `todos` 投影是 last-write-wins：`todo/write` 时更新，`turn/start` 时清空，`turn/end` 时保留。也就是说，回合结束后面板仍会显示最后一次写入的 `in_progress`，看起来像还在跑；直到下一条用户消息才清空。**收尾写入不是形式主义，是防止面板对用户撒谎。**

### 11.5 与其他规则的关系

- 任务列表不能替代 §6 的进度输出：长任务仍要每批/每阶段打一行并 `flush=True`；面板是给用户看的摘要，日志是给排障看的证据。
- 任务列表不能替代验证：`completed` 只代表"这一步做完了"，不代表"整体验收通过"；最终结论仍按 §3/§6 跑真实验证。
- 任务列表不能替代交接：上下文快满或换会话时，仍要按 `session-tools` 的交接流程写固定指针文档。
