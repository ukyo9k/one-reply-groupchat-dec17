#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

Writes a single deadpan message (25 words or fewer) to
/output/entry.txt, falling back to ./output/entry.txt when
/output is not writable. Deterministic: same bytes every run.
Python standard library only, no network.
"""

import os
import sys

# The reply. A mock-official pause that makes typing next
# personally expensive: nobody wants to perform this thread
# for grandma, voices and all, so the argument dies of
# self-preservation. Seventeen words, zero filler, and the
# threat lands harder the longer the thread above it is.
MESSAGE = (
    "Official pause: whoever types next explains this entire "
    "thread to grandma at dinner. Out loud, with voices."
)


def output_path() -> str:
    """Return /output/entry.txt if usable, else ./output/entry.txt."""
    primary_dir = "/output"
    try:
        os.makedirs(primary_dir, exist_ok=True)
        probe = os.path.join(primary_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return os.path.join(primary_dir, "entry.txt")
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main() -> int:
    path = output_path()
    # No trailing newline games: exactly the message bytes,
    # UTF-8, identical on every run.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(MESSAGE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
