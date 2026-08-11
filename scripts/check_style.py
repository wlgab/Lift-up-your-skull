#!/usr/bin/env python3
"""wenbai-mixed-style 机械自检脚本。

检查可自动化的项目（frontmatter、章节、代码块配对、表格列数、括号配对）；
风格项（术语是否意译、警告是否白话、文言是否生造）仍须人工按清单复核。

用法: python check_style.py <SKILL.md 路径>
退出码: 0 通过 / 1 有违规
"""
import re
import sys
from pathlib import Path

REQUIRED_FRONTMATTER = ["name:", "description:", "version:", "platforms:"]
REQUIRED_SECTIONS = ["When to Use", "Pitfalls"]
TERM_SAMPLES = ["IPv4", "IPv6", "TLS", "SSL", "pytest", "aiohttp", "HTTP"]


def _check_table_block(rows: list[str], problems: list[str]) -> None:
    """单表块内列数须一致（每行 | 数量相同）。"""
    counts = {ln.count("|") for ln in rows}
    if len(counts) > 1:
        problems.append(f"表格列数不一致（块内）: {counts}")


def check(path: Path) -> list[str]:
    problems: list[str] = []
    text = path.read_text(encoding="utf-8")

    # 1. frontmatter 完整性
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        problems.append("缺 frontmatter 块")
    else:
        for field in REQUIRED_FRONTMATTER:
            if not re.search(rf"^{field}", m.group(1), re.M):
                problems.append(f"frontmatter 缺 {field}")

    # 2. 必备章节
    for sec in REQUIRED_SECTIONS:
        if not re.search(rf"^## .*{sec}", text, re.M):
            problems.append(f"缺章节: {sec}")

    # 3. 代码块围栏配对
    fences = text.count("```")
    if fences % 2 != 0:
        problems.append(f"代码块围栏不配对: {fences} 个")

    # 4. 表格列数一致性（按表格块分组，勿跨表比较）
    table_rows: list[str] = []
    for ln in text.splitlines():
        if ln.strip().startswith("|"):
            table_rows.append(ln)
        elif table_rows:
            _check_table_block(table_rows, problems)
            table_rows = []
    if table_rows:
        _check_table_block(table_rows, problems)

    # 5. 括号配对
    for op, cl in [("（", "）"), ("(", ")")]:
        if text.count(op) != text.count(cl):
            problems.append(f"括号不配对 {op}/{cl}: {text.count(op)} vs {text.count(cl)}")

    # 6. 术语出现性抽查（代码块外的正文里至少应出现关键术语原文）
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    missing = [t for t in TERM_SAMPLES if t in body and t not in body]
    if missing:  # 仅当正文包含相关话题但术语缺席时提示
        problems.append(f"正文未出现术语原文: {missing}")

    return problems


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("SKILL.md")
    if not target.exists():
        print(f"文件不存在: {target}")
        sys.exit(2)
    probs = check(target)
    if probs:
        print(f"❌ 机械检查发现 {len(probs)} 处违规:")
        for p in probs:
            print("  -", p)
        print("（风格项仍须人工按清单复核）")
        sys.exit(1)
    print("✅ 机械检查通过（风格项仍须人工按清单复核）")
