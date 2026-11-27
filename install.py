"""把 project-init 技能安装到本机 AI 客户端的全局 skills 目录。

用法：
    python install.py                       # 安装到所有检测到的客户端
    python install.py --platform claude     # 只装 Claude Code（可重复：--platform codex）
    python install.py --home <目录>          # 指定用户目录（测试用）

重复运行会覆盖为最新版本。目标若是目录链接（软链接 / Junction），说明它与别处共用文件，
脚本会跳过并提示，不会动链接指向的原目录。
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

SKILL = "project-init"
SRC = Path(__file__).resolve().parent / SKILL

# 客户端 -> (检测目录, skills 目录)，均相对用户目录
PLATFORMS = {
    "claude": (".claude", ".claude/skills"),
    "codex": (".codex", ".codex/skills"),
    "antigravity": (".gemini/config", ".gemini/config/skills"),
    "zcode": (".zcode", ".zcode/skills"),
}


def is_link(path: Path) -> bool:
    if path.is_symlink():
        return True
    try:  # Windows Junction：旧版 Python 没有 Path.is_junction，直接看重解析点属性
        attrs = getattr(os.lstat(path), "st_file_attributes", 0)
    except OSError:
        return False
    return bool(attrs & 0x400)  # FILE_ATTRIBUTE_REPARSE_POINT


def install(home: Path, name: str) -> str:
    detect, skills = PLATFORMS[name]
    if not (home / detect).is_dir():
        return f"跳过 {name}：未检测到 {home / detect}"
    target = home / skills / SKILL
    if is_link(target):
        return f"跳过 {name}：{target} 是目录链接，与其他位置共用，请手动更新链接指向的原目录"
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(SRC, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    return f"已安装 {name}：{target}"


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except AttributeError:
            pass
    parser = argparse.ArgumentParser(description="安装 project-init 技能")
    parser.add_argument("--platform", action="append", choices=sorted(PLATFORMS),
                        help="只安装到指定客户端，可重复；默认安装到所有检测到的客户端")
    parser.add_argument("--home", type=Path, default=Path.home(), help="用户目录，默认当前用户")
    args = parser.parse_args()

    if not (SRC / "SKILL.md").is_file():
        print(f"错误：找不到 {SRC / 'SKILL.md'}，请在仓库根目录运行")
        return 1

    results = [install(args.home, name) for name in (args.platform or PLATFORMS)]
    for line in results:
        print(line)
    if not any(line.startswith("已安装") for line in results):
        print("没有安装到任何客户端。确认已装 Claude Code / Codex / Antigravity / ZCode 并至少运行过一次，"
              "或把 project-init/ 文件夹手动复制到客户端的 skills 目录。")
        return 1
    print("完成。新开一个会话，在项目目录里说「用 project-init 初始化这个项目」即可。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
