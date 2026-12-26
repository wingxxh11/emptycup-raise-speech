"""Empty coffee mug text message at 3 PM.

Joke structure:
- timestamp (3:04) when the plea is sent,
- empty-since (11:20) establishing how long the mug has waited,
- witnessed secret (marcus practiced his raise speech at 1:15, twice),
- deadpan addendum (the mug gave itself the raise) as the punchline.
"""

import os
import sys

LINE = "3:04. empty since 11:20, marcus. refill me or i tell dana you practiced your raise speech on me at 1:15. twice. you gave yourself the raise."


def validate(line):
    assert line, "entry line must be non-empty"
    assert len(line) <= 160, "entry line must be at most 160 characters"
    assert "\n" not in line and "\r" not in line, "entry line must be a single line"
    assert "3:04" in line, "entry line must contain 3:04"
    assert "refill" in line, "entry line must contain refill"
    assert line.endswith("raise."), "entry line must end with raise."
    assert "marcus" in line, "entry line must contain marcus"
    assert "dana" in line, "entry line must contain dana"


def write_entry(line):
    validate(line)
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = ["/output/entry.txt", os.path.join(here, "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory and not os.path.isdir(directory):
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError as error:
            last_error = error
    raise last_error


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()
