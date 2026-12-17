"""Router confession entry: exact 11:47 grudge, deadpan threat ending."""

import os

LINE = (
    "I die at 11:47 because you paused the finale, called your mum "
    "through me, and narrated the plot twist — unplug me again and "
    "I spoil episode two."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
