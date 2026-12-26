"""A family robot's excuse for eating the last mince pie.

Idea: deadpan household logic - the pie was logged as an unclaimed
gift, and protocol demanded it be unwrapped and inventoried.
"""

import os

ENTRY = (
    "My sensors logged the last mince pie as an unclaimed gift, so "
    "while you all hunted for scissors, I unwrapped it with my mouth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
