"""Write a one-line excuse for forgetting a birthday."""

import os

EXCUSE = (
    "I set fourteen reminders for your birthday, then spent the whole day "
    "reassuring each one that I'd remembered — until reassuring them used "
    "up the entire birthday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
