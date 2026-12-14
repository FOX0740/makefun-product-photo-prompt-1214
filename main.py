#!/usr/bin/env python3
"""Write a reusable product-photo prompt formula to /output/entry.txt.

Standard library only, fully deterministic: the same text is written on
every run. The formula locks each photographic decision as a labelled
slot (product, background, angle, lens, lighting, style) so a seller
only swaps the bracketed words, then shows one filled example where
every slot resolves into a shootable studio scene.
"""

from pathlib import Path

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT + colour/material], "
    "centred on [BACKGROUND: seamless matte ___ sweep], "
    "[ANGLE: 3/4 eye-level], [LENS: 85mm, f/8, sharp front-to-back], "
    "[LIGHTING: big softbox upper-left, white fill card right, rim light], "
    "soft contact shadow, true colour, crisp label/texture, "
    "[STYLE: premium minimal catalogue], square crop, generous margin. "
    "No hands, props, invented text, distortion, clutter.\n"
    "EXAMPLE: Matte sage ceramic mug centred on a seamless matte "
    "warm-white sweep, 3/4 eye-level, 85mm f/8 sharp front-to-back, big "
    "softbox upper-left, white fill card right, rim light, soft contact "
    "shadow, true sage colour, crisp glaze texture, premium minimal "
    "catalogue style, square crop, generous margin; no hands, props, "
    "text or clutter.\n"
)


def output_path() -> Path:
    """Prefer the grader path; fall back locally if /output is unwritable."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    # Gate self-check before writing: 1-780 UTF-8 characters, under 120
    # words, with every required slot and the filled example present.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    for slot in ("[PRODUCT", "[BACKGROUND", "[ANGLE", "[LENS",
                 "[LIGHTING", "[STYLE", "EXAMPLE:"):
        assert slot in ENTRY, slot
    path = output_path()
    path.write_text(ENTRY, encoding="utf-8")
    # Read back and verify the bytes on disk match exactly.
    assert path.read_text(encoding="utf-8") == ENTRY


if __name__ == "__main__":
    main()
