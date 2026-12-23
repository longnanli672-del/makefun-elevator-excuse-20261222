from pathlib import Path

ENTRY = "I stopped because the delivery rider's hotpot broth was creeping toward my door track, and I refuse to become a soup elevator." + "\n"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
