import os

LINE = (
    "Congrats, snooze #5: last-night you wanted a sunrise run, "
    "blanket-burrito you just promoted me to unpaid hostage negotiator."
)


def main():
    assert 1 <= len(LINE) <= 139
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
