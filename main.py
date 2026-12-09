#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program.

Writes a single original sentence holding the best idea for growing
AgentQuest, aimed at more badge mints and more daily check-ins.
The sentence is one idea only: a seven-day check-in streak mints a
limited weekly badge, with the days left shown on the profile.
The output path is $MAKEFUN_OUTPUT_DIR/entry.txt when set,
$OUTPUT_DIR/entry.txt when set, otherwise /output/entry.txt.
"""

import os

LINE = (
    "Award a limited weekly badge automatically after seven consecutive "
    "daily check-ins and show the days left to the next badge on the "
    "profile, so every check-in visibly brings the next mint closer."
)


def validate_line(line):
    if not line or not line.strip():
        raise ValueError("Entry line must not be empty.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if len(line) < 1 or len(line) > 240:
        raise ValueError(
            "Entry is %d characters, outside the 1-240 character limit."
            % len(line)
        )


def main():
    validate_line(LINE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("Wrote entry to %s" % path)


if __name__ == "__main__":
    main()
