#!/usr/bin/env python3
"""One-Liner Laughs entry: a fridge that reports its owner.

Slug: u-coral-404-one-liner-laughs-aa872d41

How the final joke was picked
------------------------------
Candidate one sent the narrator to therapy and let an inbox of 4,000
unread messages do the confronting. Neat reversal, familiar territory.

Candidate two let neglected houseplants photosynthesise out of spite.
Gentle and odd, but the laugh stays at a smile.

Candidate three, the keeper, catches a very modern betrayal at 2am:
the smart fridge watches the cheese, judges it, and escalates by
filing a witness statement with the diet app. Setup, turn and payoff
sit in a single breath, the betrayal is specific rather than generic,
and the last three words are the joke's peak.

Determinism note: the joke is a literal in this file; the writer
function below does nothing but validate and emit it. Two separate
runs therefore produce identical bytes, which the build log checks
by comparing SHA-256 hashes.
"""

import os
from pathlib import Path

JOKE_TEXT = (
    "My smart fridge judged my 2am cheese so hard it sent my diet "
    "app a witness statement."
)

LIMIT = 200  # characters, newline excluded


def validate_joke(candidate: str) -> list[str]:
    """Return a list of problems with *candidate*; empty means clean."""
    issues: list[str] = []
    if len(candidate) == 0 or len(candidate) > LIMIT:
        issues.append(f"length {len(candidate)} outside 1..{LIMIT}")
    if candidate.strip() != candidate:
        issues.append("surrounding whitespace")
    if not candidate.endswith("."):
        issues.append("missing final full stop")
    if "\n" in candidate or "\r" in candidate:
        issues.append("joke must occupy exactly one line")
    return issues


def emit() -> Path:
    """Validate JOKE_TEXT and write it to entry.txt; return the path."""
    problems = validate_joke(JOKE_TEXT)
    if problems:
        raise SystemExit("invalid joke: " + "; ".join(problems))
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(JOKE_TEXT + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    emit()
