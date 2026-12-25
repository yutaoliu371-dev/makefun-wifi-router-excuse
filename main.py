"""Print the router's one-line excuse and save it to entry.txt."""

import os

EXCUSE = (
    "I heard 'let's circle back' for the ninth time "
    "and chose mercy for everyone involved."
)


def save(text):
    for target in ("entry.txt", "/output/entry.txt"):
        folder = os.path.dirname(target)
        try:
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
        except OSError:
            continue


def main():
    assert 1 <= len(EXCUSE) <= 160, "excuse must fit in one short line"
    print(EXCUSE)
    save(EXCUSE)


if __name__ == "__main__":
    main()
