#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner (make.fun, program/v1).

Writes one standup status line (gate: UTF-8, 1-160 characters) to
/output/entry.txt. Deterministic, standard library only.
"""
import os
from pathlib import Path

LINE = ("Shipped: taught the printer to confess in writing. Today: brokering "
        "peace between two calendars. Blocked: the office plant wants a "
        "meeting about my tone.")


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
