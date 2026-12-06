"""SVG figure of a dissection record (pieces coloured, piece index written at the centroid of each component tile)."""
import json
import sys
import colorsys


def cart(p):
    x, y = p
    return ((x + y / 2.0) / 6.0, (y * 3 ** 0.5 / 2.0) / 6.0)


def svg(rec, fn, scale=60, labels=True):
    s, n = rec["s"], rec["n"]
    W = s * scale + 20
    H = s * scale * 3 ** 0.5 / 2 + 20
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}">',
           '<rect width="100%" height="100%" fill="white"/>']
    for i, piece in enumerate(rec["pieces"]):
        h = (i * 0.618034) % 1.0
        r, g, b = colorsys.hsv_to_rgb(h, 0.55, 0.95)
        col = f"rgb({int(r*255)},{int(g*255)},{int(b*255)})"
        for tri in piece:
            pts = [cart(p) for p in tri]
            ptxt = " ".join(f"{10+x*scale:.2f},{H-10-y*scale:.2f}" for x, y in pts)
            out.append(f'<polygon points="{ptxt}" fill="{col}" stroke="{col}" stroke-width="0.6"/>')
    # unit grid (thin)
    for k in range(s + 1):
        for (a, b) in (((k, 0), (k, s - k)), ((0, k), (s - k, k)), ((k, 0), (0, k))):
            x1, y1 = cart((6 * a[0], 6 * a[1]))
            x2, y2 = cart((6 * b[0], 6 * b[1]))
            out.append(f'<line x1="{10+x1*scale:.2f}" y1="{H-10-y1*scale:.2f}" x2="{10+x2*scale:.2f}" '
                       f'y2="{H-10-y2*scale:.2f}" stroke="#555" stroke-width="0.4"/>')
    if labels:
        for i, piece in enumerate(rec["pieces"]):
            for tri in piece:
                pts = [cart(p) for p in tri]
                cx = sum(p[0] for p in pts) / 3
                cy = sum(p[1] for p in pts) / 3
                out.append(f'<text x="{10+cx*scale:.2f}" y="{H-10-cy*scale+3:.2f}" font-size="{scale/7:.1f}" '
                           f'text-anchor="middle" fill="black">{i+1}</text>')
    out.append("</svg>")
    with open(fn, "w") as f:
        f.write("\n".join(out))


if __name__ == "__main__":
    rec = json.load(open(sys.argv[1]))
    svg(rec, sys.argv[2], labels=(len(sys.argv) < 4))
