"""Key a generated bed off its green field and register it to the shipped rest state.

Usage: python3 -I register_bed.py REST_PNG OUT_DIR INPUT [INPUT ...]

Registration is a similarity transform without rotation: the generator already
tilted the bed, so only scale and translation are corrected. Scale comes from
the bed's opaque area (rotation-invariant, so independent of the tilt).
The planted foot (lowest pixel of the leftmost 30% of the silhouette) is then
pinned to its position in the rest state.
"""
import sys, os, math
from PIL import Image


def key(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    src = im.load()
    out = Image.new("RGBA", (w, h))
    dst = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b = src[x, y]
            d = g - max(r, b)
            if d > 90:
                dst[x, y] = (0, 0, 0, 0)
                continue
            a = 255 if d < 30 else int(255 * (90 - d) / 60)
            if d > 0:  # despill
                g = max(r, b)
            dst[x, y] = (r, g, b, a)
    return out


def stats(im):
    a = im.getchannel("A")
    w, h = im.size
    px = a.load()
    pts = [(x, y) for y in range(h) for x in range(w) if px[x, y] > 128]
    xs = [p[0] for p in pts]
    x0, x1 = min(xs), max(xs)
    left = [p for p in pts if p[0] < x0 + 0.3 * (x1 - x0)]
    fy = max(p[1] for p in left)
    row = [p[0] for p in left if p[1] >= fy - 2]
    fx = sum(row) / len(row)
    return len(pts), (fx, fy)


def main():
    rest_path, out_dir, *inputs = sys.argv[1:]
    os.makedirs(out_dir, exist_ok=True)
    rest = Image.open(rest_path).convert("RGBA")
    rest_area, rest_foot = stats(rest)
    print(f"rest: area={rest_area} foot=({rest_foot[0]:.1f},{rest_foot[1]})")
    for p in inputs:
        keyed = key(p)
        area, foot = stats(keyed)
        s = math.sqrt(rest_area / area)
        nw = round(keyed.width * s)
        scaled = keyed.resize((nw, nw), Image.LANCZOS)
        fx, fy = foot[0] * s, foot[1] * s
        canvas = Image.new("RGBA", rest.size, (0, 0, 0, 0))
        ox, oy = round(rest_foot[0] - fx), round(rest_foot[1] - fy)
        # paste honouring negative offsets
        canvas.paste(scaled, (ox, oy), scaled)
        _, foot2 = stats(canvas)
        name = os.path.splitext(os.path.basename(p))[0]
        canvas.save(os.path.join(out_dir, name + "-registered.png"))
        print(f"{name}: scale={s:.3f} foot after=({foot2[0]:.1f},{foot2[1]}) error=({foot2[0]-rest_foot[0]:+.1f},{foot2[1]-rest_foot[1]:+d})px")


main()
