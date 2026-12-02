"""Replace the console in an AI-edited Management pose with the canonical one.

Usage: polish_console.py CANONICAL_RGBA_PNG OUT_DIR GENERATED_FLAT_PNG [...]

The canonical console is the one in the shipped rest pose. For each generated
pose (Management on a flat green field) this script:
  1. keys the green off and resamples to the canonical canvas size;
  2. finds the scale and translation that best register the generated console
     box to the canonical one (normalised cross-correlation over scale);
  3. pastes the canonical console box and plinth over it, so that the part that
     must never change is identical in every pose by construction.
The lever shaft and everything above the box top stay as generated, because the
lever genuinely moves between poses.

Run with a Python that has numpy, opencv-python-headless and pillow.
"""
import os
import sys

import cv2
import numpy as np

CANVAS = (680, 850)  # width, height of every Management pose
# Template region used for registration: the box and plinth, clear of the figure.
TX0, TY0, TX1, TY1 = 20, 495, 245, 750
# Paste region: everything at or below the box top, left of the pipe loop's
# right edge, excluding the hanging chain that belongs to Management.
CUT_Y, RIGHT_X = 500, 266


def key(flat_bgr):
    b, g, r = [flat_bgr[..., i].astype(np.int32) for i in range(3)]
    d = g - np.maximum(r, b)
    alpha = np.clip((70 - d) / 45.0, 0, 1) * 255
    alpha[d < 25] = 255
    alpha = alpha.astype(np.uint8)
    g2 = np.where(d > 0, np.maximum(r, b), g)
    rgba = np.dstack([flat_bgr[..., 0], g2.astype(np.uint8), flat_bgr[..., 2], alpha])
    return rgba


def canonical_mask(canon):
    h, w = canon.shape[:2]
    m = canon[..., 3].astype(np.float32) / 255.0
    yy, xx = np.mgrid[0:h, 0:w]
    region = (yy >= CUT_Y) & (xx <= RIGHT_X) & ~((xx >= 248) & (yy < 545))
    m = (m * region).astype(np.float32)
    # soften the cut line across the top of the box over 4px (colour blend only)
    ramp = np.clip((yy - CUT_Y) / 4.0, 0, 1)
    return m, (m * ramp).astype(np.float32)


def register(flat, canon_gray):
    """Return (scale, tx, ty, score) mapping the generated image onto the canonical canvas."""
    tpl = canon_gray[TY0:TY1, TX0:TX1]
    best = (-1, None)
    for s in np.arange(0.92, 1.081, 0.01):
        scaled = cv2.resize(flat, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        if scaled.shape[0] < tpl.shape[0] or scaled.shape[1] < tpl.shape[1]:
            continue
        res = cv2.matchTemplate(scaled, tpl, cv2.TM_CCOEFF_NORMED)
        _, mx, _, loc = cv2.minMaxLoc(res)
        if mx > best[0]:
            best = (mx, (s, TX0 - loc[0], TY0 - loc[1]))
    return best[1] + (best[0],)


def main():
    canon_path, out_dir, *inputs = sys.argv[1:]
    os.makedirs(out_dir, exist_ok=True)
    canon = cv2.imread(canon_path, cv2.IMREAD_UNCHANGED)
    assert canon.shape[1::-1] == CANVAS, canon.shape
    cgray = cv2.cvtColor(cv2.cvtColor(canon[..., :3], cv2.COLOR_BGR2RGB), cv2.COLOR_RGB2GRAY)
    # match on a flattened canonical, as the generated images are flat green
    flat_canon = canon[..., :3].astype(np.float32)
    a = canon[..., 3:4].astype(np.float32) / 255.0
    flat_canon = (flat_canon * a + np.array([0, 255, 0], np.float32) * (1 - a)).astype(np.uint8)
    cgray = cv2.cvtColor(flat_canon, cv2.COLOR_BGR2GRAY)
    mask_hard, mask_soft = canonical_mask(canon)

    for p in inputs:
        flat = cv2.imread(p, cv2.IMREAD_COLOR)
        flat = cv2.resize(flat, CANVAS, interpolation=cv2.INTER_AREA)
        fgray = cv2.cvtColor(flat, cv2.COLOR_BGR2GRAY)
        s, tx, ty, score = register(fgray, cgray)
        M = np.array([[s, 0, tx], [0, s, ty]], np.float32)
        rgba = key(flat)
        warped = cv2.warpAffine(rgba, M, CANVAS, flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        # straight-alpha composite: canonical (weighted by mask) over generated
        # Remove what is left of the old console outside the canonical one: the
        # left/bottom bands, where Management never overlaps it.
        yy, xx = np.mgrid[0:CANVAS[1], 0:CANVAS[0]]
        outside = canon[..., 3] < 8
        band = ((xx <= 235) & (yy >= CUT_Y)) | ((yy >= 722) & (xx <= 270))
        warped[outside & band, 3] = 0
        t_rgb = warped[..., :3].astype(np.float32)
        t_a = warped[..., 3].astype(np.float32) / 255.0
        c_rgb = canon[..., :3].astype(np.float32)
        # alpha comes from the hard mask so the cut never leaves a translucent notch;
        # the soft ramp only blends colour where generated pixels exist to blend with
        w = np.where(t_a > 0.02, mask_soft, mask_hard)
        out_a = mask_hard + t_a * (1 - mask_hard)
        out_rgb = c_rgb * w[..., None] + t_rgb * (1 - w)[..., None]
        out = np.dstack([out_rgb, out_a * 255]).clip(0, 255).astype(np.uint8)
        # despeckle: drop opaque islands too small to be artwork
        n, labels, st, _ = cv2.connectedComponentsWithStats((out[..., 3] > 16).astype(np.uint8), connectivity=8)
        for i in range(1, n):
            if st[i, cv2.CC_STAT_AREA] < 80:
                out[labels == i, 3] = 0
        name = os.path.splitext(os.path.basename(p))[0]
        cv2.imwrite(os.path.join(out_dir, name + "-polished.png"), out)
        print(f"{name}: scale={s:.2f} shift=({tx:+d},{ty:+d})px match={score:.3f}")


main()
