# 文白混用记录法（Wen-Bai Mixed Style）

一套面向中文 AI 写作的风格规范：**叙述文言、细节白话、术语原文**。
用于撰写技能（SKILL.md）、记忆条目与长文档 —— 又省空间，又保精确。

> 实测：同一内容三版对比（UTF-8），文白混用与全文言同样省 ~31% 空间，
> 精确性却接近全白话 —— 两头便宜皆占。

## 智能体使用说明（Agent Usage）

本规范**本质是给智能体用的** —— 安装为技能后，agent 撰写/改写技能、记忆、长文档时自动遵循。

**安装为技能**：

| 平台 | 安装位置 |
|---|---|
| Hermes | `$HERMES_HOME/skills/creative/wenbai-mixed-style/` |
| Claude Code | `~/.claude/skills/wenbai-mixed-style/` |
| OpenClaw | `~/.openclaw/skills/wenbai-mixed-style/` |
| 任意平台 | 将 `SKILL.md` + `scripts/` 放入技能目录即可 |

**使用流程**：
1. agent 撰写/改写技能或记忆时，按 frontmatter `description` 触发加载本规范
2. 依"三体分工"表分配文体（叙述文言、细节白话、术语原文）
3. 机械自检：`python scripts/check_style.py <SKILL.md路径>`
4. 依 SKILL.md 内"自检清单"人工复核风格项（术语未动 / 警告白话 / 省略兜底）

仓库根目录含 **AGENTS.md** —— agent 克隆仓库后自动读取其中指引，无需人工说明。

## 三体分工

| 内容类型 | 用哪种 | 缘何 |
|---|---|---|
| 标题、叙述、病根、因果概述 | 文言 | 雅致省字，信息密度高 |
| 技术步骤、陷阱、警告、条件、数字 | 白话 | 直白精确，零歧义 |
| 代码、命令、术语、路径、错误信息、文件名 | 原文 | 一动即事故 |

**铁律**：术语意译 = 事故（`SSL 握手` 绝不可作 `执手之礼`）；空间让位精确；省略需上下文兜底。

## 大文本分层

文本愈大，白话打底愈重：**摘要/标题/目录 → 文言**（省 token、易检索），
**正文/条款/步骤 → 白话**（保零歧义），**代码/术语/命令 → 原文**（锁死）。

## 用法

```bash
# 机械自检（frontmatter、章节、代码块配对、表格、括号）
python scripts/check_style.py <SKILL.md路径>
# 退出码：0 通过 / 1 有违规 / 2 文件不存在

# 风格项（术语意译、警告白话、文言生造）须人工按 SKILL.md 内"自检清单"复核
```

## 文件

```
wenbai-mixed-style/
├── SKILL.md              # 规范全文（含自检清单与陷阱）
└── scripts/
    └── check_style.py    # 机械自检脚本（Python 标准库，零依赖）
```

## 许可

MIT —— 可自由使用、修改、分发、商用，保留版权声明即可。
