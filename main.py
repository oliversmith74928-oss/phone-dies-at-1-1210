"""Phone Dies at 1%: One-Line Joke Contest entry."""

import os

def get_joke():
    return (
        "At 1%, I begged a stranger for a charger like it was a kidney, "
        "then felt the fully charged power bank in my own pocket."
    )


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(get_joke())


if __name__ == "__main__":
    main()
