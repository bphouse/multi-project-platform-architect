#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a starter architecture note for a tool.")
    parser.add_argument("tool_name")
    parser.add_argument("classification", choices=["static-only", "static+bff", "shared-service"])
    parser.add_argument("--out", default=".")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{args.tool_name}-architecture.md"
    path.write_text(
        f"# {args.tool_name} Architecture Stub\n\n"
        f"- Classification: {args.classification}\n"
        f"- Frontend route: /tools/{args.tool_name}/\n"
        f"- API route: /api/{args.tool_name}/\n"
        f"- Notes: fill in affected modules, governance impact, and implementation steps.\n",
        encoding="utf-8",
    )
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
