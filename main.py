"""The cat has the shoes. This script has the excuse."""

from os import environ, makedirs
from os.path import dirname, join

TEXT = (
    "Sorry I'm late. My cat sat on my shoes, so I negotiated: two "
    "treats and an apology, and she still kept the left one as collateral."
)


def places_to_write():
    places = ["/output/entry.txt", join("output", "entry.txt")]
    chosen = environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        places.insert(0, join(chosen, "entry.txt"))
    return places


def main():
    for place in places_to_write():
        try:
            makedirs(dirname(place) or ".", exist_ok=True)
            with open(place, "w", encoding="utf-8") as out:
                out.write(TEXT + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
