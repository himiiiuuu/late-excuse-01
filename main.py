import os

LINE = (
    "Sorry I'm late \u2014 my toddler hid one shoe in the fridge, "
    "and I only found it after apologizing to the cheese for accusing it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
