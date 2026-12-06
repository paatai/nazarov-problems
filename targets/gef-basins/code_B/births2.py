"""Continuation g_t = cos t g0 + sin t g1: detect births of (saddle,max) pairs, then classify the newborn saddle.
(exploration only; NOT a proof)"""
import sys
import numpy as np
from fastms import Field, gef, crit_points, zeros_of, trace_all2 as trace_all


def crit_inner(F, B):
    z, Lp = crit_points(F, B, h=0.08)
    return z, Lp


def classify(F, crit, Lp, zer, s, w, box):
    al = np.angle(w)
    asc = np.exp(-0.5j * al)
    desc = 1j * asc
    st = np.array([s + 1e-7 * desc, s - 1e-7 * desc, s + 1e-7 * asc, s - 1e-7 * asc])
    endd, _ = trace_all(F, st[:2], -1, zer, crit, ds=0.004, nmax=20000, rz=0.01, rc=0.003, box=box)
    enda, _ = trace_all(F, st[2:], +1, zer, crit, ds=0.004, nmax=20000, rz=0.01, rc=0.003, box=box)
    return endd, enda


def max_degree(F, crit, Lp, zer, jmax, box):
    """number of ascending separatrices (of all saddles in the window) ending at crit[jmax]"""
    sad = np.abs(Lp) > 1
    S = crit[sad]; W = Lp[sad]
    al = np.angle(W)
    asc = np.exp(-0.5j * al)
    st = np.concatenate([S + 1e-7 * asc, S - 1e-7 * asc])
    enda, _ = trace_all(F, st, +1, zer, crit, ds=0.006, nmax=20000, rz=0.01, rc=0.004, box=box)
    hit = [i % len(S) for i, e in enumerate(enda) if e[0] == "c" and e[1] == jmax]
    return len(hit), [np.round(S[i], 3) for i in hit]


if __name__ == "__main__":
    seed, nt, dt = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    rng = np.random.default_rng(seed)
    c0, c1 = gef(150, rng), gef(150, rng)
    B, Bin = 4.0, 3.0
    prev = None
    for it in range(nt):
        t = it * dt
        F = Field(np.cos(t) * c0 + np.sin(t) * c1)
        z, Lp = crit_inner(F, B)
        if prev is not None:
            pz = prev
            new = [i for i in range(len(z)) if np.min(np.abs(pz - z[i])) > 0.02 and abs(z[i].real) < Bin and abs(z[i].imag) < Bin]
            sad_new = [i for i in new if abs(Lp[i]) > 1]
            max_new = [i for i in new if abs(Lp[i]) < 1]
            for i in sad_new:
                for j in max_new:
                    if abs(z[i] - z[j]) < 0.1:
                        zer = zeros_of(F, B + 1.5)
                        endd, enda = classify(F, z, Lp, zer, z[i], Lp[i], B + 1.5)
                        deg, who = max_degree(F, z, Lp, zer, j, B + 1.5)
                        loop = endd[0][0] == "z" and endd[1][0] == "z" and endd[0][1] == endd[1][1]
                        print("seed %d t=%.5f s=%s m=%s |s-m|=%.4f |w_s|=%.4f |w_m|=%.4f desc=%s asc=%s degmax=%d %s %s" %
                              (seed, t, np.round(z[i], 4), np.round(z[j], 4), abs(z[i] - z[j]), abs(Lp[i]), abs(Lp[j]),
                               endd, enda, deg, who, "LOOP" if loop else ""), flush=True)
        prev = z
