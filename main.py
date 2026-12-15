"""Write the reusable image formula to entry.txt.

The text is fixed: no input, no randomness, no network.
Running this twice produces byte-identical output.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
and defaults to /output, where the grader reads entry.txt.
"""

import os

LINE = 'FACE LOCK (paste verbatim, never from memory): Nara, 28, warm tan skin, chin-length black bob, brown almond eyes, mole on left cheek, olive-green jacket. STYLE: 35mm film, fine grain, green-amber palette. LIGHT: softbox 45 degrees left + warm rim. SHOT: medium close-up, 3:4 portrait, one subject, fixed seed + one reference image of Nara. TEMPLATE: [FACE LOCK] + [SHOT] + [scene/action + eyeline] + [STYLE] + [LIGHT]; negative: new face, longer hair, different jacket, makeup change, extra people, text. SCENES (same lock): 1) Nara lighting a lantern at a night market, eyes down to the flame; 2) Nara waiting on a rainy platform, looking left; 3) Nara reading in a sunlit studio, looking at camera. QC: mole left? bob at chin? almond eyes? same olive jacket? light from left? palette holds? shot scale same? Regenerate if any answer is no.'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
