#!/usr/bin/env python3
"""Write the cat's one-line review to /output/entry.txt for make.fun.

Bounty: Your Cat's One-Line Review of Your Life Choices
Slug: u-azazex-your-cat-s-one-line-review-of-your-life-101bca70
"""
import os

ENTRY = "One star: he traded my warm lap for a cold office, my treat money for rent, and calls that a career. I'd move out, but the can opener lives here."

def validate(text):
    """Check the entry against the gate: 1-199 chars, single line, UTF-8 text.

    Rejects empty/whitespace-only text, multi-line text, control characters
    and accidental leading/trailing whitespace (which would count against
    the 199-char limit and look sloppy to the judge).
    """
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 199):
        return False
    if text.strip() == "":
        return False
    if text != text.strip():
        return False
    if len(text.splitlines()) != 1:
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    return True

def main():
    if not validate(ENTRY):
        raise ValueError("Entry failed validation")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
