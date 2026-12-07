"""Replay the three code_A certificates with box() wrapped, to test whether every ball produced by box() really
contains its rectangle (box() builds arb((x0+x1)/2, (x1-x0)/2) from rounded binary64 midpoints and radii), and
whether the root rectangle of each cover contains the exact fundamental triangle."""
import io
import os
import sys
from contextlib import redirect_stdout

from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))


def wrap(mod):
    orig = mod.box
    stats = {"calls": 0, "fails": [], "min_slack": None}

    def box2(x0, x1, y0, y1):
        b = orig(x0, x1, y0, y1)
        stats["calls"] += 1
        ok = (b.real.contains(arb(x0)) and b.real.contains(arb(x1)) and b.imag.contains(arb(y0))
              and b.imag.contains(arb(y1)))
        if not ok:
            stats["fails"].append((x0, x1, y0, y1))
        sl = min(float((arb(x0) - b.real.lower()).lower()), float((b.real.upper() - arb(x1)).lower()),
                 float((arb(y0) - b.imag.lower()).lower()), float((b.imag.upper() - arb(y1)).lower()))
        stats["min_slack"] = sl if stats["min_slack"] is None else min(stats["min_slack"], sl)
        return b

    mod.box = box2
    return stats


def run(name, call):
    buf = io.StringIO()
    with redirect_stdout(buf):
        call()
    return buf.getvalue().strip().splitlines()[-1]


if __name__ == "__main__":
    import cert_square
    import cert_hex
    import cert_tri
    st = wrap(cert_square)
    sys.argv = ["cert_square.py"]
    last = run("square", cert_square.main)
    print("square: %s | box() calls %d, balls missing a corner: %d, min slack %.3g"
          % (last, st["calls"], len(st["fails"]), st["min_slack"]))
    st = wrap(cert_hex)
    sys.argv = ["cert_hex.py"]
    last = run("hex", cert_hex.main)
    print("hex:    %s | box() calls %d, balls missing a corner: %d, min slack %.3g"
          % (last, st["calls"], len(st["fails"]), st["min_slack"]))
    st = wrap(cert_tri)
    last = run("tri", lambda: cert_tri.certify(0.1, 0.2))
    print("tri:    %s | box() calls %d, balls missing a corner: %d, min slack %.3g"
          % (last, st["calls"], len(st["fails"]), st["min_slack"]))
    ctx.prec = 128
    PI = arb.pi()
    S3 = arb(3).sqrt()
    s = float(PI.sqrt().mid()) / 2
    print("root rectangles vs exact vertices (positive = root contains the vertex coordinate):")
    print("  square  s - sqrt(pi)/2           = %s" % (arb(s) - PI.sqrt() / 2).str(4))
    ctx.prec = 64
    W1 = (2 * arb.pi() / arb(3).sqrt()).sqrt()
    e = float(W1.mid()) / 2
    cy = float((W1 / (2 * arb(3).sqrt())).mid())
    ctx.prec = 128
    W1x = (2 * PI / S3).sqrt()
    print("  hex     e - w1/2                 = %s" % (arb(e) - W1x / 2).str(4))
    print("  hex     cy - w1/(2 sqrt 3)       = %s" % (arb(cy) - W1x / (2 * S3)).str(4))
    ctx.prec = 64
    lz = float(abs(cert_tri.P[1]).mid())
    lx = float((cert_tri.S3 * abs(cert_tri.P[1])).mid())
    ctx.prec = 128
    Zabs = (4 * PI / S3).sqrt() / (2 * S3)
    print("  tri     lz - |Z|                 = %s" % (arb(lz) - Zabs).str(4))
    print("  tri     lx - sqrt3 |Z|           = %s" % (arb(lx) - S3 * Zabs).str(4))
