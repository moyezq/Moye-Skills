# dafeiyu-config-pack 分析报告

> 来源：https://github.com/zexuanw958-svg/dafeiyu-config-pack

这不是带 `SKILL.md` 的 Agent Skill，而是一套 AstrBot 配置包：假定 QQ 小号已经通过 NapCat（OneBot v11）接到 AstrBot，再把人格、插件、表情包、记忆、语音一次性写进后台。它不实现 QQ 协议，也不登录 QQ。默认行为边界：导入工具只改已经跑着的 AstrBot；后台里没有 `type=aiocqhttp` 的平台、或没有对话模型，就直接退出。发空间、改签名、改头像只认导入时填的主人 QQ。电脑操作能力保持关闭。

它解决的问题是「已经能回 QQ 消息的机器人，怎么变成一个会插话、发表情、发语音、认主人的角色」，不是「从零接 QQ」。QQ 协议、扫码登录、消息收发都在 NapCat 和 AstrBot 的 `aiocqhttp` 适配器里。

## 1. 安装与命令

前置（本包不装）：AstrBot 启动器实例已部署并在跑；NapCat 已用 QQ 小号扫码登录，并作为 OneBot v11 接到 AstrBot；后台已建 DeepSeek 一类对话模型；QQ 上发消息已经能回。

装法：解压配置包，AstrBot 后台网页能打开后，双击 `导入大肥鱼.bat`。bat 会找启动器实例里的 `venv\Scripts\python.exe`，再跑 `tools/import_dafeiyu.py`。给 AI 帮手用时不要双击 bat（一问一答，末尾 `pause` 会卡住），改用 `--answers`。

| 命令 | 作用 |
|------|------|
| `导入大肥鱼.bat` | 交互导入：连后台、装市场插件、上传自带插件、写人格和全局设置 |
| `python tools/import_dafeiyu.py --answers 回答.json` | 非交互导入；密码、QQ、key 用 `名字_file` / `名字_key` 从文本文件读 |
| `装Breeze语音.bat` | 本机 Breeze TTS（语音选 4 才需要） |
| `做声音.bat` | 给 Breeze 做名为 `dafeiyu` 的声音 |

导入时必答：后台地址 / 账号密码、主人 QQ（大号数字）、记忆 0/1/2、语音 0–4。语音选 3 才装豆包 TTS 和唱歌插件。

## 2. 源码结构

入口：`导入大肥鱼.bat` → 启动器 Python → `tools/import_dafeiyu.py:main()`。主流程只打 AstrBot 后台 `/api/v1/*`，不碰 NapCat 进程、不写 QQ 登录态。

```text
dafeiyu-config-pack/
├── 导入大肥鱼.bat                 找 AstrBot 自带 Python，调导入脚本
├── persona/大肥鱼.md              系统提示；{OWNER_QQ} 导入时换成主人号
├── settings/pack.json             装哪些插件、全局项、记忆/语音/唱歌
├── tools/import_dafeiyu.py        登录后台、发现 QQ 平台、装插件、写配置
└── plugins/
    ├── astrbot_plugin_dafeiyu_clean/       发出去前洗内部标签
    ├── astrbot_plugin_dafeiyu_signature/   OneBot set_self_longnick 改签名
    ├── astrbot_plugin_dafeiyu_sing/        LLM 工具唱完后 event.send 语音
    └── astrbot_plugin_seed_audio_tts/      注册 TTS 提供商；掷骰子发整条语音
```

`pack.json` 里从市场装、本包不带源码的六个插件：`group_chat_plus`（群聊插话）、`livingmemory`、`meme_manager`、`qzone`、`qqprofile`、`proactive_chat`。同名 `.json` 给自带插件带安装元数据（`only_with_voice`、`always_reinstall`、默认配置）。

运行时真正接 QQ 的三层不在这个包里：

| 层 | 谁提供 | 职责 |
|----|--------|------|
| QQ 协议 / 登录 | NapCat | 小号扫码；收发群/私聊；暴露 OneBot v11 |
| 平台适配 | AstrBot `aiocqhttp` | 把 OneBot 事件变成 `AstrMessageEvent`，再把回复变回 OneBot 动作 |
| 角色与能力 | 本包 | 人格、插话概率、表情/语音/签名/唱歌、主人白名单 |

## 3. 核心原理

### 3.1 QQ 怎么接到 AstrBot

```text
QQ 群/私聊
  → NapCat（登录小号，OneBot v11）
    → AstrBot platform.type == "aiocqhttp"
      → 插件钩子 + LLM（人格「大肥鱼」）
        → 分段文字 / 表情 / 语音
          → 同一条 aiocqhttp 连接回 NapCat
            → QQ
```

导入脚本不创建这条链路。它读 `GET /config-profiles/default`，在 `config.platform` 里找 `type == "aiocqhttp"` 的项，优先已启用的，取第一个的 `id` 当机器人名。找不到就退出：「后台里还没有 QQ 机器人（OneBot v11），先按视频接好 NapCat 再来。」对话模型同样只复用已有的 `provider_id`。

主人会话字符串是后拼的，不是从 QQ 拉好友列表：

```text
{platform_id}:FriendMessage:{owner_qq}
```

这是 AstrBot 的统一会话 ID：平台名 + 私聊事件类型 + 对方 QQ。主动找你（`proactive_chat.friend_settings.session_list`）和改签名（`owner_session`）都填这个。群聊会话不在导入时绑定；群消息靠 `group_chat_plus` 在运行时拦截 `GroupMessage`。

### 3.2 群聊：不写协议，只改「要不要回」

本包没有群消息解析器。群消息已经由 NapCat → `aiocqhttp` 进 AstrBot。默认 AstrBot 对群往往要 @ 才回。本包装 `Him666233/astrbot_plugin_group_chat_plus`，把「像真人偶尔插话」接到这条已有通道上。

`pack.json` 里和群相关的判定：

| 项 | 值 | 作用 |
|----|----|------|
| `enable_group_chat` | true | 插件管群 |
| `enable_private_chat` | false | 私聊仍走 AstrBot 默认，不走这套插话概率 |
| `initial_probability` | 0.02 | 没被叫到时 2% 插话 |
| `after_reply_probability` | 0.8 | 刚回过之后 120 秒内 80% 继续接 |
| `probability_duration` | 120 | 上面那窗口的秒数 |
| `max_context_messages` | 50 | 群上下文条数 |
| `enable_typing_simulator` | true | 按字数假装在打字再发 |
| `enable_typo_generator` | true | 2% 错字 |
| `poke_reverse_on_poke_probability` | 0.25 | 被戳有 25% 回戳 |

全局里还有两条配合群里「像 QQ 打字」：

- `platform_settings.segmented_reply`：按句号/问号/换行拆成多条；`only_llm_result` 为 true，插件自己组的链不拆。
- `platform_settings.empty_mention_waiting`：false，被人只 @ 一下不等下一条。
- `meme_manager.generation.trigger.scope`：`chat_and_plugin_llm`。群回复是群聊插件代发的 LLM 结果，不是普通 chat LLM；只开 `only_chat_llm` 时群里一张表情都没有。

主动聊天插件明确关掉群：`group_settings.enable = false`，只在主人私聊会话里定时找人。

### 3.3 主人、管理员、QQ 动作权限

三处同时钉死主人，不靠模型自觉：

1. 人格里 `{OWNER_QQ}` 换成数字 QQ；模型看到的 User ID 对得上才当主人。
2. 全局 `admins_id` 追加这个 QQ；AstrBot 的 `event.is_admin()` 为真。
3. 若开了 ID 白名单，把 `{platform_id}:FriendMessage:{owner}` 加进去（只保证私聊能进，不是群准入）。

工具权限 `llm_publish_feed` / `llm_view_feed` / `set_signature` 设成 `admin`。群友自称主人会被人格拒绝；真要改签名还要过插件的 `_is_owner`：`unified_msg_origin == owner_session` 或 `is_admin()`。群里管理员 QQ 号等于主人时，群消息也能改签名；别人调用工具会返回「只有主人能让你改」。

QQ 侧写操作走 OneBot，不走 HTTP 登录 QQ 空间网页。改签名插件从 `event.bot` 或 `platform_manager` 上拿 NapCat 客户端，调用：

```text
client.call_action("set_self_longnick", longNick=signature)
```

`metadata.yaml` 的 `support_platforms: [aiocqhttp]` 声明只在这条平台上有意义。发空间、改资料则是市场插件 `qzone` / `qqprofile` 走同一套 OneBot 客户端。

### 3.4 一条群回复在 AstrBot 里怎么走

```text
NapCat 推群消息
  AstrBot aiocqhttp → AstrMessageEvent
    group_chat_plus：@ / 概率 / 刚回过？不成则吞掉
      on_llm_request：
        dafeiyu_clean 洗历史里漏出的 <system_reminder> / DSML
        dafeiyu_signature 若是主人且命中夸/骂/生日，往 system_prompt 补一句
      LLM（人格「大肥鱼」，DeepSeek 关 thinking）
      模型可调工具：set_signature / sing_song / 发空间（admin）
      on_llm_response / on_agent_done：再洗一遍回复
      on_decorating_result：
        dafeiyu_clean priority=100000 先洗将发出去的 Plain
        meme_manager 可能夹一张表情
        seed_audio_tts priority=-1000 掷中则整条变 Record
      platform_settings.segmented_reply 按标点拆成多条
    aiocqhttp 发 send_group_msg / 语音 / 戳一戳
  NapCat → QQ 群
```

易混点：

- **接入 QQ ≠ 本包做的。** 本包做的是「发现已有 `aiocqhttp` + 改 AstrBot」。没有 NapCat，导入脚本第一步就停。
- **群会话 ID 导入时不写。** 只写主人的 `FriendMessage` 会话。群靠 `group_chat_plus` 的开关，不是 `session_list`。
- **表情包的 `chat_and_plugin_llm` 是群图的开关。** 群回复走插件 LLM，scope 写错就会「私聊有图、群里没有」。
- **豆包整条语音要关 AstrBot 自带 TTS。** 否则会按段再合成一遍。

## 4. 原理举例

以群友在 QQ 群里发「大肥鱼 在吗」、导入已经成功为前提。

### 第一步：它先看见什么

导入时 `import_dafeiyu.py` 已经确认 `config.platform` 里有启用的 `aiocqhttp`，记下 `platform_id`，并把人格、`group_chat_plus`、分段回复写进默认配置档。运行时 AstrBot 只看见 NapCat 推过来的 OneBot 群消息事件：群号、发送者 QQ、纯文本「大肥鱼 在吗」。本包进程此时不在线上，没有第二个 QQ 客户端。

### 第二步：它去哪找证据 / 输入

`group_chat_plus` 读自己的插件配置（导入时 PUT 进去的那些概率），再看这条是不是 GroupMessage、有没有叫到机器人、距离上次回复是否还在 120 秒窗口。LLM 的输入是：人格 `大肥鱼.md`（里面已是具体主人 QQ）、最近最多 50 条群上下文、AstrBot 塞进用户消息的 User ID / 昵称。`dafeiyu_clean` 会在送进模型前，把历史助手回复里残留的 `<system_reminder>`、DSML 标签清掉，避免模型照着把内部标签学进下一句。

### 第三步：它怎么判定

1. 发送者 QQ ≠ 主人也可以回群；主人身份只约束发空间、改签名、改头像。
2. 文本里叫了名字 / @ 了机器人 → 走「被叫到」支路，`after_reply_probability` 随后抬高。
3. 没被叫到 → 掷 `initial_probability=0.02`，多数群消息被插件丢掉，AstrBot 不调 LLM。
4. 命中后 LLM 按人格回一两句短行。若模型调用 `sing_song` / `set_signature`：唱歌不验主人；改签名要 `_is_owner`，群友调用会失败并让模型用口吻拒绝。
5. `meme_manager` 在 `chat_and_plugin_llm` 范围内按 35% 左右概率夹表情（`probability: 35`）。豆包语音另掷 0.33，掷中把整段 Plain 换成一条 `Record`。

### 第四步：判定后实际改什么

改的是即将发回 NapCat 的消息链，不是 QQ 登录态、不是群成员列表。

- 文字：内部标签被删；按 `。？！` 和换行拆成多条 `send_group_msg`，看起来像连着打了几句。
- 图：meme 插件往 chain 里加图片组件，仍走同一条群消息通道。
- 语音：`Record.fromFileSystem` / `Record(file=...)` 交给 aiocqhttp，NapCat 发成 QQ 语音。
- 打字停顿、错字：`group_chat_plus` 在真正 `send` 前插入延迟和少量错字。
- 签名（若这轮工具调用成功）：OneBot `set_self_longnick` 改的是小号自己的资料，不是群名片。

你以为 / 实际：

| 你以为 | 实际 |
|--------|------|
| 这个包实现了 QQ 群机器人协议 | 协议在 NapCat；本包只配置已接通的 AstrBot |
| 导入时要填群号 | 只填主人 QQ；群靠 `enable_group_chat` |
| 群聊插件也处理私聊 | `enable_private_chat=false`，私聊走 AstrBot 默认 |
| 主动聊天会在群里找人 | `group_settings.enable=false`，只私聊主人 |
| 表情包插件开了群里就会发图 | 必须 `trigger.scope=chat_and_plugin_llm`，否则群插件代发的回复不配图 |
| 改签名是改群名片 | 是 `set_self_longnick`，改账号个性签名 |
