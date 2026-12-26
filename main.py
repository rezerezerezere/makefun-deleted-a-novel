import os
from pathlib import Path

line = (Path(__file__).parent / "line.txt").read_text(encoding="utf-8").strip()
assert line and "\n" not in line, "entry must be one line"
assert len(line) <= 140, "entry must stay within the safe 140-character cap"
assert "six minutes" in line and "deleted a novel" in line, "the novel gets deleted"
assert line.endswith("shrug emoji."), "six minutes collapse into a shrug emoji"
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
print(line)
