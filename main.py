"""Write the typing-dots one-liner to the entry file."""

import os

LINE = (
    "She typed, stopped, typed again — I've now planned our breakup, "
    "our wedding, and a grocery list, and all I sent was 'haha yeah'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
