"""One-liner about how every variable ended up named data2.

The gate allows 1 to 200 characters of UTF-8 text. The line below is
counted in the test at the bottom of this file's history and stays
inside the limit; the program writes it verbatim on every run.
"""

import os

LINE = (
    "I named the first one data because I was certain, the second one "
    "data2 because I was tired, and by data_final_v3 I had stopped "
    "naming things and started apologizing to them in the comments."
)


def emit() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    emit()
