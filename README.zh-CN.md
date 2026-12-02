# bin-project-init

[English](README.md) | **简体中文**

让 AI 跨会话不失忆。一句话给项目立好规矩：今天做到哪、下一步做什么，都写在项目里；明天新开会话，AI 读完就从上次停下的地方接着干。

适用于 Claude Code、Codex、Google Antigravity、ZCode 等会读取 `AGENTS.md` 的 AI 编程助手，代码项目和文档项目（方案、报告、标书）都能用。

## 它解决什么问题

| 没有 project-init | 用了 project-init |
|---|---|
| 新会话开头要把背景、进度重新讲一遍 | AI 先读 `AGENTS.md` 和 `docs/handoff.md`，自己知道做到哪了 |
| 进度散落在聊天记录里，换个会话就没了 | 进度写在项目里，跟代码一起进 Git |
| AI 顺手 `git add .`，把不相干的改动也提交了 | 按明确路径暂存，只提交本任务的改动 |
| 交接文档越写越长，旧状态和新状态混在一起 | handoff 只有三节，就地更新，历史交给 Git |

## 初始化后项目里多了什么

```
你的项目/
├─ AGENTS.md               顶层约定与文档索引：会话开始怎么接续、阶段结束怎么收尾、Git 规则
├─ .gitignore              补齐密钥、依赖、临时文件等忽略项（已有则只追加缺项）
├─ scripts/
│  └─ check_handoff.py     handoff 提交前门禁（三节结构、条数字数上限与证据校验）
└─ docs/
   ├─ requirements.md      目标、范围、阶段计划，每阶段带验收标准；需求分「已确认 / 假设 / 待确认」
   ├─ tech-spec.md         技术方案（文档项目为 outline.md）
   └─ handoff.md           当前状态，严格三节：已完成 / 正在做 / 待验证
```

之后每完成一个小阶段，AI 会先做校验，就地更新 handoff（先删过时条目再写新条目），运行 `python scripts/check_handoff.py docs/handoff.md` 通过后再提交一次 `阶段N: 做了什么`。下次新开会话，它先读 `AGENTS.md` 和 handoff，再用 `git status` 和 `git log` 核对实际状态，然后从「正在做」的下一步继续。

已有项目也能用。整理现有文档前，它会先排查疑似密码或密钥、经你同意后将未提交内容单独存档进 Git，再把有效内容迁入新结构，不推倒重来，也不删除你的文件。

## 安装

需要 Python 3 和 Git。

```bash
git clone https://github.com/zengzengbin/bin-project-init
# 中国地址：git clone https://atomgit.com/zengzengbin/bin-project-init
cd bin-project-init
python install.py
```

脚本会检测本机装了哪些客户端，把 `project-init/` 复制到对应的全局 skills 目录：

| 客户端 | 安装位置 |
|---|---|
| Claude Code | `~/.claude/skills/project-init/` |
| Codex | `~/.codex/skills/project-init/` |
| Google Antigravity | `~/.gemini/config/skills/project-init/` |
| ZCode | `~/.zcode/skills/project-init/` |

只装某一个客户端：`python install.py --platform claude`（可选 `claude`、`codex`、`antigravity`、`zcode`，可重复）。重复运行会更新到最新版本。

也可以不用脚本，直接把仓库里的 `project-init/` 文件夹复制到上面的目录。

## 使用

在项目目录里新开一个会话，明确点名本技能：

- Claude Code / Antigravity：`/project-init`，或者说「用 project-init 初始化这个项目」
- Codex：`$project-init`
- 其他客户端：「用 project-init 初始化这个项目」

本技能只在你点名时运行，不会因为你提到「初始化」就自动触发。初始化只需要做一次，之后的接续和收尾都由生成的 `AGENTS.md` 驱动。

## 注意

- 本技能只建 `AGENTS.md`，不建 `CLAUDE.md`。如果你用的 Claude Code 版本不读 `AGENTS.md`，在项目根目录建一个 `CLAUDE.md`，内容写一行 `@AGENTS.md` 即可。
- 生成的规则要求 AI 未经你明确同意不 push、不改写 Git 历史。
- 校验 handoff 门禁（初始化时已复制到项目内）：`python scripts/check_handoff.py docs/handoff.md`（校验固定三节、全文 ≤60 行、「已完成」≤5 条且带「证据：」、单条 ≤150 字、禁日期流水头）。

## 许可

[MIT](LICENSE)
