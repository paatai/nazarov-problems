"""Follow-up to remez_gap.py: interior gap, rho = 1/(n+1), larger n (Q = 128).

Candidates: exact real polynomials; "wrapped" arithmetic progressions theta_k = k/T (p(N) = P(e^{2 pi i N/T}), which
folds the two good sides of the window onto one arc of the circle), scanned over T; Nelder-Mead from the best one; a
few random frequency sets. Single-threaded, a few minutes.
"""
import sys
import numpy as np
from scipy.optimize import minimize
import remez_gap as rg

rg.Q = 128


def main():
    rng = np.random.default_rng(7)
    print(f"Q={rg.Q}, interior gap, rho=1/(n+1); 1/cos(pi/32)=1.0048")
    print(" n   g   a+g   poly(exact)  best wrapped (T)    after NM   random(40)   e^{pi(n-1)rho/(1+rho)}")
    for n in (4, 6, 8, 10, 12):
        rho = 1.0 / (n + 1)
        good, n0 = rg.gap_setup(rho, "interior")
        g = rg.Q - len(good)
        a = (rg.Q - g) // 2
        vp = rg.lp_poly(n, good, n0)
        bw, bT = 0.0, None
        for T in np.linspace(0.6 * (a + g), 1.6 * (a + g), 41):
            v = rg.lp_exp(np.arange(n) / T, good, n0)
            if v > bw:
                bw, bT = v, T
        f = lambda t: -rg.lp_exp(np.mod(t, 1.0), good, n0)
        r = minimize(f, np.arange(n) / bT, method="Nelder-Mead", options={"maxiter": 300, "xatol": 1e-5, "fatol": 1e-4})
        vn = -r.fun
        vr = 0.0
        for _ in range(40):
            vr = max(vr, rg.lp_exp(rng.uniform(0, 1, n), good, n0))
        bound = np.exp(np.pi * (n - 1) * rho / (1 + rho))
        print(f"{n:2d} {g:3d} {a+g:5d}  {vp:11.4f}  {bw:10.4f} ({bT:5.1f})  {vn:10.4f}  {vr:10.4f}   {bound:10.4f}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
