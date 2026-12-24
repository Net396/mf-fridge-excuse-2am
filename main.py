"""The 2 AM Fridge Excuse.

One line, under 15 words, written to entry.txt.
The line: the fridge frames the cold pasta as a rescue, not a snack.
"""
import os

# Revised after a local run: twelve words, under the fifteen-word cap.

TEXT = "I'm not snacking, I'm rescuing this cold pasta from becoming food waste."


def main():
    assert "\n" not in TEXT and len(TEXT.split()) < 15, len(TEXT.split())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
