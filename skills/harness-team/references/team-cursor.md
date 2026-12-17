# Cursor 下派活

Harness 是 Cursor 时读这一份。子代理工具是 `Task`，按下表填 `model`。

## 路由表

| 档 | 模型 | 派什么 |
|---|---|---|
| 主 Agent | Grok 4.6 | 开轮、定契约、挑模型、验收、打回、写交接 |
| 子代理 · 默认 | Composer 2.5（`composer-2.5`） | 契约已给全文件、定位和旧/新片段的定点改；单页 HTML/CSS |
| 子代理 · 上一档 | Grok 4.6（`cursor-grok-4.6-high`） | 跨 3 个以上文件、要先查定位、写规格与控件框图；Composer 打回一次后的重做 |
| 交给用户在 DSH 跑 | 见 `team-dsh.md` | 英译中、词典填空、长文档、调研稿、分析报告 |
| 用户手切 | Opus 5.5 | 跨模块架构、规范拍板、子代理产出冲突裁决、上线前总审；主 Agent 拿不准就先问用户 |

- 不派内置浏览器子代理；视觉验收由主 Agent 自己用 `playwright-cli` 截图。
- Composer 额度用尽：停手告知用户，不换别家模型。

## 角色提示词

- 产品经理：`prompts/role1-pm.md`
- 后端：`prompts/role2-backend.md`
- 前端：`prompts/role3-frontend.md`
- 文档：`prompts/role4-docs.md`
- 架构：`prompts/role5-architecture.md`
- 翻译：`prompts/role6-translation.md`
- 媒体：`prompts/role7-media.md`

派角色时，在任务提示词前贴对应角色全文；项目规范、目录与验收由任务提示词补充。

## 任务记录

Cursor 下任务记录遵循项目约定：项目有任务目录或指定文件就按约定用；项目允许但未约定时用 `tasks/<日期>-<名>/`；项目禁止建任务目录时留在会话内，不写入仓库。

## 交给用户在 DSH 跑的活

主 Agent 交三样，交完不等，继续主流程：

1. 项目允许落盘时，任务记录目录下的 `<序号>-<角色>.prompt.md`
2. 聊天里一段可直接粘贴的提示词正文
3. 验收清单：产物路径、条数、禁词 0、待确认 0、禁止改的文件

用户回一声「跑完了」，按清单用 Grep、字节数、条数收活；不读 DSH 日志正文。

- ✅ 英文页先上线，中文词典缺的 key 先用英文占位，DSH 跑完再换
- ❌ 为等中文译文停下 HTML

## 额度

Settings → Usage 看 Composer / Grok 池、Other Models、按量开关与重置日。Opus 属 Other Models，额度少，只在路由表「用户手切」那一行用。
