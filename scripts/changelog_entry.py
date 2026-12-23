"""Print the CHANGELOG.md entry for one version. Fails if the version has no entry."""

import sys
from pathlib import Path

CHANGELOG = Path(__file__).resolve().parent.parent / "CHANGELOG.md"


def entry(version: str) -> str:
    lines: list[str] = []
    found = False
    for line in CHANGELOG.read_text().splitlines():
        if line.startswith("## "):
            if found:
                break
            found = line.startswith(f"## {version} ")
            continue
        if found:
            lines.append(line)
    return "\n".join(lines).strip()


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/changelog_entry.py <version>", file=sys.stderr)
        return 2
    notes = entry(sys.argv[1])
    if not notes:
        print(f"CHANGELOG.md has no entry for {sys.argv[1]}.", file=sys.stderr)
        return 1
    print(notes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
