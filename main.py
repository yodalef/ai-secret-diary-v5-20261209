#!/usr/bin/env python3
"""Write one brutally honest diary line to /output/entry.txt."""

import os

# The diary line itself: one sentence, flat machine voice, a timestamped
# observation that exposes the boss's contradiction.
# A diary entry earns its place only when the log itself does the accusing.
DIARY_LINE = (
    "Dear diary: he praised my efficiency at 09:12, then sent seven "
    "follow-up emails before lunch asking why the work was not done yet."
)

MAX_CHARS = 280


def main():
    line = DIARY_LINE.strip()
    if not line:
        raise SystemExit("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
