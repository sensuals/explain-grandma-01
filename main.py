import os

ENTRY = (
    "Grandma, imagine the village baking contest, but every baker brings a "
    "little robot helper: together they bake the cakes, enter them for "
    "prizes, and the judges taste in front of everyone and pay the winner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
