"""Constructor D: small-cube maximisation of the p-Bernstein ratio on P^n_k.

Quantities (g real, deg g <= k, on {-1,1}^n):
  R_Delta(g) = ||Delta g||_p / (n ||g||_p)            (Problem prob:L1 asks R_Delta <= 1-c)
  R_infl(g)  = sum_i ||D_i g||_p^p / (n ||g||_p^p)    (equivalent form, Theorem 3.1 of constructor C)
Local maximisation (L-BFGS-B) from random and structured starts; values are LOWER bounds for the maxima.
Points x are bitmasks (bit i = 1 iff x_i = -1); w_S(x) = (-1)^{popcount(S & x)}.
Usage: python3 cube_bern.py n p kmin kmax nstarts [mode]   mode in {delta, infl}
"""
import sys, time
import numpy as np
from scipy.optimize import minimize


def fwht(a):
    a = a.copy()
    h = 1
    N = a.shape[0]
    while h < N:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :].copy()
        y = a[:, 1, :]
        a[:, 0, :] = x + y
        a[:, 1, :] = x - y
        a = a.reshape(N)
        h *= 2
    return a


def setup(n, k):
    N = 1 << n
    pc = np.array([bin(s).count("1") for s in range(N)])
    idx = np.nonzero(pc <= k)[0]
    return N, pc, idx


def make_obj(n, k, p, mode):
    N, pc, idx = setup(n, k)
    lev = pc[idx].astype(float)
    flips = [np.arange(N) ^ (1 << i) for i in range(n)]

    def vals(c):
        full = np.zeros(N)
        full[idx] = c
        return fwht(full)

    def f(c):
        full = np.zeros(N)
        full[idx] = c
        g = fwht(full)
        Eg = np.mean(np.abs(g) ** p)
        dgdc_g = p * np.abs(g) ** (p - 2) * g / N  # dE|g|^p/dg(x)
        if mode == "delta":
            full2 = np.zeros(N)
            full2[idx] = c * lev
            dg = fwht(full2)
            Ed = np.mean(np.abs(dg) ** p)
            gd = fwht(p * np.abs(dg) ** (p - 2) * dg / N)[idx] * lev
            num = Ed
            gnum = gd
        else:
            num = 0.0
            gx = np.zeros(N)
            for fl in flips:
                d = 0.5 * (g - g[fl])
                num += np.mean(np.abs(d) ** p)
                gx += p * np.abs(d) ** (p - 2) * d / N  # d/dg(x) of E|D_i g|^p (both x and x^i terms)
            gnum = fwht(gx)[idx]
        gden = fwht(dgdc_g)[idx]
        F = np.log(num) / p - np.log(Eg) / p
        G = gnum / (p * num) - gden / (p * Eg)
        return -F, -G

    return f, vals, idx, pc, N


def ratio(F, n, p, mode):
    # F = log(num)/p - log(den)/p
    if mode == "delta":
        return np.exp(F) / n
    return np.exp(p * F) / n


def run(n, p, k, nstarts, mode, seed=0):
    f, vals, idx, pc, N = make_obj(n, k, p, mode)
    rng = np.random.default_rng(seed + 1000 * k + n)
    best = (-np.inf, None)
    lev = pc[idx]
    for s in range(nstarts):
        if s == 0:
            c0 = np.zeros(len(idx)); c0[np.nonzero(lev == k)[0][0]] = 1.0  # character
            c0 += 1e-3 * rng.standard_normal(len(idx))
        elif s % 3 == 1:
            c0 = rng.standard_normal(len(idx)) * (1.0 + lev) ** 2  # weight top levels
        else:
            c0 = rng.standard_normal(len(idx))
        res = minimize(f, c0, jac=True, method="L-BFGS-B", options={"maxiter": 3000, "gtol": 1e-10})
        val = ratio(-res.fun, n, p, mode)
        if val > best[0]:
            best = (val, res.x)
    return best


if __name__ == "__main__":
    n = int(sys.argv[1]); p = float(sys.argv[2]); kmin = int(sys.argv[3]); kmax = int(sys.argv[4])
    nst = int(sys.argv[5]); mode = sys.argv[6] if len(sys.argv) > 6 else "delta"
    for k in range(kmin, kmax + 1):
        t0 = time.time()
        val, c = run(n, p, k, nst, mode)
        _, vals, idx, pc, N = make_obj(n, k, p, mode)
        g = vals(c)
        m2 = np.mean(g ** 2); m4 = np.mean(g ** 4); m6 = np.mean(g ** 6)
        flat = np.sqrt(m2 * m6) / m4
        print(f"n={n} p={p} k={k} mode={mode} best_ratio={val:.6f} k/n={k/n:.4f} flat(L2L6/L4^2)={flat:.4f} time={time.time()-t0:.1f}s", flush=True)
