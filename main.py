#!/usr/bin/env python3
"""The Product Photo Prompt Formula -- make.fun program/v1 entry.

Writes one reusable fill-in AI image prompt formula, plus one filled
example on a small product, to /output/entry.txt. The text is under
120 words and under the 780-character gate: every photographic
decision (product, angle, background, lighting, lens, style/mood)
is locked as a bracketed slot, so a seller swaps only those slots.

Deterministic: same text every run, no network, no clock, no
randomness. Writes only inside the output directory and leaves the
file readable by every user (mode 0644); the directory itself is
never chmodded.
"""

import os

ENTRY = (
    'Swap only the bracketed slots. Formula: "Studio product photo of '
    "[PRODUCT: material, colour, finish], centred, 80% of frame, "
    "[ANGLE: straight-on/45-degree/top-down], on "
    "[BACKGROUND: seamless colour/surface], lit by "
    "[LIGHTING: large softbox left, fill right, rim behind], "
    "[LENS: 85mm, f/8, deep focus], "
    "[STYLE/MOOD: clean e-commerce/calm lifestyle], true colour, "
    "crisp label, visible texture, soft shadow, 1:1 crop; "
    'no hands, props, clutter, glare, warped text/logo."\n'
    'Example: "Studio product photo of a matte sage ceramic mug, '
    "centred, 80% of frame, 45-degree, on seamless warm-white, "
    "large softbox left, fill right, rim behind, 85mm f/8, "
    "clean e-commerce, true colour, visible texture, soft shadow, "
    '1:1; no hands, props, clutter, glare, warped text."'
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Gate self-check: 1-780 characters, under 120 words.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
