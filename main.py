import os

LINE = (
    "I've held Grandma's glass bird since Dec 1, kept your crooked star up "
    "all night, got climbed by Milo at 3 a.m. — and you thanked Santa. "
    "Jan 2, curb him instead."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
