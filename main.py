"""One-line alarm-clock excuse, written to /output/entry.txt.

Drafted candidates (alarm clock's own voice, 200-char cap):
- Snooze nine times, then blamed me, though I am no life coach.
- Saw your 7 a.m. face, panicked, faked dead batteries.
- You slapped me across the room; I read it as 'message received.'
- In witness protection after yesterday's wall-throwing threat.
- Nine negotiated snoozes, then betrayal at 7:54, miracle-free.

Final line merges the nine snoozes and the throw into an RSVP joke:
concrete detail first, twist last, quotable in one breath.
"""

import os

ENTRY = (
    "I rang at 7:00; you snoozed me nine times, then threw me across "
    "the room, so I marked your RSVP as 'declined: consciousness.'"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
