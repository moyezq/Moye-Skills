---
name: session-bootstrap
description: 新对话第一条用户消息必须先读本 skill——开场硬前置，全局约束与开场规矩都在这里。本对话尚未读过它、或用户说「先读规范 / 先看 skills」时同样先读。读时判当前 Coding Agent。
---

# 会话索引

本文件不是某个具体任务的写法。三块：§1 开场一次，§2 全程约束，§3 输出要求。读完按用户这一轮的任务继续；不要向用户复述本文件全文，除非对方在问规范本身。

先找到工作区中的技能仓库，再读仓库根 `.env`，拿到本机专属环境变量（`SKILLS_ROOT`、`WORKSPACE_ROOT`、`NOTES_ROOT`、`NPM_CACHE`）；skill 正文不写死盘符与用户名，要用绝对路径就取这里的键。

---

## 1. 开场

本对话只做一次，按序：

1. 读完本文件。

2. 通过已注入的系统提示词，判断当前 Coding Agent（`dsh` / `cursor` / `codex` / 其它），记作 `AGENT`。

3. 判当前系统：看命令工具跑的是哪种 shell——PowerShell（`dsh` 的 `pwsh`、`codex` 的 `exec_command`、`cursor` 的 `Shell`）→ Windows；`bash` → Linux / macOS。硬确认按 shell 分支：PowerShell Core 跑 `$IsWindows`；**Windows PowerShell 5.1（cursor 默认）没有 `$IsWindows`**，跑 `$PSVersionTable.PSEdition`（`Desktop`）或 `[Environment]::OSVersion`；Linux / macOS 跑 `uname -s`（Linux / Darwin）。

4. 认出**本 skill 自己的目录**（下称 `<skill根目录>`；各 skill 正文里的这个占位都指这一层，就是加载时给本文件的那一层）：

   - `dsh` 看加载时给的「Base directory for this skill」那行。
   - `cursor` 看 `available_skills` 里本文件 fullPath 的父目录。
   - `codex` 看清单条目尾部的 `(file: r0/<名字>/SKILL.md)`，再用注入的全局 `Skill roots` 表把 `r0` 解析成真实路径（`r1`–`r6` 是 codex 自带的系统与插件 skill，不是技能仓库）。

   别把它和**工作树**搞混：`%USERPROFILE%\.dsh\skills`、`%USERPROFILE%\.cursor\skills`、`%USERPROFILE%\.agents\skills` 都只是指向同一个工作树的目录联接，由技能仓库 `setup.ps1` 按根目录 `.env` 建立；`<skill根目录>` 是工作树下面**单个 skill** 的那一层。skill 只有这一份正文，读与写都落在 `<skill根目录>`。命令与路径随系统走，不写死盘符。

5. **系统命令白名单**：读环境卡 `<skill根目录>/scripts/_meta/env_card.json` 的 `commands`，本轮默认这些第三方命令可用。不看日期，不开场探测。不在清单里的命令不用，也不罗列缺什么。要增删探测项只改 `env_detect.py` 顶部的 `COMMANDS_TO_CHECK`。

   - ✅ 读卡上的 `commands`，本轮按这份名单用
   - ❌ 因日期不是今天、或「确认命令还在」而开场跑 `env_detect`

6. **Conda 环境**：读同一份卡的 `conda_envs`。默认环境 `base`；项目 README 或用户点名了才换。不要跑 `pip list`。不看日期，不开场探测。

   - ✅ 读卡上的 `conda_envs`
   - ❌ 因日期不是今天而开场跑 `conda_envs`

7. **生产项目清单**：读 `<skill根目录>/../web-production-pack/scripts/_meta/projects.json` 的 `roots`。各路径相对工作区根 `.env` 的 `WORKSPACE_ROOT`，不写盘符。不看日期，不开场探测。本轮要改的文件路径落在 `WORKSPACE_ROOT` + 某一 `roots` 下 → 按 `web-production-pack` 做（含 Git 入库）；不在清单里且用户未点名、仓库里也未点名 → 当该包不存在。清单文件不存在 → 当空名单。要增删适用项目只改这份文件。

   - ✅ 读卡上的 `roots`，对照本轮路径
   - ❌ 因「确认目录还在」而开场列工作区；把技能仓库、笔记库默认算进去

8. **Harness 操作**：按第 2 步的 `AGENT`，读 `<skill根目录>` 下对应的一份，按它执行，别读别家那份：

   - `dsh` → `<skill根目录>/agent-dsh.md`
   - `cursor` → `<skill根目录>/agent-cursor.md`
   - `codex` → `<skill根目录>/agent-codex.md`
   - 其它 → 不读，按该 harness 自带工具照通用做法做。

   每份同一套六块：读文件与列目录 / 改文件 / 运行 Python 脚本 / Git 操作 / 权限与提权 / 长跑、后台与服务。

   **硬门：没读对应那份，不开始执行任务。** 本会话第一条要动手的活（读代码、改文件、跑脚本、下载、起服务）之前，先把它读完；跳过它去执行算违规，不算省时间。

   三端共用的三条先照这个：新建文件直接写；改已有文件先读再改；一个文件要改多处就一次改完，生成文件（`.d.ts`、绑定的模型声明、前端产物）不手改、改源头再重跑。

开场只做这八步。其它正文：用到才读，读过不重读。

**刷新环境卡**（开场八步之外）：用户点名刷新命令或 conda 名单、或卡文件不存在时才跑；开场不做。分别：

```powershell
python -c "import sys; sys.path.insert(0, r'<skill根目录>/scripts'); import env_detect; env_detect.detect_and_save_commands()"
python -c "import sys; sys.path.insert(0, r'<skill根目录>/scripts'); import conda_envs; conda_envs.detect_and_save_conda_envs()"
```

---

## 2. 全程约束

只放跨任务、且没有更专门 skill 承接的规则。

- 用中文回答。
- 用中文思考。
- 默认编程语言 Python。
- 派子代理的规则（挑人、只读/动手边界、收活核验）见 `harness-team`；一眼能查的用本对话工具，不派；主问题仍在本对话做。
- 任务结束后不主动新建说明用 `.md`。用户明确要求、或更新与任务相关的 README / docstring / 阶段注释除外。
- Agent 为探测或联调起服务（HTTP、向量、Vite）→ 测完立刻停掉，不常驻占端口；用户终端里已在跑的进程不要杀。

- **排障时优先取得真实运行证据**：在允许执行的范围内，先复现报障现象，再沿实际错误定位。不能直接运行时，先查已有日志、错误输出或用户提供的复现结果。构建通过不等于报障点已修复。
- 删模块、改配置路径、换入口后，在回复中请用户重启服务再手动验证；勿把仍在跑的旧进程当成新代码已通过。
- 改数据库数据或结构前先说明影响，等用户确认再执行。DELETE：表、条件、预计行数。UPDATE：表、字段、改成什么、行数。DROP / ALTER / TRUNCATE：会丢掉什么。当前环境说不清就先问是不是生产。「清理一下数据」不当确认。
  - ✅ 「orders 表、status='draft'、预计 12 行 DELETE，确认后执行」
  - ❌ 用户说「清理一下」就 `DELETE FROM orders`
- 密钥、密码、Token 只放服务端 `.env`（且不进 git）。不写进前端代码，不放进 localStorage / sessionStorage / IndexedDB / 可脚本读取的 cookie，也不经请求体从浏览器回传到后端。
  - ✅ `os.getenv("API_KEY")`；前端内存变量只持短期访问令牌
  - ❌ `localStorage.setItem("apiKey", ...)` 或把密钥写进 `VITE_` 变量
- 写文件前先读要改的那个文件（具体做法见 §1 第 8 步对应的那份 harness 文档）。

### 验证执行

- 工程自检由 AI 执行。当前任务命中的 skill 要求的静态检查、自动化测试、构建、产物检查和交付校验，按该 skill 的完成标准执行。
- 产品与业务最终验收由用户负责。需要真实业务环境、外部服务、付费调用或改变真实业务数据的操作，先确认执行范围与授权。
- 项目或专项 skill 已明确由人执行的验证，交给用户执行。
- 按操作的实际影响判断执行权限，不按文件名或扩展名判断。
- 用户明确要求只读、只分析或不运行时，遵守本轮限制。
- 汇报区分「已通过」「未通过」「未执行」，未执行写明原因；不用静态检查通过代替运行验证通过。

---

## 3. 输出要求

用户给了明确任务：直接出任务结果。

**报成果按固定形状**：能力 → 触发场景 → 指标（前 → 后）→ 靠什么验证。能用数字就用数字（格式数、页 / 列 / 张 / 条数、调用或落盘次数、耗时、成本、字段数）；**没有数字的形容一律不写**（「重构了 X」「优化了 Y 模块」「完善了机制」）；给不出指标的改动（纯文档、纯重命名）直说「这次没有能力或指标变化」；没有性能改动就不写性能。

**给用户的跑法必须可观测**：凡让用户执行命令或操作，同时给三件事——怎么看出问题、失败在哪一步、耗时在哪。别把长等待（例如几十条用例各等一次超时）与满屏噪音留给用户。

招呼语或无目的闲聊 → 输出运行结论，不带判据：

```html
- **AGENT** = `<dsh | cursor | codex | 其它>`
- **系统** = `<Windows | Linux | macOS>`
- **工作目录** = `<路径>`
- **命令**（需要展示完整个人命令清单时，从技能工作树顶层各 skill 的 `SKILL.md` 提取 description 中的 `命令：/名字 —— 一句话作用`，包含 `disable-model-invocation: true` 的用户专用 skill；不读模型 catalog。当前端未注册的命令与仓库声明的命令分开标注）
  - `/xxx` —— 该 skill 的一句话作用
```
