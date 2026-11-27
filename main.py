from pathlib import Path

LINE = "Buy the boring index fund, call Mom back, and stop rehearsing arguments in the shower, because nobody is keeping score but you."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
