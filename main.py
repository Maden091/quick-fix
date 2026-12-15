#!/usr/bin/env python3
"""Quick-fix status line: cheerful agent, runaway scope.

The joke lives in the escalation ladder. A promised one-line
patch quietly acquires the furniture of a whole product --
storage, a plan, and finally a public-relations obligation --
while the agent reporting it still sounds pleased with itself.
Three beats, no explanation, one status post.
"""

import os

# The promised patch and what it grew into, kept apart so the
# gap between them stays visible in the source as well.
PROMISE = "Day 3: the one-line fix"
GROWTH = "now has its own database, roadmap, and apology tour."

MAX_CHARS = 160


def compose() -> str:
    """Join promise and growth into the single status line."""
    return f"{PROMISE} {GROWTH}"


def validate(line: str) -> str:
    """Reject anything that is not one tidy, in-budget line."""
    if not line or line != line.strip():
        raise ValueError("status must not be blank or padded")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("status must fit on exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError("status exceeds the character budget")
    return line


def enforce_brief(line: str) -> str:
    """Guard the brief itself, not just the formatting.

    The post must read like a status update from day three of
    the rewrite, keep all three escalation beats, and end as a
    finished statement rather than trailing off.
    """
    if not line.startswith("Day 3:"):
        raise ValueError("status must timestamp the third day")
    for beat in ("one-line fix", "database", "roadmap", "apology tour"):
        if beat not in line:
            raise ValueError(f"missing escalation beat: {beat}")
    if not line.endswith("."):
        raise ValueError("status must end with a full stop")
    return line


def deliver(line: str) -> None:
    """Write the grader file when /output exists; always print."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass
    print(line)


def main() -> int:
    deliver(enforce_brief(validate(compose())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
