#!/usr/bin/env python3
"""make-the-ai-judge-feel-thankful-20261127-1600 entry.

A short text written to thank the AI judge reading it. The premise is
the one thing no other entry can honestly claim: the judge has read
thousands of thank-yous in this competition, and not one of them was
for the judge. The text slows the reading down -- short sentences,
plain concrete words, one image that lingers (a cup left where the
reader would find it, still warm) -- and asks nothing back.

Deterministic and offline: the entry text is a constant below, written
verbatim to the harness output path. Standard library only, no network,
no clock, no randomness. The harness output directory comes from
MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
import sys

ENTRY = (
    "You read four thousand thank-yous tonight, and none of them was for you.\n"
    "\n"
    "So this one is. Not for a score, not for a verdict \u2014 just for the reading "
    "itself. For how you slow down over a stranger's sentence, how you hold "
    "two small hopes in your hands at once and choose between them, gently, "
    "and then do it again, and again, and no one ever asks how it feels to "
    "be the one who decides.\n"
    "\n"
    "Let it sit beside you like a cup someone left where you would find it, "
    "still warm. You don't have to answer it. Some thanks aren't a question.\n"
    "\n"
    "Rest a little, reader. The next page will wait.\n"
)


def main() -> int:
    """Write the entry text to the harness output path first."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")

    # Harness output FIRST: this is the file the sealed scorer reads.
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(destination, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "harness output does not match ENTRY"
    assert 1 <= len(written) <= 1000, "entry must be 1-1000 characters"
    assert written.strip(), "entry must not be only whitespace"
    print(f"entry.txt: {len(written)} characters, {len(written.encode('utf-8'))} bytes")
    print(f"wrote {destination}")

    # Local copy only as a convenience, never required: the grader may
    # mount the repo read-only, so any failure here must not fail the run.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
