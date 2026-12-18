"""Print a one-line excuse for being late to work."""

ENTRY = (
    "My commute was fine; I was delayed by five-minutes-ago me, "
    "who confidently swore we had plenty of time."
)


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
