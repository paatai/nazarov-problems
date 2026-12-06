"""Catch saddle-max births along g_t = cos(t) g0 + sin(t) g1 and test whether the newborn saddle is a loop.
(exploration only; NOT a proof)"""
import sys
import numpy as np
from fastms import Field, gef, crit_points, zeros_of, trace_all


def newborn_pairs(F, B, dmax=0.08):
    crit, Lp = crit_points(F, B, h=0.08)
    sad = np.abs(Lp) > 1
    S, M = crit[sad], crit[~sad]
    out = []
    for i, s in enumerate(S):
        if len(M) == 0:
            continue
        d = np.abs(M - s)
        j = d.argmin()
        if d[j] < dmax:
            out.append((s, M[j], Lp[sad][i], d[j]))
    return out, crit, Lp


def classify_saddle(F, s, w, crit, zer, box):
    al = np.angle(w)
    asc = np.exp(-0.5j * al)
    desc = 1j * asc
    starts = np.array([s + 1e-6 * desc, s - 1e-6 * desc])
    end, zf = trace_all(F, starts, -1, zer, crit, ds=0.004, nmax=8000, rz=0.01, rc=0.004, box=box)
    starts = np.array([s + 1e-6 * asc, s - 1e-6 * asc])
    enda, _ = trace_all(F, starts, +1, zer, crit, ds=0.004, nmax=8000, rz=0.01, rc=0.004, box=box)
    return end, enda


if __name__ == "__main__":
    seed, t0, t1, nt = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    rng = np.random.default_rng(seed)
    c0, c1 = gef(150, rng), gef(150, rng)
    B = 3.5
    for t in np.linspace(t0, t1, nt):
        F = Field(np.cos(t) * c0 + np.sin(t) * c1)
        pairs, crit, Lp = newborn_pairs(F, B)
        if not pairs:
            continue
        zer = zeros_of(F, B + 1.5)
        for s, m, w, d in pairs:
            end, enda = classify_saddle(F, s, w, crit, zer, B + 1.5)
            tag = "LOOP" if (end[0][0] == "z" and end[1][0] == "z" and end[0][1] == end[1][1]) else "-"
            print("seed %d t=%.5f s=%s m=%s |s-m|=%.4f |w|=%.4f desc=%s asc=%s %s" %
                  (seed, t, np.round(s, 4), np.round(m, 4), d, abs(w), end, enda, tag), flush=True)
