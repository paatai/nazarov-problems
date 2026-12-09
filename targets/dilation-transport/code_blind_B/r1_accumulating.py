"""R1 with many gaps accumulating at a core point x* (left and right), LP test as in r1_lp.py.

C = K minus union of gaps (a_k, b_k) whose lengths decay geometrically towards x*, plus x* itself in C; optionally one
boundary gap.  'endpoints' mode uses only (I2) at the gap endpoints (what the proof uses); 'full' mode uses every core node.
"""
import numpy as np
from r1_lp import solve, make_density

rng = np.random.default_rng(11)

def accumulating_C(N, xstar_frac, ngaps, ratio, side, boundary):
    C = np.ones(N, bool)
    xs = int(N * xstar_frac)
    pos = xs
    L = max(2, int(N * 0.08))
    for k in range(ngaps):
        g = max(1, int(L * ratio ** k))
        c = max(1, int(0.6 * L * ratio ** k))
        if side in ('left', 'both'):
            lo = xs - (sum(max(1, int(L * ratio ** j)) + max(1, int(0.6 * L * ratio ** j)) for j in range(k + 1)))
            if lo > 2:
                C[lo:lo + g] = False
        if side in ('right', 'both'):
            hi = xs + sum(max(1, int(L * ratio ** j)) + max(1, int(0.6 * L * ratio ** j)) for j in range(k)) + c
            if hi + g < N - 2:
                C[hi:hi + g] = False
    if boundary:
        C[:max(1, N // 20)] = False
    return C, {xs}

if __name__ == '__main__':
    print("kappa delta density N mode #gaps s LP 1-phi(s) LP/(1-phi(s))")
    worst = 0
    for kap in [-0.5, 0.0, 0.5]:
        for kind in ['tent', 'random', 'model']:
            for (N, mode) in [(1500, 'endpoints'), (500, 'full')]:
                for side in ['left', 'right', 'both']:
                    dl = float(rng.uniform(0.2, 0.8))
                    al, be, p = make_density(kind, kap, rng)
                    C, pts = accumulating_C(N, 0.55, 12, 0.7, side, boundary=(side == 'both'))
                    ng = int(np.sum(np.diff(C.astype(int)) == -1) + (0 if C[0] else 1))
                    lp, bd, pb, s, st = solve(kap, dl, al, be, p, N, C, pts, mode)
                    worst = max(worst, lp / bd)
                    print(f"{kap:5} {dl:.3f} {kind:6} {N:5} {mode:9} {ng:3} {s:.4f} {lp:.5f} {bd:.5f} {lp / bd:.4f}")
    print(f"max ratio = {worst:.4f}")
