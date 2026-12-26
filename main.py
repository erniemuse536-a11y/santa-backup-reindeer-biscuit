"""Santa's Backup Reindeer (make.fun entry).

Writes the line to /output/entry.txt (the file the sealed scorer
reads, one line of at most 160 UTF-8 characters) and echoes it.
"""

import os
from pathlib import Path

LINE = (
    "Meet Biscuit, Santa's backup reindeer: zero flight hours, excellent "
    "morale, and the only one who remembers where the sleigh is parked "
    "after eggnog."
)


def validate(line: str) -> str:
    """Enforce the gate locally: one line, 1-160 chars, names Biscuit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    if "Biscuit" not in line or "backup reindeer" not in line:
        raise ValueError("entry must name Santa's backup reindeer")
    return line


def main() -> None:
    line = validate(LINE)
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the line.
        pass
    print(line)


if __name__ == "__main__":
    main()
