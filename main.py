#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent.

Writes a single unsent text message to /output/entry.txt.
Deterministic, standard library only, no network.
"""

from pathlib import Path

ENTRY = (
    "I deleted your number at 2 in the morning, then typed it from memory at "
    "breakfast just to prove I still could, which is exactly why "
    "I shouldn't have."
)


def output_dir() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    out = output_dir()
    # Clean only the contents of the output folder, never the folder itself:
    # the grader mounts it, and removing it would fail.
    for child in out.iterdir():
        if child.is_file() or child.is_symlink():
            child.unlink()
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
