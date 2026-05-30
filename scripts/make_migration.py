#!/usr/bin/env python3
"""Create an Alembic migration with auto-incrementing numeric revision ID.

Usage:
    ./make-migration "description of migration"
"""

import re
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
VERSIONS_DIR = PROJECT_ROOT / "alembic" / "versions"


def get_next_revision_id() -> str:
    VERSIONS_DIR.mkdir(parents=True, exist_ok=True)

    max_num = 0
    for f in VERSIONS_DIR.iterdir():
        if f.suffix == ".py" and f.name != "__init__.py":
            match = re.match(r"^(\d+)", f.name)
            if match:
                num = int(match.group(1))
                if num > max_num:
                    max_num = num

    return f"{max_num + 1:04d}"


def main() -> None:
    rev_id = get_next_revision_id()
    message = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "auto"
    slug = re.sub(r"[^a-z0-9_]+", "_", message.lower()).strip("_")

    cmd = [
        sys.executable or "python",
        "-m",
        "alembic",
        "revision",
        "--autogenerate",
        "-m",
        message,
        "--rev-id",
        rev_id,
    ]

    print(f"Creating migration {rev_id}_{slug}.py...")
    subprocess.run(cmd, check=True, cwd=PROJECT_ROOT)


if __name__ == "__main__":
    main()
