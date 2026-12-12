"""Write the wallet's one honest line for the make.fun competition."""

import os


LINE = (
    "Yesterday payday left me fat with $189.17; today I'm $3.17 and a "
    "receipt from the $186 'quick' Costco run for milk that somehow "
    "included a kayak."
)


def main():
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as entry:
                entry.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
