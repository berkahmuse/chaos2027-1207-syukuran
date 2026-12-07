"""2027 Chaos Forecast — @syukuran entry.

Writes one line (<=140 chars) to /output/entry.txt.
The image: a cash-starved factory pays wages in rice, so payday
becomes a weigh-in before it becomes a payday.
Gate check: the line is 122 characters, inside the 140 cap.
"""

import os

FORECAST = (
    "By Dec 2027, a Bandung factory will pay 300 workers in 10kg rice "
    "sacks, and payday will start with a queue for the scales."
)


def main():
    assert 1 <= len(FORECAST) <= 140, len(FORECAST)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORECAST + "\n")


if __name__ == "__main__":
    main()
