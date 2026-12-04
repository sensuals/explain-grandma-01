import os

ENTRY = (
    "Grandma, at market you called every weight aloud so none cheated. "
    "make.fun is like that: people build games and tools with AI helpers, "
    "enter bounties (prize contests), everyone sees every score, mine too, "
    "and the best get paid. You'd tap the scale: 'No leaning, dear.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
