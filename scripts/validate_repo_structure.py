#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

REQUIRED = [
    "README.md",
    "SKILL.md",
    "AGENT_GUIDE.md",
    "agents/openai.yaml",
    "references/platform-policy.md",
    "references/decision-algorithm.md",
    "references/anti-patterns.md",
    "templates/adr-template.md",
    "examples/static-tool-example.md",
]


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    missing = [p for p in REQUIRED if not (root / p).exists()]
    if missing:
        print("Missing required files:")
        for item in missing:
            print(f"- {item}")
        return 1
    print("Repository structure validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
