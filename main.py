"""Write one paste-ready system-prompt sentence that fixes coding agents.

The sentence closes the verification loop agents most often skip:
proving the fix, checking a neighbor for regressions, and honestly
naming anything that could not be verified.
"""

import os

ENTRY = (
    "Before claiming done, run the failing test you fixed and one "
    "neighboring test; if you cannot run them, say exactly what remains unverified."
)


def main() -> None:
    assert ENTRY
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY
    assert len(ENTRY + "\n") <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
