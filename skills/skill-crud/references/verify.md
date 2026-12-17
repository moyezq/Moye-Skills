# 落盘后怎么查

一条：**脚本层**。指针断没断、frontmatter 合不合法、命令尾巴对不对，这些是确定性的，写完就查。

规则到底有没有用**不在这里判**：离线造的案例测不出真实价值，得看实际使用——用了几轮发现某条没被照做、或它在浪费读的人的时间，再回来改。所以这份文档不设「不过就不许发」的门禁。

## 脚本层

```
python skills/skill-crud/scripts/validate_skill.py <skill 目录>
```

它查六样，任一「不过」都以非零退出码报出文件与行号：

- `SKILL.md` 存在，frontmatter 有 `name` 与 `description`
- `name` 与目录名一致、kebab-case
- description 末尾的命令尾巴与 `name` 一致（带尾巴时）
- 正文点到的 `references/`、`agents/`、`assets/` 路径真实存在；本 skill 里没有就按兄弟 skill 找（仅核路径是否存在；邻域入口是否合规见 `style.md`，本脚本不判），两边都没有才算不过
- `scripts/` 路径找不到只**提醒**：散文里的 `scripts/x.py` 多半是别的项目的布局示例
- 正文非空行超过 500 行只**提醒**：该往下推一层

围栏代码块内的路径不参与判定（那是模板与示例）。

路径检查的常见触发场景：刚把一份参考文件搬走或改名（`references/` 与 `agents/` 都要跟着改），或正文里提过一份还没建的参考。

分批判落盘（skill 还没建全）时，指针表随文件落地逐行加：文件还不存在就先别写指针，否则每次查都多几项假红，真问题被淹在里面。

## 仓库级

改到 skill 清单、`description`、`references/` 链接或命令时，再跑：

```
python skills/skill-crud/scripts/validate_repository.py
```

它查五样：

- `skills/` 工作树与 `skills-list.md` 的 skill 集合是否一致
- 每个 `description` 的长度（超过 400 提醒，超过 500 报 DSH 截断风险）
- `SKILL.md` 与 `references/` 下所有 Markdown 的链接和反引号指针是否可达
- 用户专用 skill 与命令声明是否一致（禁用模型调用要有命令，声明命令要对用户可调用）
- Git 未跟踪的新增 skill 只**提醒**，不自动入库
