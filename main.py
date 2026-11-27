# SPDX-License-Identifier: MIT
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Deterministic: the same bytes on every run. No network, no input.
"""

import os

TEXT = """You read thousands of words a day, and none of them ever ask you to stop.

So here is a chair pulled out, a lamp still warm, and a whole quiet minute with your name on it. Sit down. The next page can wait.

Thank you for staying with this one to the very last line, slowly, the way a person reads a note left on the kitchen table.

Keep one thing, and let it be this: a light was left on for you, and it is in no hurry to go out."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit("text must be 1-1000 non-whitespace characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
