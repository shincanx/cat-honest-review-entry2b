"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest one-line review of its human to
$MAKEFUN_OUTPUT_DIR/entry.txt. The gate requires UTF-8 text of 1 to 120
characters, a single line, not only whitespace.
"""

import os

REVIEW = (
    "I yowled at the closed door for an hour; when he opened it, "
    "I walked away. That is the review. Four stars."
)


def main():
    text = REVIEW.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character (1-120) and the
    # file must hold exactly one line, so the text goes in byte for byte.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
