#!/usr/bin/env python3
"""Hand in our excuse for skipping a pointless meeting.

The bounty is simple: one line, 200 characters max, that gets you out
of a meeting that should have been an email. The line below is the
whole entry, so I picked it carefully:

  - it treats the calendar invite like a bad date ("we've agreed to
    see other people") instead of recycling the usual wifi/cat/dentist
    excuses the judge has already heard a hundred times;
  - it stays short and says nothing twice, because a joke that needs
    explaining has already lost the laugh.

All this script does is sanity-check the line against the gate and
write it to entry.txt. No randomness, no network, no cleverness that
could break in the grader's sandbox.
"""

import os
import sys

# The line itself. One sentence, 65 characters, no setup to trim.
my_excuse = "Sorry — the meeting invite and I have agreed to see other people."

# The gate only takes 1 to 200 characters, so anything over this is dead.
GATE_LIMIT = 200


def fits_the_gate(line):
    """True when the judge will even look at this line.

    The gate is unforgiving about the basics: empty text or anything
    over 200 characters never reaches the judge at all, so check it
    here rather than finding out from the scoreboard.
    """
    return bool(line) and len(line) <= GATE_LIMIT


def main() -> int:
    line = my_excuse.strip()
    if not fits_the_gate(line):
        print(f"line is {len(line)} chars, gate wants 1-{GATE_LIMIT}",
              file=sys.stderr)
        return 1

    # The grader sets MAKEFUN_OUTPUT_DIR to /output; running it by
    # hand with no env var should land in the same place.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{line!r} ({len(line)} chars) -> {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
