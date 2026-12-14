import os

LINE = "Sorry, I was buffering in a dream with unskippable ads. Premium consciousness costs $12.99 a month."


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, written


if __name__ == "__main__":
    main()
