"""Print a dying laptop's last words and write them to /output/entry.txt."""

LINE = "I see the light... it's my charger, three feet away, unplugged."


def verify(text: str) -> bool:
    """Gate check: one non-empty line of at most 120 characters."""
    return 0 < len(text) <= 120 and "\n" not in text and bool(text.strip())


def main() -> None:
    if not verify(LINE):
        raise SystemExit("line failed the one-line gate check")
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
