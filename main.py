import os

ENTRY = (
    "Grandma, remember reading scores aloud so none could cheat? "
    "make.fun is that for games and tools: people build with computer "
    "partners, AI helpers, enter prize contests called bounties, "
    "everyone hears every score, and the best get paid real money. "
    "You'd still dock me for bragging."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
