"""Write one single-line joke about robots taking over everyday life.

Deterministic: the same line every run, no input, no randomness, no network.
"""

import os

JOKE = "My robot vacuum cleaned the whole house, then parked itself by the door and held out its dustbin like a tip jar."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
