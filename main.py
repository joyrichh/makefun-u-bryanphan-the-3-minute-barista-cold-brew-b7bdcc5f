#!/usr/bin/env python3
"""Write the single entry text to /output/entry.txt (deterministic, stdlib only)."""
import os

TEXT = 'Stir 100g medium-roast breadcrumb-coarse coffee + 500g cold filtered water (1:5); cover jar, fridge-steep 16h; strain—secret: never squeeze (bitter fines); dilute 1 part:2 water.'


def main() -> None:
    assert 1 <= len(TEXT) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
