#!/usr/bin/env python3
# Mock-official court ruling that trivializes any argument and declares tacos — a deadpan authoritative mic-drop built on relatable group-chat exasperation.
"""Write the one reply that ends any group-chat argument."""

import os

ENTRY = (
    "The court finds all arguments equally valid and pointless. "
    "Per Article Seven of the Group Chat Charter, tacos are for everyone. Case dismissed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
