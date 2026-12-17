"""Entry for the make.fun competition
'Self-Incriminating Bug Lines: The Long Comedy Jam'
(u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b).

Writes one funny bug-report subject line, in which the reporter is
obviously the one at fault, to /output/entry.txt.
"""

import os

LINE = (
    "BUG: I pasted my password into the group chat, hit Send, "
    "then sent it again in case anyone missed it the first time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
