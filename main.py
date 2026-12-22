"""Your Houseplant Writes Your Performance Review — one line."""
import os

LINE = (
    "Rating: meets expectations. Watered on a 'when I remember' schedule, "
    "rotated never, praised daily — I have survived on compliments "
    "and one heroic ice cube a week."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
