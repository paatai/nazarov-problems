"""List saddles violating (*) (see wcheck.py) with details.  Exploration only."""
import sys
import numpy as np
from fastms import Field, gef, crit_points, zeros_of
from wcheck import trace_path

if __name__ == "__main__":
    s0, n = int(sys.argv[1]), int(sys.argv[2])
    B = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
    for seed in range(s0, s0 + n):
        rng = np.random.default_rng(seed)
        F = Field(gef(150, rng))
        crit, Lp = crit_points(F, B, h=0.08)
        zer = zeros_of(F, B + 2.0)
        for s, w in zip(crit, Lp):
            if abs(w) <= 1:
                continue
            al = np.angle(w)
            desc = 1j * np.exp(-0.5j * al)
            Us = F.U(np.array([s]))[0]
            res = []
            for sg in (1, -1):
                pts, e = trace_path(F, s + sg * 1e-6 * desc, zer)
                W = F.U(pts[5:]) + 0.5 * np.abs(pts[5:] - s) ** 2 - Us
                k = int(np.argmax(W))
                res.append((e, W[k], pts[5 + k], len(pts)))
            if max(r[1] for r in res) > 0:
                print("seed %d saddle %s |w|=%.3f U=%.3f" % (seed, np.round(s, 4), abs(w), Us))
                for e, m, p, L in res:
                    print("    end zero %d at %s  maxW-U(s)=%.4f at %s" % (e, np.round(zer[e], 3) if e >= 0 else None, m, np.round(p, 3)))
                sys.stdout.flush()
