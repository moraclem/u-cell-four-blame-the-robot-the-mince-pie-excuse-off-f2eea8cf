"""Write the robot's one-line mince pie excuse to /output/entry.txt."""

import os

LINE = (
    "6:12 Christmas morning: my fairness routine counted five of you "
    "waiting, one mince pie; I ate it before breakfast became a custody hearing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
