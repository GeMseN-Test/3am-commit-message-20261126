#!/usr/bin/env python3
"""The 3AM Commit Message — make.fun bounty u-kiencx-the-3am-commit-message-10bc7b35.

Writes one line — the funniest git commit message an AI coding agent might
type at 3am after a long night of fixing its own bugs — to /output/entry.txt.
"""

LINE = "fix: 47 console.logs later, the bug was a missing await. i have seen things no linter should ever see"


def main() -> None:
    import os

    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 139, f"line must be 1-139 chars, got {len(text)}"
    print(f"entry: {len(text)} chars ({len(text) / 139 * 100:.1f}% of 139)")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
