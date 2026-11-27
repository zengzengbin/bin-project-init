"""Check handoff.md: exactly three H2 sections (已完成 / 正在做 / 待验证), no history stacking, length limit."""
import re
import sys
from pathlib import Path

EXPECTED = ["已完成", "正在做", "待验证"]
MAX_LINES = 60


def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/handoff.md")
    if not path.is_file():
        print(f"FAIL: 未找到 {path}")
        return 1
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    errors, warnings = [], []

    h1 = [l for l in lines if re.match(r"^#\s", l)]
    if len(h1) > 1:
        errors.append(f"出现 {len(h1)} 个一级标题，疑似堆叠历史快照")

    h2 = [re.sub(r"^##\s+", "", l).strip() for l in lines if re.match(r"^##\s", l)]
    if h2 != EXPECTED:
        errors.append(f"二级标题应严格为 {EXPECTED}，实际为 {h2}")

    if any(re.match(r"^#{3,}\s", l) for l in lines):
        warnings.append("存在三级及以下标题，确认不是按日期堆叠的历史")

    dated = [l for l in lines if re.match(r"^#+\s.*\d{4}[-/.]\d{1,2}[-/.]\d{1,2}", l)]
    if dated:
        errors.append(f"标题含日期，疑似历史快照：{dated[:3]}")

    content_lines = [l for l in lines if l.strip() and not l.strip().startswith("<!--")]
    if len(content_lines) > MAX_LINES:
        warnings.append(f"有效行数 {len(content_lines)} 超过 {MAX_LINES}，请精简（历史交给 Git）")

    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"FAIL: {e}")
    if not errors:
        print("OK: handoff.md 结构合规")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
