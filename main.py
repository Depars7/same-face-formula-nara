"""A reusable AI image formula locking face, style and light at once.

One named character is pasted verbatim into three scenes, with a
quality checklist that catches likeness drift, light mismatch and
palette creep. Fixed text: no input, no randomness, no network;
every run writes identical entry.txt bytes.
"""

import os

# Paste the anchors verbatim; never rebuild them from memory.
FORMULA = (
    "FACE LOCK (paste verbatim, never from memory): Nara, 28, warm tan skin, "
    "chin-length black bob, brown almond eyes, mole on left cheek, olive-green jacket. "
    "STYLE: 35mm film, fine grain, green-amber palette. "
    "LIGHT: softbox 45 degrees left + warm rim. "
    "SHOT: medium close-up, 3:4 portrait, one subject, fixed seed + one reference image of Nara. "
    "TEMPLATE: [FACE LOCK] + [SHOT] + [scene/action + eyeline] + [STYLE] + [LIGHT]; "
    "negative: new face, longer hair, different jacket, makeup change, extra people, text. "
    "SCENES (same lock): 1) Nara lighting a lantern at a night market, eyes down to the flame; "
    "2) Nara waiting on a rainy platform, looking left; "
    "3) Nara reading in a sunlit studio, looking at camera. "
    "QC: mole left? bob at chin? almond eyes? same olive jacket? light from left? "
    "palette holds? shot scale same? Regenerate if any answer is no."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FORMULA)


if __name__ == "__main__":
    main()
