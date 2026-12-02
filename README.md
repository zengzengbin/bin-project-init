# bin-project-init

**English** | [简体中文](README.zh-CN.md)

Give your AI coding agent memory across sessions. One command sets the project's ground rules: what is done and what comes next live in the project itself, so tomorrow's new session reads them and picks up exactly where you left off.

Works with Claude Code, Codex, Google Antigravity, ZCode, and other agents that read `AGENTS.md`. Suits both code projects and document projects (proposals, reports, bids).

> The skill's instructions and the documents it generates are written in Chinese.

## What it fixes

| Without project-init | With project-init |
|---|---|
| Every new session starts with re-explaining the background and progress | The agent reads `AGENTS.md` and `docs/handoff.md` first and knows where things stand |
| Progress lives in chat history and is gone when the session ends | Progress lives in the project and is committed to Git with the code |
| The agent runs `git add .` and commits unrelated changes | Files are staged by explicit path; only this task's changes are committed |
| The handoff note keeps growing, mixing old and new status | The handoff has exactly three sections, updated in place; history goes to Git |

## What initialization adds

```
your-project/
├─ AGENTS.md               Top-level rules and doc index: how to resume a session, how to close a stage, Git rules
├─ .gitignore              Adds missing entries for secrets, dependencies, temp files (appends only)
├─ scripts/
│  └─ check_handoff.py     Pre-commit gate for handoff structure, item limits, and evidence
└─ docs/
   ├─ requirements.md      Goals, scope, stage plan with acceptance criteria; needs split into confirmed / assumed / open
   ├─ tech-spec.md         Technical design (outline.md for document projects)
   └─ handoff.md           Current status in three sections: Done / In progress / To verify
```

After each small stage, the agent verifies the work, updates the handoff in place (removing outdated entries before adding new ones), runs `python scripts/check_handoff.py docs/handoff.md`, and makes one commit, `阶段N: <what was done>` ("Stage N"). In the next session it reads `AGENTS.md` and the handoff, checks the real state with `git status` and `git log`, and continues from the next step under "In progress".

Existing projects work too: before trimming or reorganizing existing documents, it scans them for accidental passwords or API keys, archives uncommitted changes in Git with your approval, and migrates useful content into the new structure without starting over or deleting your files.

## Install

Requires Python 3 and Git.

```bash
git clone https://github.com/zengzengbin/bin-project-init
# Mirror in China: git clone https://atomgit.com/zengzengbin/bin-project-init
cd bin-project-init
python install.py
```

The script detects which clients are installed and copies `project-init/` into each one's global skills directory:

| Client | Install location |
|---|---|
| Claude Code | `~/.claude/skills/project-init/` |
| Codex | `~/.codex/skills/project-init/` |
| Google Antigravity | `~/.gemini/config/skills/project-init/` |
| ZCode | `~/.zcode/skills/project-init/` |

To install for one client only: `python install.py --platform claude` (choices: `claude`, `codex`, `antigravity`, `zcode`; repeatable). Re-running updates to the latest version. If a target is a directory link (symlink or junction) shared with another location, the script skips it and leaves the linked folder untouched.

You can also copy the `project-init/` folder into the directories above by hand.

## Usage

Open a new session in your project directory and invoke the skill by name:

- Claude Code / Antigravity: `/project-init`, or say "use project-init to initialize this project"
- Codex: `$project-init`
- Other clients: "use project-init to initialize this project"

The skill only runs when you name it; mentioning "initialize" alone will not trigger it. Initialization is a one-time step; afterwards the generated `AGENTS.md` drives resuming and closing each stage.

## Notes

- The skill creates `AGENTS.md` only, not `CLAUDE.md`. If your Claude Code version does not read `AGENTS.md`, add a `CLAUDE.md` at the project root containing the single line `@AGENTS.md`.
- The generated rules forbid the agent from pushing or rewriting Git history without your explicit approval.
- Check the handoff gate (copied into your project): `python scripts/check_handoff.py docs/handoff.md` (enforces 3 fixed sections, ≤60 lines, ≤5 single-line Done items with evidence, ≤150 chars per item, and no dated log entries).

## License

[MIT](LICENSE)
