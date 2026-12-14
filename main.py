"""Print one excuse for oversleeping, at most 120 characters."""

import os

LINE = (
    "My alarm rang, I negotiated a five-minute ceasefire, "
    "and woke up two hours into the peace talks."
)
MAX_CHARS = 120


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
