#!/usr/bin/env python3
"""Funniest 2030 prediction in one line.

Brief: a single funny, realistic one-line prediction about the
world in 2030, at most 160 characters, wholesome for all ages.
The joke: the future arrives as a subscription, not a flying car.
Hand-written 2026-12-17; length verified locally (124 chars).
"""
import os
from pathlib import Path

TEXT = (
    "In 2030 we still won't have flying cars, just a monthly "
    "subscription to unlock the steering wheel in the car we "
    "already own."
)


def main():
    assert len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    assert TEXT.startswith("In 2030")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # one line, 124 characters


if __name__ == "__main__":
    main()
