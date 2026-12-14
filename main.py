"""Write the Product Photo Prompt Formula entry to /output/entry.txt.

One reusable fill-in AI image prompt formula: every photographic decision
is a slot (lighting, background, camera angle, lens, style), plus one
filled example on a specific small product. The whole entry stays under
120 words and within the 1-780 character gate.
"""

import os

ENTRY = (
    "FORMULA: Studio photo of [PRODUCT], [MATERIAL + COLOUR], on [SURFACE], "
    "against [BACKGROUND]. Lighting: [LIGHTING: soft key left, fill right, "
    "faint rim]. Camera: [ANGLE: 45-degree three-quarter], [LENS: 85mm], "
    "f/[APERTURE: 8], product fills [FRAMING: two-thirds] of frame, "
    "[DEPTH: soft background blur]. Style: [STYLE: clean minimal "
    "e-commerce, true colour, crisp edges]. No hands, text, logos, clutter.\n"
    "\n"
    "EXAMPLE: Studio photo of a matte sage-green ceramic pour-over dripper "
    "on light oak against warm off-white. Lighting: soft key left, fill "
    "right, faint rim. Camera: 45-degree three-quarter, 85mm lens, f/8, "
    "dripper fills two-thirds of frame, background softly blurred. Style: "
    "clean minimal e-commerce, true colour, crisp edges. No hands, text, "
    "logos, clutter."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
