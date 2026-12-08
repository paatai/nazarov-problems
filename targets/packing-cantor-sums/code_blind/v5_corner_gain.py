"""Evidence for V5: growth of E(r) = r^{-s} C_nu(r) for near-rational pairs.

nu = mu_a * mu_b.  Level-(L, L') discretisation: atoms T(w) = x_omega + y_tau, |omega| = L, |tau| = L',
equal weights.  For Z, Z' ~ nu:  |Z - Z'| = |T - T'| + O(eps),  eps = a^L + b^L', so
    C_disc(r - eps) <= C_nu(r) <= C_disc(r + eps)      (rigorous bracketing, up to float rounding).
We report E at r = a^n using C_disc(r +- eps) / r^s (lower/upper brackets).
"""
import sys
import numpy as np


def atoms(c, n):
    """All points (1-c) sum_{j<n} w_j c^j, w in {0,1}^n."""
    pts = np.zeros(1)
    for j in range(n):
        pts = np.concatenate([pts, pts + (1 - c) * c ** j])
    return pts


def corr_disc(T_sorted, r):
    lo = np.searchsorted(T_sorted, T_sorted - r, side="left")
    hi = np.searchsorted(T_sorted, T_sorted + r, side="right")
    N = T_sorted.size
    return float(np.sum(hi - lo)) / N ** 2


def run(a, b, L, Lp, nmax):
    da, db = np.log(2) / np.log(1 / a), np.log(2) / np.log(1 / b)
    s = da + db
    T = (atoms(a, L)[:, None] + atoms(b, Lp)[None, :]).ravel()
    T.sort()
    eps = a ** L + b ** Lp
    out = []
    for n in range(1, nmax + 1):
        r = a ** n
        lo = corr_disc(T, r - eps) / r ** s
        hi = corr_disc(T, r + eps) / r ** s
        out.append((n, lo, hi))
    return s, eps, out


if __name__ == "__main__":
    case = sys.argv[1] if len(sys.argv) > 1 else "q1p1"
    if case == "q1p1":
        a = 0.15
        L = Lp = 11
        nmax = 8
        for eta in [0.0, 1e-2, 1e-4, 1e-6]:
            b = a * np.exp(eta)  # a^1 = b^1 e^{-eta}
            s, eps, out = run(a, b, L, Lp, nmax)
            print(f"q=p=1 a={a} eta={eta:g} s={s:.4f} eps={eps:.2e} predicted plateau after J~{(np.log(1/eta)/np.log(1/a)) if eta>0 else np.inf:.1f} levels")
            for n, lo, hi in out:
                print(f"   n={n:2d}  E(a^n) in [{lo:8.3f},{hi:8.3f}]   1.5^n={1.5**n:8.3f}")
    elif case == "q2p1":
        a = 0.3
        L, Lp = 14, 7
        nmax = 12
        for eta in [0.0, 1e-3, 1e-5]:
            b = a ** 2 * np.exp(eta)  # a^2 = b e^{-eta}
            s, eps, out = run(a, b, L, Lp, nmax)
            print(f"q=2,p=1 a={a} eta={eta:g} s={s:.4f} eps={eps:.2e} predicted plateau after J~{(np.log(1/eta)/(2*np.log(1/a))) if eta>0 else np.inf:.1f} blocks")
            for n, lo, hi in out:
                print(f"   n={n:2d}  E(a^n) in [{lo:8.3f},{hi:8.3f}]   1.25^(n/2)={1.25**(n/2):8.3f}")
