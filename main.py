"""Funniest Lost Sock Status Update — make.fun entry.

Writes one status update, in the voice of a lost sock, to /output/entry.txt
and prints it. The sock was hung on a mantel and filled with candy: it has
been mistaken for a Christmas stocking, and it is not correcting anyone.
"""

import os

# The line is built from its three beats: the mishap, the promotion the sock
# never asked for, and the deadpan refusal to set the record straight.
_BEATS = (
    "status: someone hung me on the mantel and filled me with candy.",
    "I am a stocking now.",
    "I am not correcting them.",
)
ENTRY = " ".join(_BEATS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
