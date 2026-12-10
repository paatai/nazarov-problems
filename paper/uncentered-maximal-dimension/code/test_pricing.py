"""Sanity test: exact lattice-corner pricing (price) vs brute-force random continuum squares, and direct
re-evaluation of the squares returned by price."""
import sys, json, time
import numpy as np
import fpl_diff_lp as F
import fpl_continuum_cg as C
import certify_dual as D

def direct_value(V, w, sx, sy, p, q, m, th):
    W, H = V.shape
    ux, uy = C.square_to_patterns(W, H, sx, sy, p, q, m, th)
    val = sum(vx * vy * w[i, j] for i, vx in ux.items() for j, vy in uy.items())
    return val - (m + th) ** 2

if __name__ == "__main__":
    path, L, g, h = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    V = F.two_holes(L, g, h)
    w = np.load(path); w = np.maximum(w, 0); w[~V] = 0
    t0 = time.time()
    cands, best = C.price(V, w, tol=-1e9, max_new=200)
    t1 = time.time()
    errs = [abs(direct_value(V, w, *c[1:]) - c[0]) for c in cands[:200]]
    bb, arg, nadm = D.brute_check(V, w, nsamp=int(sys.argv[5]) if len(sys.argv) > 5 else 100000)
    print(json.dumps(dict(price_best=best, price_sec=round(t1 - t0, 1), n_checked=len(errs),
                          max_abs_err_direct=max(errs), brute_best=bb, brute_arg=arg, brute_n_admissible=nadm,
                          brute_le_price=bool(bb <= best + 1e-9))))
