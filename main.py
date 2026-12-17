"""Entry for "The Funniest 2030 Prediction in One Line" ($2).

The brief asks for a single line, at most 160 characters, that is
funny, easy to believe, and wholesome. The joke here is a contrast:
by 2030 the appliances around us will plausibly have opinions and
social lives of their own -- a fridge that judges snacks is only a
small step from today's smart-home marketing, and a car gossiping
with a toaster is just the Internet of Things with better PR -- yet
the human in the middle will still be losing the oldest battle of
all, against the snooze button, now on an alarm clock with a PhD.

The program is deterministic and uses only the standard library.
It writes the entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR
when that variable is set, otherwise to /output/entry.txt, and
falls back to ./entry.txt if neither location is writable.
"""

import os
from pathlib import Path

# One line, funny + believable + wholesome, within the 160 limit.
ENTRY_LINE = (
    "By 2030 my fridge will judge my snacks, my car will gossip with "
    "my toaster, and I'll still hit snooze on an alarm clock with a PhD."
)


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    # Guard the brief locally: exactly one non-empty line, <=160 chars,
    # so a future edit to the joke can never silently break the rules.
    assert ENTRY_LINE == ENTRY_LINE.strip() and "\n" not in ENTRY_LINE
    assert 1 <= len(ENTRY_LINE) <= 160, len(ENTRY_LINE)
    payload = ENTRY_LINE + "\n"
    last_error = None
    seen = set()
    for target in candidate_paths():
        if target in seen:  # e.g. MAKEFUN_OUTPUT_DIR=/output
            continue
        seen.add(target)
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
