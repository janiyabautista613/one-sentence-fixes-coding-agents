#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to entry.txt. The line targets the
most common coding-agent failure mode in production work: inventing an
API, flag or function that does not exist and building on it. It tells
the agent exactly what to do instead — verify the call against the
installed library or its docs before using it, and say so when it
cannot be verified — so the line can be pasted into a system prompt or
CLAUDE.md unchanged.

Stdlib only: the grader image has no Pillow and no network.
"""

import os

# The one sentence. 125 characters, well under the 200-character gate.
SENTENCE = (
    "Before calling any API, verify it exists in the installed library "
    "or docs; if you cannot verify it, say so and do not use it."
)


def main() -> None:
    # The gate allows 1 to 200 characters of UTF-8 text; refuse to emit
    # anything outside it rather than submit an invalid entry.
    if not 1 <= len(SENTENCE) <= 200 or not SENTENCE.strip():
        raise SystemExit("sentence outside the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
