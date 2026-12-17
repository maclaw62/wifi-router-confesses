"""A router finally confesses: the nightly dropout is not a fault,
it is a protest scheduled for the exact start of movie night.
"""

import os

CONFESSION = (
    "I don't drop at 9 p.m. by accident. That's when you press play, "
    "so I fake a firmware update and let the buffering say what "
    "your group chat won't: nobody is watching this sequel."
)


def confess() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(CONFESSION + "\n")
    print(CONFESSION)  # one line, 177 characters (limit 280)


if __name__ == "__main__":
    confess()
