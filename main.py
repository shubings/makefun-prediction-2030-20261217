"""The Funniest 2030 Prediction in One Line entry.

Writes one funny, realistic prediction about 2030 to entry.txt inside
$MAKEFUN_OUTPUT_DIR when set, otherwise /output/entry.txt, falling
back to ./entry.txt. Stdlib only, deterministic, no network.

The line: by 2030 the appliances will have opinions and social lives,
but the human morning routine will be exactly as undefeated as today.
Judging brief: funny and easy to believe, wholesome, at most 160
characters. The fridge judging snacks and the car gossiping with the
toaster are both small steps from today's smart-home marketing, and
the snooze button needs no futuristic help at all.
"""

import os
from pathlib import Path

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
    assert 1 <= len(ENTRY_LINE) <= 160, len(ENTRY_LINE)
    payload = ENTRY_LINE + "\n"
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
