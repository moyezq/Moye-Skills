# -*- coding: utf-8 -*-
"""校验技能仓库的跨文件一致性。

检查项：
1. skills/ 工作树与 skills-list.md 的 skill 集合是否一致。
2. 每个 skill 的 description 长度（超过 400 提醒，超过 500 报 DSH 截断风险）。
3. SKILL.md 与 references/ 下所有 Markdown 的链接、指针是否可达。
4. 用户专用 skill 与命令清单是否一致（禁用模型调用的 skill 必须有可发现的命令；
   声明了命令的 skill 必须对用户可调用）。
5. Git 未跟踪的新增 skill 只提醒，不自动入库。

用法：
    python skills/skill-crud/scripts/validate_repository.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from validate_skill import (
    COMMAND_TAIL,
    INLINE_CODE,
    MARKDOWN_LINK,
    Report,
    find_sibling_hit,
    locate_frontmatter,
    parse_frontmatter,
    print_report,
    read_text_lines,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
SKILLS_DIR = REPO_ROOT / "skills"
SKILLS_LIST = REPO_ROOT / "skills-list.md"

WARN_DESCRIPTION_CHARS = 400
LIMIT_DESCRIPTION_CHARS = 500
DESCRIPTION_TAIL_NOTE = "DSH 默认 catalogDescriptionMaxLength=500，目录里会被截断"

LIST_ROW = re.compile(r"^\|\s*`([a-z0-9]+(?:-[a-z0-9]+)*)`\s*\|", re.M)
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
PLACEHOLDER_CHARS = "<>*$…"
TRUE_VALUES = {"true", "yes", "on", "1"}
FALSE_VALUES = {"false", "no", "off", "0"}


def normalize_description(raw: str) -> str:
    """把 YAML 折行的 description 还原成一行文本，供长度统计。"""
    text = raw.strip()
    if text[:1] in (">", "|"):
        text = text[1:].strip()
        if text[:1] in ("-", "+"):
            text = text[1:].strip()
    return re.sub(r"\s+", " ", text).strip()


def read_bool(
    fields: dict[str, tuple[str, int]],
    key: str,
    default: bool,
) -> tuple[bool, str]:
    """读 frontmatter 的布尔值；没写用默认值，非法值返回错误说明。"""
    raw, _line_no = fields.get(key, ("", 0))
    if not raw:
        return default, ""
    value = raw.strip().lower()
    if value in TRUE_VALUES:
        return True, ""
    if value in FALSE_VALUES:
        return False, ""
    return default, f"{key} 的值 {raw!r} 不是布尔写法"


def load_frontmatter(skill_md: Path) -> dict[str, tuple[str, int]]:
    """读一个 SKILL.md 的 frontmatter；块不合法时返回空表。"""
    lines = read_text_lines(skill_md)
    start, end = locate_frontmatter(lines)
    if start is None or end is None:
        return {}
    return parse_frontmatter(lines[start + 1:end], start + 2)


def check_skills_list(skill_names: set[str], report: Report) -> None:
    """比对工作树 skill 集合与 skills-list.md 的表格行。"""
    if not SKILLS_LIST.is_file():
        report.fail(SKILLS_LIST.name, 0, "缺少 skills-list.md")
        return
    text = SKILLS_LIST.read_text(encoding="utf-8-sig")
    listed_rows = LIST_ROW.findall(text)
    listed = set(listed_rows)
    if len(listed_rows) != len(listed):
        report.warn(SKILLS_LIST.name, 1, "skills-list.md 有重复的 skill 行")
    missing = sorted(skill_names - listed)
    extra = sorted(listed - skill_names)
    if not missing and not extra:
        report.passed()
    for name in missing:
        report.fail(SKILLS_LIST.name, 1, f"工作树有但薄索引缺：{name}")
    for name in extra:
        report.fail(SKILLS_LIST.name, 1, f"薄索引有但工作树缺：{name}")


def check_description_length(skill_md: Path, fields: dict[str, tuple[str, int]], report: Report) -> None:
    """按 DSH 目录上限检查 description 长度。"""
    raw, line_no = fields.get("description", ("", 0))
    if not raw:
        return
    length = len(normalize_description(raw))
    if length > LIMIT_DESCRIPTION_CHARS:
        report.warn(
            str(skill_md.relative_to(REPO_ROOT)) if skill_md.is_relative_to(REPO_ROOT) else str(skill_md),
            line_no,
            f"description {length} 字符，超过 {LIMIT_DESCRIPTION_CHARS}；{DESCRIPTION_TAIL_NOTE}",
        )
    elif length > WARN_DESCRIPTION_CHARS:
        report.warn(
            str(skill_md.relative_to(REPO_ROOT)) if skill_md.is_relative_to(REPO_ROOT) else str(skill_md),
            line_no,
            f"description {length} 字符，超过 {WARN_DESCRIPTION_CHARS}，建议精简",
        )
    else:
        report.passed()


def iter_markdown_files(skill_dir: Path) -> list[Path]:
    """返回 SKILL.md 与 references/ 下所有 Markdown 文件。"""
    files = [skill_dir / "SKILL.md"]
    references = skill_dir / "references"
    if references.is_dir():
        files.extend(sorted(references.rglob("*.md")))
    return files


def check_links(skill_dir: Path, report: Report) -> None:
    """检查 SKILL.md 与 references/ 内的 Markdown 链接和反引号指针。"""
    for markdown_file in iter_markdown_files(skill_dir):
        if not markdown_file.is_file():
            continue
        text = markdown_file.read_text(encoding="utf-8-sig")
        in_fence = False
        before_issues = len(report.issues)
        for line_no, line in enumerate(text.splitlines(), 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for match in MARKDOWN_LINK.finditer(line):
                target = match.group(1).strip()
                if not target or target.startswith(("#", "/")) or SCHEME.match(target):
                    continue
                target = target.split("#")[0].strip("<>")
                if not target or " " in target or any(char in target for char in PLACEHOLDER_CHARS):
                    continue
                if not (markdown_file.parent / target).exists():
                    report.fail(
                        str(markdown_file.relative_to(REPO_ROOT)),
                        line_no,
                        f"链接目标不存在：{target}",
                    )
            for match in INLINE_CODE.finditer(line):
                pointer = match.group(1).strip().rstrip("。，；、)")
                if not pointer.startswith(("references/", "agents/", "assets/")):
                    continue
                if pointer.endswith("/") or any(char in pointer for char in PLACEHOLDER_CHARS):
                    continue
                if not (skill_dir / pointer).exists() and not find_sibling_hit(skill_dir, pointer):
                    report.fail(
                        str(markdown_file.relative_to(REPO_ROOT)),
                        line_no,
                        f"指针不存在：{pointer}",
                    )
        if len(report.issues) == before_issues:
            report.passed()


def check_commands(
    skill_dir: Path,
    skill_md: Path,
    fields: dict[str, tuple[str, int]],
    report: Report,
) -> tuple[str, str]:
    """检查用户专用 skill 与命令声明的一致性，返回 (skill 名, 命令标记)。"""
    name, _name_line = fields.get("name", (skill_dir.name, 0))
    raw_description, desc_line = fields.get("description", ("", 0))
    description = normalize_description(raw_description)
    command_match = COMMAND_TAIL.search(description)
    has_command = command_match is not None
    command_name = command_match.group(1) if command_match else ""

    disable_model, disable_error = read_bool(fields, "disable-model-invocation", False)
    user_invocable, user_error = read_bool(fields, "user-invocable", True)
    display_path = str(skill_md.relative_to(REPO_ROOT)) if skill_md.is_relative_to(REPO_ROOT) else str(skill_md)

    if disable_error:
        report.fail(display_path, fields["disable-model-invocation"][1], disable_error)
    if user_error:
        report.fail(display_path, fields["user-invocable"][1], user_error)

    if has_command and command_name != name:
        report.fail(display_path, desc_line, f"命令尾巴 /{command_name} 与 skill 名 {name} 不一致")
    if has_command and not user_invocable:
        report.fail(display_path, desc_line, "声明了命令但 user-invocable: false，用户无法通过 /命令 调用")
    if disable_model and not has_command:
        report.fail(display_path, desc_line, "disable-model-invocation: true 且没有命令尾巴，用户和模型都找不到它")

    if not disable_error and not user_error and (not has_command or command_name == name):
        report.passed()
    label = f"/{command_name}" if has_command else ""
    return name, label


def check_git_untracked(report: Report) -> None:
    """列出 skills/ 下未跟踪的 skill 目录，只提醒。"""
    try:
        result = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "status", "--porcelain=v1", "--", "skills"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError) as error:
        report.warn("skills", 0, f"跳过未跟踪 skill 检查：{error}")
        return
    if result.returncode != 0:
        report.warn("skills", 0, "跳过未跟踪 skill 检查：git status 失败")
        return

    untracked: set[str] = set()
    for line in result.stdout.splitlines():
        if not line.startswith("?? "):
            continue
        path_text = line[3:].strip().strip('"')
        parts = Path(path_text).parts
        if len(parts) == 2 and parts[0] == "skills":
            untracked.add(parts[1])
    if not untracked:
        report.passed()
    for name in sorted(untracked):
        report.warn("skills", 0, f"未跟踪的 skill 目录：{name}（请确认是否入库）")


def main() -> int:
    """跑完所有仓库级检查并返回退出码。"""
    sys.stdout.reconfigure(encoding="utf-8")
    report = Report()
    skill_dirs = sorted(
        path for path in SKILLS_DIR.iterdir() if path.is_dir() and not path.name.startswith(".")
    )
    skill_entries: list[tuple[Path, Path, dict[str, tuple[str, int]]]] = []
    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            report.fail(str(skill_md.relative_to(REPO_ROOT)), 0, "缺少 SKILL.md")
            continue
        skill_entries.append((skill_dir, skill_md, load_frontmatter(skill_md)))

    check_skills_list({skill_dir.name for skill_dir, _, _ in skill_entries}, report)

    command_lines: list[str] = []
    for skill_dir, skill_md, fields in skill_entries:
        check_description_length(skill_md, fields, report)
        check_links(skill_dir, report)
        name, label = check_commands(skill_dir, skill_md, fields, report)
        if label:
            command_lines.append(f"{label}（{name}）")
    check_git_untracked(report)

    print("仓库声明命令：" + ("、".join(sorted(command_lines)) if command_lines else "无"))
    print_report(report)
    return 1 if report.failed else 0


if __name__ == "__main__":
    sys.exit(main())
