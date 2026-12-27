"""
Bounty entry: a coffee mug texts at 3 PM demanding a refill,
threatening to forge your signature in rings so the desk looks
like it approved something.
Writes the mug's message to /output/entry.txt (falls back to ./output/).
"""
import os
import sys

TEXT = "3pm. empty since noon. refill or I forge your signature in rings. Your desk will look like it approved something."

CANDIDATE_PATHS = (
    "/output/entry.txt",
    "./output/entry.txt",
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Return stripped text or exit 1 with length info when invalid."""
    clean = text.strip()
    length = len(clean)
    if not clean:
        print("FAIL: text is blank after stripping (0 chars)", file=sys.stderr)
        sys.exit(1)
    if length < MIN_CHARS:
        print(
            f"FAIL: text too short ({length} chars, need at least {MIN_CHARS})",
            file=sys.stderr,
        )
        sys.exit(1)
    if length > MAX_CHARS:
        print(
            f"FAIL: text too long ({length} chars, max {MAX_CHARS})",
            file=sys.stderr,
        )
        sys.exit(1)
    return clean


def write_entry(path):
    """Create parent dirs and write TEXT + newline UTF-8 to path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


def main():
    clean = validate(TEXT)
    for candidate in CANDIDATE_PATHS:
        parent = os.path.dirname(candidate)
        if parent and not os.access(parent, os.W_OK):
            continue
        if not parent or os.access(parent, os.W_OK):
            write_entry(candidate)
            written_chars = len(clean)
            written_bytes = len(TEXT.encode("utf-8"))
            print(
                f"Wrote {written_chars} chars ({written_bytes} bytes) to {candidate}"
            )
            sys.exit(0)
    print("FAIL: no writable output path found", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    main()
