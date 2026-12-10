"""Light numerics for constructor_C.md, Section 7 (symmetric case, continuous binomial weight).

w(t) = Gamma(n+1) / (Gamma(t+1) Gamma(n-t+1)) 2^-n on [0, n] (log-concave; w(j) = C(n,j) 2^-n).
For real polynomials G of degree <= k, p = 4, maximise over G (L-BFGS-B, random + kernel starts):
  WBp = int_0^n |G'|^p w dt / sum_j |G(j)|^p w_j        (mixed continuous/discrete Bernstein, Lemma 7.2)
  WB  = int_0^n |G'|^p w dt / int_0^n |G|^p w dt        (continuous weighted Bernstein)
  MZ  = int_0^n |G|^p w dt  / sum_j |G(j)|^p w_j        (Marcinkiewicz-Zygmund, continuous <= discrete)
and check Lemma 7.1:  ||D_1 g||_p^p <= 2^{1-p} int |G'|^p w  at the WBp maximiser.
G = sum_m c_m pi_m, pi_m orthonormal for the discrete weight w^{2/p} (Stieltjes in mpmath); pi_m and
pi_m' are evaluated at real t by the three-term recurrence, multiplied through by w(t)^{1/p}.
Quadrature: 6-point Gauss-Legendre on every [j, j+1].  Values are lower bounds for the maxima.
Usage: python3 sym_cont.py n p k1,k2,... starts seed
"""
import sys
import math
import numpy as np
import mpmath as mp
from scipy.optimize import minimize


def stieltjes(n, p, kmax):
    mp.mp.dps = int(0.35 * n / p + 0.35 * n + 40)
    w = [mp.binomial(n, j) / mp.mpf(2) ** n for j in range(n + 1)]
    s = [wj ** (mp.mpf(1) / p) for wj in w]
    x = [mp.mpf(j) for j in range(n + 1)]
    nrm = mp.sqrt(mp.fsum(si * si for si in s))
    q_prev = [mp.mpf(0)] * (n + 1)
    q = [si / nrm for si in s]
    cols, A, B = [q], [], []
    b_prev = mp.mpf(0)
    for m in range(kmax):
        a = mp.fsum(x[j] * q[j] * q[j] for j in range(n + 1))
        r = [(x[j] - a) * q[j] - b_prev * q_prev[j] for j in range(n + 1)]
        for c in cols:
            h = mp.fsum(r[j] * c[j] for j in range(n + 1))
            r = [r[j] - h * c[j] for j in range(n + 1)]
        b = mp.sqrt(mp.fsum(rj * rj for rj in r))
        A.append(float(a)); B.append(float(b))
        q_prev, q = q, [rj / b for rj in r]
        b_prev = b
        cols.append(q)
    V = np.array([[float(c[j]) for c in cols] for j in range(n + 1)])
    return V, np.array(A), np.array(B), float(1 / nrm)


def eval_basis(t, n, p, A, B, pi0, kmax):
    """rows: w(t)^{1/p} pi_m(t) and w(t)^{1/p} pi_m'(t), m = 0..kmax."""
    lw = np.array([math.lgamma(n + 1) - math.lgamma(tt + 1) - math.lgamma(n - tt + 1) - n * math.log(2) for tt in t])
    s = np.exp(lw / p)
    psi = np.zeros((len(t), kmax + 1)); phi = np.zeros((len(t), kmax + 1))
    psi[:, 0] = s * pi0
    bprev = 0.0
    for m in range(kmax):
        prev = psi[:, m - 1] if m > 0 else 0.0
        dprev = phi[:, m - 1] if m > 0 else 0.0
        psi[:, m + 1] = ((t - A[m]) * psi[:, m] - bprev * prev) / B[m]
        phi[:, m + 1] = (psi[:, m] + (t - A[m]) * phi[:, m] - bprev * dprev) / B[m]
        bprev = B[m]
    return psi, phi


def lp_ratio(Mnum, Mden, p):
    def f(c):
        u = Mnum @ c; v = Mden @ c
        su = np.sum(np.abs(u) ** p); sv = np.sum(np.abs(v) ** p)
        val = -(np.log(su) - np.log(sv))
        g = -(p * Mnum.T @ (np.abs(u) ** (p - 1) * np.sign(u)) / su - p * Mden.T @ (np.abs(v) ** (p - 1) * np.sign(v)) / sv)
        return val, g
    return f


def main():
    n = int(sys.argv[1]); p = float(sys.argv[2]); ks = [int(z) for z in sys.argv[3].split(',')]
    R = int(sys.argv[4]); rng = np.random.default_rng(int(sys.argv[5]))
    kmax = max(ks)
    V, A, B, pi0 = stieltjes(n, p, kmax)
    xg, wg = np.polynomial.legendre.leggauss(6)
    t = np.concatenate([j + (xg + 1) / 2 for j in range(n)]); om = np.tile(wg / 2, n)
    psi, phi = eval_basis(t, n, p, A, B, pi0, kmax)
    jd = np.arange(n)
    Dmat = 0.5 * ((2.0 * (jd + 1) / n) ** (1 / p))[:, None] * V[1:, :] - 0.5 * ((2.0 * (n - jd) / n) ** (1 / p))[:, None] * V[:-1, :]
    for k in ks:
        Vk = V[:, :k + 1]; Pk = (om[:, None] ** (1 / p)) * psi[:, :k + 1]; Fk = (om[:, None] ** (1 / p)) * phi[:, :k + 1]
        out = {}
        for name, (Mn, Md) in {'WBp': (Fk, Vk), 'WB': (Fk, Pk), 'MZ': (Pk, Vk)}.items():
            f = lp_ratio(Mn, Md, p); best, bc = -np.inf, None
            st = [rng.standard_normal(k + 1) for _ in range(R)] + [Vk[j0, :].copy() for j0 in rng.integers(0, n + 1, size=R)]
            for c0 in st:
                res = minimize(f, c0, jac=True, method='L-BFGS-B', options={'maxiter': 4000})
                if -res.fun > best:
                    best, bc = -res.fun, res.x
            out[name] = (math.exp(best), bc)
        c = out['WBp'][1]
        d1 = np.sum(np.abs(Dmat[:, :k + 1] @ c) ** p); cont = np.sum(np.abs(Fk @ c) ** p)
        r = k / n
        print(f"n={n} p={p:g} k={k}  max WBp={out['WBp'][0]:.4e} (/(k/n)^(p/2)={out['WBp'][0] / r ** (p / 2):.3f}, "
              f"/2^(p-1)={out['WBp'][0] / 2 ** (p - 1):.4f})  max WB/(k/n)^(p/2)={out['WB'][0] / r ** (p / 2):.3f}  "
              f"max MZ={out['MZ'][0]:.4f}  Lemma7.1 check: ||D1g||^p / (2^(1-p) int|G'|^p w) = {d1 / (2 ** (1 - p) * cont):.4f}",
              flush=True)


if __name__ == '__main__':
    main()
