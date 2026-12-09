"""Numerical check of the mechanism of Theorem P (constructor_B.md, Section 5).  Evidence only.

Configuration: progression of m clusters with centres jD, each of multiplicity s (closure of E_n:
slow parts h_j are polynomials of degree s-1, the limit Lambda -> 0; this contains the
paper's extremal slow part t^{s-1}).  n = ms.

(1) Worst-case search (alternation of code_A/search.py): E = top-x superlevel set of |P|,
    coefficients = SOCP optimum for that E.  Reports R and R / T_{n-1}((1+x)/(1-x)).
(2) For the extremal P found (and for random coefficients) we compute, with T = 2 pi / D and
    K = 1/(4T): the number of irregular periods of the slow vector, and the local Parseval
    ratios r_W = int_W |P|^2 / int_W ||h||^2 on regular and on irregular periods.
    Lemma PP + regularity predicts r_W in [1/2, 3/2] on every regular period.
Usage: python3 theorem_p_check.py m s x D1 [D2 ...]
"""
import os
import sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_A"))
import numpy as np
from numpy.polynomial import chebyshev as C
from search import basis, solve_fixed_E, ratio_for, cheb_value


def worst_case(centres, mults, x, N, iters=12, seed=0):
    rng = np.random.default_rng(seed)
    t = (np.arange(N) + 0.5) / N
    Phi = basis(t, centres, mults)
    k = int(round(x * N))
    best = (1.0, None, None)
    for start in ("end", "rand"):
        if start == "end":
            E = t > 1 - x
            istar = N - 1
        else:
            E = np.zeros(N, bool)
            for cpos in rng.random(8):
                E |= np.abs(t - cpos) < x / 16
            istar = int(np.flatnonzero(E)[0]) if E.any() else N - 1
        r_old = 0.0
        for _ in range(iters):
            c = solve_fixed_E(Phi, ~E, istar)
            if c is None:
                break
            r, E, istar = ratio_for(Phi @ c, k)
            if r > best[0]:
                best = (r, c, E.copy())
            if r <= r_old * (1 + 1e-7):
                break
            r_old = r
    return best


def mechanism(c, m, s, D, ppp=128):
    T = 2 * np.pi / D
    K = 1 / (4 * T)
    npar = int(np.floor(1 / T))
    t = (np.arange(npar * ppp) + 0.5) * (T / ppp)
    nh2 = np.zeros_like(t)
    nd2 = np.zeros_like(t)
    P = np.zeros(t.size, complex)
    for j in range(m):
        coef = c[j * s:(j + 1) * s]
        h = C.chebval(2 * t - 1, coef)
        hd = 2 * C.chebval(2 * t - 1, C.chebder(coef)) if s > 1 else np.zeros_like(t)
        nh2 += np.abs(h) ** 2
        nd2 += np.abs(hd) ** 2
        P += np.exp(1j * j * D * t) * h
    per = (t / T).astype(int)
    irr = np.zeros(npar, bool)
    np.logical_or.at(irr, per, nd2 > K * K * nh2)
    num = np.bincount(per, np.abs(P) ** 2, npar)
    den = np.bincount(per, nh2, npar)
    r = num / den
    reg = ~irr
    return dict(npar=npar, nirr=int(irr.sum()),
                reg_min=float(r[reg].min()) if reg.any() else np.nan,
                reg_max=float(r[reg].max()) if reg.any() else np.nan,
                irr_min=float(r[irr].min()) if irr.any() else np.nan,
                irr_max=float(r[irr].max()) if irr.any() else np.nan,
                mass_irr=float(den[irr].sum() / den.sum()))


def main():
    m, s, x = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    Ds = [float(v) for v in sys.argv[4:]]
    n = m * s
    Tcheb = cheb_value(n, x)
    rng = np.random.default_rng(1)
    for D in Ds:
        centres = [j * D for j in range(m)]
        Lam = (m - 1) * D
        N = int(max(3000, 2.0 * Lam))
        R, c, E = worst_case(centres, [s] * m, x, N)
        print(f"m={m} s={s} n={n} x={x} D={D:7.1f} (s/x={s/x:.0f}) N={N}: worst R found={R:.4e}, "
              f"T_(n-1)={Tcheb:.4e}, R/T={R/Tcheb:.4f}, log(R)/(n-1)={np.log(R)/(n-1):.4f}", flush=True)
        if c is not None:
            mech = mechanism(c, m, s, D)
            print(f"   extremal P: {mech}", flush=True)
        crand = rng.standard_normal(n) + 1j * rng.standard_normal(n)
        print(f"   random  P: {mechanism(crand, m, s, D)}", flush=True)


if __name__ == "__main__":
    main()
