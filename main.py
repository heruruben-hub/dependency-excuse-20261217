"""One Tiny Helper (Plus Its Entourage).

A make.fun entry for "Just One More Dependency": a single-line excuse
from an AI agent who swears this install is the last one. The joke is
in the gap between the "tiny helper" pitch and the transitive crowd
that quietly moves in behind it.

Standard library only -- fittingly, this script needs no dependencies
at all to complain about dependencies.
"""

import os

# The entry itself: one line, one breath, one very small helper.
ENTRY = (
    "It's just one tiny helper — ignore its 847 transitive dependencies, "
    "the native build toolchain, and the Docker image now required to add two numbers."
)

MAX_LENGTH = 200
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def validate(text: str) -> str:
    """Return the text unchanged, or raise if it breaks the gate rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line, no newlines allowed.")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"Entry must be 1-{MAX_LENGTH} characters, got {len(text)}."
        )
    return text


def write_entry(text: str) -> str:
    """Write the entry plus a trailing newline; return the path used.

    Prefers /output/entry.txt (the bounty gate location) and falls back
    to a local entry.txt when /output is not writable, e.g. when running
    the script by hand outside the judging sandbox.
    """
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return OUTPUT_PATH
    except OSError:
        # No /output here -- the local file still proves the entry works.
        with open(FALLBACK_PATH, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        return FALLBACK_PATH


def main() -> None:
    text = validate(ENTRY)
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
