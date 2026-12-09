"""Symmetric tail functions on {-1,1}^n (functions of #{i: x_i=-1}), larger n.
For each (n, d, p): local optimisation of
   W/d   with W = min ||Delta F||_p/||F||_p,
   P/d   with P = min E[Delta F |F|^{p-2} F]/||F||_p^p,
   H     = max ||e^{-t Delta} F||_p/||F||_p at t = 1/d   (conjecture (C2) <=> H <= const < 1 uniformly... see NOTE)
Usage: python scan_sym.py n out.json [d1,d2,...]
Evidence only."""
import sys, json, time
import numpy as np
from hs_common import (krawtchouk_values, SymTail, optimise_ratio, optimise_poincare, standard_starts)


def bump_starts(Vfull, d, js):
    out = []
    for j0 in js:
        c = Vfull[j0, d:].copy()
        m = np.abs(c).max()
        if m > 0:
            out.append(c / m)
    return out


if __name__ == "__main__":
    n = int(sys.argv[1])
    out = sys.argv[2]
    if len(sys.argv) > 3:
        ds = [int(x) for x in sys.argv[3].split(",")]
    else:
        ds = sorted(set([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128]) & set(range(1, n + 1)))
    ps = [1.25, 1.5, 3.0, 4.0, 6.0]
    rng = np.random.default_rng(2)
    Vfull = krawtchouk_values(n)
    js = sorted(set([0, 1, 2, n // 8, n // 4, (3 * n) // 8, n // 2]))
    data = []
    warm = {}
    for d in ds:
        T = SymTail(n, d, Vfull)
        for p in ps:
            t0 = time.time()
            st = standard_starts(T, rng, nrand=4) + bump_starts(Vfull, d, js)
            for key in ["W", "P", "H"]:
                if (key, p) in warm:
                    prev = warm[(key, p)]
                    st_k = st + [prev[len(prev) - T.dim:]]
                else:
                    st_k = st
                if key == "W":
                    W, cW = optimise_ratio(T, p, T.lev, np.ones(T.dim), +1, st_k)
                    warm[(key, p)] = cW
                elif key == "P":
                    P, cP = optimise_poincare(T, p, st_k)
                    warm[(key, p)] = cP
                else:
                    H, cH = optimise_ratio(T, p, np.exp(-T.lev / d), np.ones(T.dim), -1, st_k)
                    warm[(key, p)] = cH
            rec = dict(n=n, d=d, p=p, W_over_d=W / d, P_over_d=P / d, H_at_1_over_d=H, secs=round(time.time() - t0, 2))
            data.append(rec)
            print(json.dumps(rec), flush=True)
        with open(out, "w") as fh:
            json.dump(data, fh, indent=0)
