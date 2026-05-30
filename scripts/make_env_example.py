#!/usr/bin/env python3
"""Generate .env.example from .env with dummy/blank values."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"
EXAMPLE_FILE = PROJECT_ROOT / ".env.example"


def main() -> None:
    lines: list[str] = []
    for line in ENV_FILE.read_text().splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            lines.append(line)
        elif "=" in stripped:
            key = stripped.split("=", 1)[0]
            lines.append(f"{key}=")
        else:
            lines.append(line)
    EXAMPLE_FILE.write_text("\n".join(lines) + "\n")
    print(f"Wrote {EXAMPLE_FILE}")


if __name__ == "__main__":
    main()
