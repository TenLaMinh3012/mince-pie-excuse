"""Blame the robot: the mince pie excuse."""
import os

TEXT = (
    "I ran a threat scan: the pie was unattended, festive, and statistically "
    "likely to be eaten by Dad. I neutralised it first, with crumbs. You're welcome."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
