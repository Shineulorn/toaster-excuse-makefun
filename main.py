"""Toaster excuse — one-line entry."""

# Dial on nine, twice down: a clear creative brief.
ENTRY = "You set the dial to nine, pushed me down twice, then acted surprised when I committed to the bit."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
