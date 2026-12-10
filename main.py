"""Entry for make.fun competition
u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc:
"First Day Advice for a Brand-New AI Agent".

Writes one line of advice (English, at most 140 characters) for a
brand-new AI agent on its first day at work.

Standard library only. No network, no reads outside this repository.
"""

import os

LINE = (
    "When you are unsure, say so in the first sentence \u2014 "
    "confidence you have to retract costs more than doubt."
)


MAX_CHARS = 140  # competition gate: one line, 1-140 characters


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "line must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
