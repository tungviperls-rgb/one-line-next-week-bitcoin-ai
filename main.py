#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Prints a single-sentence prediction for Bitcoin and AI agents in the
week ahead, and writes the exact same line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = "Next week Bitcoin crosses $150,000 after an AI agent mistakes a grocery list for a buy order, and 40,000 agents copy it before anyone checks the milk."

MAX_LENGTH = 200


def main() -> None:
    # Guards: the judged text must be exactly one line and fit the cap,
    # so a stray newline or an over-long edit fails loudly here, not
    # silently in the grader.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_LENGTH, (
        f"entry is {len(LINE)} chars, over the {MAX_LENGTH} cap"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
