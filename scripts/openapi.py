"""Keep openapi.json in step with the API.

python scripts/openapi.py --check   fail if openapi.json differs from the code
python scripts/openapi.py --write   regenerate openapi.json from the code
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.main import app  # noqa: E402

CONTRACT = ROOT / "openapi.json"
METHODS = ("get", "post", "put", "patch", "delete")
FIX = "Run `uv run python scripts/openapi.py --write` and commit openapi.json."


def operations(document: dict[str, Any]) -> set[str]:
    return {
        f"{method.upper()} {path}"
        for path, item in document.get("paths", {}).items()
        for method in METHODS
        if method in item
    }


def render(document: dict[str, Any]) -> str:
    return json.dumps(document, indent=2, sort_keys=True) + "\n"


def check(generated: dict[str, Any]) -> int:
    if not CONTRACT.exists():
        print(f"openapi.json is missing. {FIX}", file=sys.stderr)
        return 1

    committed = json.loads(CONTRACT.read_text())
    if committed == generated:
        print("openapi.json matches the API.")
        return 0

    in_code, in_contract = operations(generated), operations(committed)
    for operation in sorted(in_code - in_contract):
        print(
            f"openapi.json is out of date: {operation} is in the code but not in openapi.json.",
            file=sys.stderr,
        )
    for operation in sorted(in_contract - in_code):
        print(
            f"openapi.json is out of date: {operation} is in openapi.json but not in the code.",
            file=sys.stderr,
        )
    if in_code == in_contract:
        print(
            "openapi.json is out of date: an operation, schema or version changed.",
            file=sys.stderr,
        )
    print(FIX, file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--write", action="store_true")
    args = parser.parse_args()

    generated = app.openapi()
    if args.write:
        CONTRACT.write_text(render(generated))
        print("Wrote openapi.json.")
        return 0
    return check(generated)


if __name__ == "__main__":
    raise SystemExit(main())
