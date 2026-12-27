"""Caught asleep in a meeting - a one-line excuse entry."""

import os

ENTRY = "Sorry, I wasn't asleep — I was buffering the Q3 forecast in power-saving mode."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
