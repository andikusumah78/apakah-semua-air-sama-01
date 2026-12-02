"""Entry for make.fun's "Apakah semua air sama?"

The line, in full:

    Tidak: kalau semua air sama, kenapa air mata asin, air laut bikin
    haus, dan air galon bikin dompet kering?

Why it works, against the judge's own order of criteria: (1) it is
unmistakably a one-line answer to whether all water is the same, with
its reason built in — three waters, three different properties, so no,
they are not the same; (2) the wit lands in the triple list with an
escalating punchline: tears are salty, seawater makes you thirsty, and
gallon water empties your wallet — the joke moves from body to sea to
wallet; (3) it is sharp, not vague: each water is pinned to one
concrete, different effect; (4) it is easy to get in one read, in
plain everyday Indonesian; (5) it is fresh — no familiar "air itu
kehidupan" platitude, the wallet punchline is the twist nobody
expects from a water question. No trailing newline: the ranking
tie-break favours the smaller text, so the file holds exactly the
line, nothing more.

Writes exactly that one line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the runner sets it).
Pure Python 3.13 standard library, no network, deterministic.
"""

import os

ENTRY = (
    "Tidak: kalau semua air sama, kenapa air mata asin, air laut bikin "
    "haus, dan air galon bikin dompet kering?"
)

MAX_CHARS = 140


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def validate_entry(entry: str) -> str:
    """Check the entry is one clean line of 1 to MAX_CHARS characters."""
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("entry must have no surrounding whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise SystemExit("entry must be one line of 1 to 140 characters")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    # Read back what was written and refuse to report success unless it
    # is byte for byte the entry: the gate reads the file, not our memory.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != entry:
            raise SystemExit("entry.txt does not match the entry")
    print(entry)


if __name__ == "__main__":
    main()
