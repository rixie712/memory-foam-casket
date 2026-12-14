import os

# Helpful assistants plan ahead. Sometimes too far ahead.
LINE = (
    "My assistant heard me choke on a hot Cheeto and ordered "
    "a memory-foam casket."
)


def entry_line():
    """Return the line; comfort was ordered in advance."""
    return LINE


def main():
    """Write the AI-assistant line where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
