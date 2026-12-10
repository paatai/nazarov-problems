"""Symmetric low-degree polynomials on {-1,1}^n: Bernstein / influence ratios in L^p(Bin(n,1/2)).

g(x) = G(j), j = #{i: x_i = -1}, G a polynomial of degree <= k.  Coordinates: v_j = w_j^(1/p) G(j),
w_j = C(n,j) 2^-n, so ||g||_p = ||v||_{l^p}.  The space {w^(1/p) G : deg G <= k} is spanned by the columns of
V = [w^(1/p) pi_0, ..., w^(1/p) pi_k], where pi_m are the orthonormal polynomials of the discrete weight
w^(2/p) on {0..n}; V has orthonormal columns in l^2 (computed by the Stieltjes procedure in mpmath, then
rounded), so the parametrisation v = V c is perfectly conditioned (no Krawtchouk coefficients are used).

Quantities (all exact formulas in the v-coordinates):
  D1 : ||D_1 g||_p / ||g||_p, where |D_1 g| = |G(j'+1) - G(j')|/2, j' ~ Bin(n-1,1/2);
       w'_j^(1/p) (G(j+1)-G(j)) = (2(j+1)/n)^(1/p) v_{j+1} - (2(n-j)/n)^(1/p) v_j.
  LAP: ||Delta g||_p / ||g||_p, 2 Delta G(j) = n G(j) - j G(j-1) - (n-j) G(j+1).
Maximisation: L-BFGS-B from random starts and from reproducing-kernel starts K_k(., j0).
Reported:  n*||D_1 g||^p/(k ||g||^p) (Conjecture 2.1 says <= 1),  ||D_1 g||/(sqrt(k/n)||g||),
           ||Delta g||/(n ||g||), ||Delta g||/(k ||g||).
Usage: python3 sym_bern.py n p k1,k2,... [quantity=D1|LAP|both] [starts]
"""
import sys
import json
import numpy as np
import mpmath as mp
from scipy.optimize import minimize


def basis(n, p, kmax):
    mp.mp.dps = int(0.35 * n / max(p, 1.0) + 0.35 * n + 40)
    w = [mp.binomial(n, j) / mp.mpf(2) ** n for j in range(n + 1)]
    s = [wj ** (mp.mpf(1) / p) for wj in w]  # sqrt of weight w^(2/p)
    x = [mp.mpf(j) for j in range(n + 1)]
    nrm = mp.sqrt(mp.fsum(si * si for si in s))
    q_prev = [mp.mpf(0)] * (n + 1)
    q = [si / nrm for si in s]
    cols = [q]
    b_prev = mp.mpf(0)
    for m in range(kmax):
        a = mp.fsum(x[j] * q[j] * q[j] for j in range(n + 1))
        r = [(x[j] - a) * q[j] - b_prev * q_prev[j] for j in range(n + 1)]
        # one step of full reorthogonalisation (cheap insurance)
        for c in cols:
            h = mp.fsum(r[j] * c[j] for j in range(n + 1))
            r = [r[j] - h * c[j] for j in range(n + 1)]
        b = mp.sqrt(mp.fsum(rj * rj for rj in r))
        q_prev, q = q, [rj / b for rj in r]
        b_prev = b
        cols.append(q)
    V = np.array([[float(c[j]) for c in cols] for j in range(n + 1)])
    return V


def operators(n, p):
    j = np.arange(n + 1, dtype=float)
    # D1 map: R^{n+1} -> R^{n}
    a = (2.0 * (np.arange(n) + 1) / n) ** (1.0 / p)   # coefficient of v_{j+1}
    b = (2.0 * (n - np.arange(n)) / n) ** (1.0 / p)   # coefficient of v_j
    D1 = np.zeros((n, n + 1))
    D1[np.arange(n), np.arange(n) + 1] = a
    D1[np.arange(n), np.arange(n)] = -b
    D1 *= 0.5
    L = np.zeros((n + 1, n + 1))
    L[np.arange(n + 1), np.arange(n + 1)] = n
    jj = np.arange(1, n + 1)
    L[jj, jj - 1] = -jj * ((n - jj + 1) / jj) ** (1.0 / p)
    jj = np.arange(0, n)
    L[jj, jj + 1] = -(n - jj) * ((jj + 1) / (n - jj)) ** (1.0 / p)
    L *= 0.5
    return D1, L


def maximise(M, Vk, p, starts, rng):
    A = M @ Vk

    def f(c):
        u = A @ c
        v = Vk @ c
        su = np.sum(np.abs(u) ** p)
        sv = np.sum(np.abs(v) ** p)
        val = -(np.log(su) - np.log(sv)) / p
        gu = A.T @ (np.abs(u) ** (p - 1) * np.sign(u)) / su
        gv = Vk.T @ (np.abs(v) ** (p - 1) * np.sign(v)) / sv
        return val, -(gu - gv)

    best, bestc = -np.inf, None
    for c0 in starts:
        res = minimize(f, c0, jac=True, method="L-BFGS-B", options={"maxiter": 3000, "maxfun": 6000})
        if -res.fun > best:
            best, bestc = -res.fun, res.x
    return np.exp(best), bestc


def main():
    n = int(sys.argv[1])
    p = float(sys.argv[2])
    ks = [int(t) for t in sys.argv[3].split(",")]
    qty = sys.argv[4] if len(sys.argv) > 4 else "both"
    nrand = int(sys.argv[5]) if len(sys.argv) > 5 else 6
    rng = np.random.default_rng(12345)
    V = basis(n, p, max(ks))
    orth = np.max(np.abs(V.T @ V - np.eye(V.shape[1])))
    D1, L = operators(n, p)
    for k in ks:
        Vk = V[:, : k + 1]
        starts = [rng.standard_normal(k + 1) for _ in range(nrand)]
        for j0 in np.linspace(0, n / 2, 6).astype(int):
            starts.append(Vk[j0, :].copy())  # reproducing kernel at j0 (in v-coordinates)
        out = {"n": n, "p": p, "k": k, "orth_err": float(orth)}
        if qty in ("D1", "both"):
            r, c = maximise(D1, Vk, p, starts, rng)
            v = Vk @ c
            mass = np.abs(v) ** p / np.sum(np.abs(v) ** p)
            cm = np.cumsum(mass)
            out.update({"D1_ratio": r, "conj21": n * r ** p / k, "D1_over_sqrt": r / np.sqrt(k / n),
                        "D1_mass_q05_q50_q95": [int(np.searchsorted(cm, t)) for t in (0.05, 0.5, 0.95)]})
        if qty in ("LAP", "both"):
            r, c = maximise(L, Vk, p, starts, rng)
            v = Vk @ c
            mass = np.abs(v) ** p / np.sum(np.abs(v) ** p)
            cm = np.cumsum(mass)
            out.update({"LAP_over_n": r / n, "LAP_over_k": r / k,
                        "LAP_mass_q05_q50_q95": [int(np.searchsorted(cm, t)) for t in (0.05, 0.5, 0.95)]})
        print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
