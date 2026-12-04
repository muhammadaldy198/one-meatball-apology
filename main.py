"""Write a one-line apology to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry, I was so sure I'd fixed the recipe app's serving bug "
    "that I catered your wedding from it; "
    "180 guests are now sharing one meatball."
)


# The apology is the whole entry: one line, written exactly as judged.
def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
