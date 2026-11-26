"""Entry for make.fun bounty: u-mfnakmal-roast-your-own-agent-2d221bda.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR
(the current directory by default), with no trailing newline.
The line is validated for length before anything is written.
"""
import os

ENTRY = "My agent says 'done' in 0.3 seconds, then spends three hours proving the file it just deleted was never important."
MAX_CHARS = 200


def main():
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry length out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
