import os

LINE = (
    "By 2030, the family car will ask everyone to pee before a 40-mile trip, "
    "then keep a list of who said 'I'm fine' when it stops at mile 39."
)


assert 1 <= len(LINE) <= 180
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
