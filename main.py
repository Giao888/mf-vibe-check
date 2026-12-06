"""Vibe Check — a make.fun entry.

One line, 1 to 199 characters, naming the vibe our own codebase
gives off: a group project where every part was written at 3am
and nobody ever met to agree on anything. Writes the line to entry.txt.
The sealed scorer only judges entry.txt of 1 to 199 characters,
so the line stays short and single-sentence on purpose.
"""
import os

TEXT = "Our codebase's vibe: a group project where everyone wrote their part at 3am and nobody ever met to agree on anything."

def main():
    # Keep the entry valid: one line, 1-199 chars, no trailing newline.
    assert 1 <= len(TEXT) <= 199
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
