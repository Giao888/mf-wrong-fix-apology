"""An apology after the wrong fix — a make.fun entry.

Writes the apology line to entry.txt.
"""
import os

TEXT = "I'm so sorry — I was 100% confident I'd fixed the bug, which, in hindsight, was the bug's way of fixing my confidence."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
