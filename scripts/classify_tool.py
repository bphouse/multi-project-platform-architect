#!/usr/bin/env python3
from __future__ import annotations

import argparse


def classify(text: str) -> str:
    t = text.lower()
    shared_keywords = ["llm", "ai", "long-running", "queue", "async", "heavy", "worker"]
    bff_keywords = ["audit", "login", "auth", "database", "store", "patient", "protected", "internal api", "report"]

    if any(k in t for k in shared_keywords):
        return "shared-service"
    if any(k in t for k in bff_keywords):
        return "static+bff"
    return "static-only"


def main() -> int:
    parser = argparse.ArgumentParser(description="Classify a tool request into platform architecture categories.")
    parser.add_argument("description", help="Tool description text")
    args = parser.parse_args()
    print(classify(args.description))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
