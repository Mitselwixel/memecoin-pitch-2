"""UNDO — the first memecoin with a working undo button.

Writes the one-line pitch to /output/entry.txt.
"""

# The pitch is a single line of exactly 157 characters (bounty limit: 1-160),
# written verbatim followed by one trailing newline.
PITCH = "UNDO is the first memecoin with a working undo button: press it, your trade never happened, which is why its whole market cap is one guy pressing it forever."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
