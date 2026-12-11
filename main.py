#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence to /output/entry.txt (the grader gate:
UTF-8 text of 1 to 180 characters). In the sandbox
MAKEFUN_OUTPUT_DIR is /output; locally it falls back to
/output too. Stdlib only. The thesis takes a side: humans,
because taste about embarrassment is not a metric yet.
Revision after the first gate test: 157 of 180 characters,
one sentence, direct answer first, reason second, as briefed.
"""

import os

LINE = "Humans will still ship better everyday apps by late 2027, because agents optimize the metric while humans notice the moment an app feels embarrassing to use."
assert 1 <= len(LINE) <= 180, len(LINE)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
