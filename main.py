"""Write one excuse line for the printer failing at the worst moment.

Deterministic, stdlib only, no network. Writes the line to /output/entry.txt.

The angle here is different from the v1 entry (a printer that waits for the
boarding pass and takes the morning off): this printer does the whole job
except for the very last page, which it keeps for itself.
"""

import os

EXCUSE = (
    "My printer printed all 47 pages of my thesis without a hiccup, "
    "then kept the final page for itself as a souvenir."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
