"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's one-line confession to /output/entry.txt.
"""

from pathlib import Path

CONFESSION = (
    "I die at 11:11 because the neighbor's kid starts his nightly "
    "ranked match on my guest network, and his ping pays better "
    "than your movie ever did."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
