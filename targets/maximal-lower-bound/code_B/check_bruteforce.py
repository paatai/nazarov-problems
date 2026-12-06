"""Cross-check oned.norm_p against a direct pointwise evaluation of M chi_E.
For x outside E: M_R(x) = max_{e_j > x} |E cap (x,e_j)|/(e_j - x), M_L similarly; M = max(M_L, M_R).
Integrate M^p on a fine nonuniform grid + analytic far tails."""
import numpy as np
from oned import norm_p, hier_set


def M_pointwise(s, e, x):
    lens = e - s
    P_e = np.cumsum(lens)                     # |E cap (-inf, e_j)|
    P_s = P_e - lens                          # |E cap (-inf, s_j)|
    # cumulative measure at x
    Px = np.interp(x, np.ravel(np.column_stack([s, e])), np.ravel(np.column_stack([P_s, P_e])),
                   left=0.0, right=lens.sum())
    out = np.empty_like(x)
    for i, xi in enumerate(x):
        r = e > xi
        mr = ((P_e[r] - Px[i]) / (e[r] - xi)).max() if r.any() else 0.0
        l = s < xi
        ml = ((Px[i] - P_s[l]) / (xi - s[l])).max() if l.any() else 0.0
        out[i] = min(1.0, max(mr, ml))
    return out


if __name__ == "__main__":
    for (m, dl, K) in [(2, 0.5, 3), (3, 0.3, 2)]:
        s, e = hier_set(m, dl, K)
        a, b = s[0], e[-1]
        L = b - a
        for p in (1.5, 2.0, 3.0):
            # inner region [a - 50L, b + 50L] with fine grid; far tails: M ~ |E|/dist
            xs = np.linspace(a - 50 * L, b + 50 * L, 400001)
            Mv = M_pointwise(s, e, xs)
            inner = np.trapezoid(Mv ** p, xs)
            E = (e - s).sum()
            # beyond: M(x) = |E|/(x - a) for x > b+50L (whole set is the best interval) -> tail
            tail_r = E ** p * (51 * L) ** (1 - p) / (p - 1)
            tail_l = tail_r
            brute = inner + tail_r + tail_l
            ls, _ = norm_p(s, e, p)
            print(f"m={m} delta={dl} K={K} p={p}: brute={brute/E:.5f} levelset={ls/E:.5f}")
