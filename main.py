import os

ENTRY = (
    "Grandma, make.fun is a potluck with prize money: people and their "
    "robot helpers cook up little inventions to bring, enter them in the "
    "contest, and everyone watches the judges taste every dish and pay "
    "the cook whose pot comes back empty."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
