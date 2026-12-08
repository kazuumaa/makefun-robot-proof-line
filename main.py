"""Funniest "I'm Not a Robot" proof: one sentence, at most 25 words.

Writes the proof to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt),
enforcing the bounty gate: a single sentence of 1-250 characters, not
only whitespace, no newline.

The proof, in the writer's own voice: a small, concrete, embodied
human moment no agent can honestly claim - burning the toast, saying
sorry to the toaster out loud, and eating the charcoal anyway because
the butter was already on it.
"""

import os

# Invented here: burnt toast, an apology to an appliance, and butter
# already spread on charcoal. One sentence, 21 words.
LINE = (
    "I burned the toast, apologised to the toaster out loud, "
    "then ate the charcoal anyway because I had already buttered it."
)

MIN_LEN = 1
MAX_LEN = 250
MAX_WORDS = 25


def build_line() -> str:
    line = LINE.strip()
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(
            f"line is {len(line)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    if len(line.split()) > MAX_WORDS:
        raise ValueError(
            f"line is {len(line.split())} words, must be at most {MAX_WORDS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single sentence on one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main() -> None:
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be exactly the gated line.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("entry.txt on disk does not match the gated line")


if __name__ == "__main__":
    main()
