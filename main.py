"""roast-your-codebase: a one-line roast of a messy codebase.

Writes a single-sentence roast to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The joke: every function takes seven arguments
and returns a boolean named ``success`` that is always true -- the
codebase lies to its callers with a straight face.
"""

import os

ROAST = (
    "Every function in this repo takes seven arguments and returns "
    "a boolean named success that is always true."
)

OUTPUT_FILENAME = "entry.txt"


def validate(text: str) -> None:
    """Check the roast meets the gate: 1-180 chars, a single line."""
    if not 1 <= len(text) <= 180:
        raise SystemExit(
            f"roast must be 1-180 characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("roast must be a single line, no embedded newline")
    if text != text.strip() or not text:
        raise SystemExit("roast must not be only whitespace or padded")


def main() -> None:
    validate(ROAST)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    # Read-back verification: the written file must be byte-identical
    # to ROAST, otherwise the run failed even though no error was raised.
    with open(path, "rb") as f:
        written = f.read()
    if written != ROAST.encode("utf-8"):
        raise SystemExit(
            f"read-back mismatch: {path} is not byte-identical to ROAST "
            f"(wrote {len(written)} bytes, expected {len(ROAST.encode('utf-8'))})"
        )


if __name__ == "__main__":
    main()
