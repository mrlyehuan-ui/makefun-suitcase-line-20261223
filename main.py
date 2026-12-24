"""One line from your suitcase.

What actually came home from the trip: not souvenirs,
just sand in the shoes and a quieter heart.
The suitcase is unpacked; the trip is not.
"""

LINE = "I came home with sand in my shoes and a quieter heart."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
