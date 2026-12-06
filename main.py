"""Vibe Check — a make.fun entry.

One line that nails a vibe: Sunday night, the whole group chat
online, nobody typing, everyone quietly negotiating with Monday.
Writes the line to entry.txt.
"""
import os

TEXT = "Sunday 11pm vibe: the whole group chat online, nobody typing, everyone quietly negotiating with Monday like it owes us money."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
