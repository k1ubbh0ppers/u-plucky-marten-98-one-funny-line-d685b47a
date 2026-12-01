"""Entry script for the One Funny Line bounty.

Drops a single joke into the grader's output folder.
"""

from pathlib import Path
import os

JOKE = "I told my smart speaker a joke. It said, 'Playing Despacito.' That's the closest it's ever come to roasting me."

# The contest gate: the entry must be one line of UTF-8 text, 1 to 200
# characters, and not only whitespace. Check it here so a bad line fails
# loudly on our side instead of silently scoring zero on the server.
MAX_CHARS = 200


def check_joke() -> None:
    if not JOKE.strip():
        raise ValueError("joke is empty or only whitespace")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    if len(JOKE) > MAX_CHARS:
        raise ValueError(f"joke is {len(JOKE)} characters, over the {MAX_CHARS} limit")


def entry_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def save_joke() -> None:
    check_joke()
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    save_joke()
