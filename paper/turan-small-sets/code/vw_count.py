"""Numerical check of Theorem VW (constructor_B.md, Section 4).

For a slow vector h = (h_0, ..., h_{m-1}) we count the periods W_i = [iT, (i+1)T],
T = 1/(4K), that contain a point with ||h'|| > K ||h||, and compare with s + Lambda,
for growing m.  psi^2 = sum_j |h_j'|^2 / sum_j |h_j|^2 is accumulated component by
component (memory O(grid)).  Grid spacing T/64; near-zeros are resolved because the
set {psi > K} around a (near-)common zero has length >= 1/K = 4T.

Models (h_j in E_s with frequencies in [0, Lam], or polynomial limits Lam -> 0):
  rand_exp     : independent random frequency sets, Gaussian coefficients
  common_exp   : one common frequency set, Gaussian coefficients per component
  poly_near    : h_j = prod_k (t - a_k - delta*eps_jk): s-1 near-common real zeros
  poly_indep   : h_j = prod_k (t - a_jk), independent uniform real zeros
  exp_lattice  : h_j = e^{i b_j t}(e^{i Lam t} - (1 + delta*eps_j)), s = 2: near-common zeros
                 on the lattice 2 pi Z / Lam
"""
import sys
import numpy as np


def accumulate(model, m, s, Lam, t, rng, delta=1e-3):
    nh2 = np.zeros_like(t)
    nd2 = np.zeros_like(t)
    if model == "common_exp":
        lam_c = np.sort(rng.uniform(0, Lam, s))
    if model == "poly_near":
        a = np.sort(rng.uniform(0.05, 0.95, s - 1))
    for j in range(m):
        if model in ("rand_exp", "common_exp"):
            lam = lam_c if model == "common_exp" else np.sort(rng.uniform(0, Lam, s))
            c = rng.standard_normal(s) + 1j * rng.standard_normal(s)
            E = np.exp(1j * np.outer(lam, t))
            h = c @ E
            hd = (1j * lam * c) @ E
        elif model in ("poly_near", "poly_indep"):
            if model == "poly_near":
                z = a + delta * rng.standard_normal(s - 1)
            else:
                z = rng.uniform(0, 1, s - 1)
            d = t[None, :] - z[:, None]
            k = len(z)
            pre = np.ones((k + 1, t.size))
            suf = np.ones((k + 1, t.size))
            for i in range(k):
                pre[i + 1] = pre[i] * d[i]
                suf[k - 1 - i] = suf[k - i] * d[k - 1 - i]
            h = pre[k]
            hd = sum(pre[i] * suf[i + 1] for i in range(k)) if k > 0 else np.zeros_like(t)
        elif model == "exp_lattice":
            b = rng.uniform(0, 1)
            e = 1 + delta * rng.standard_normal()
            ph = np.exp(1j * b * t)
            h = ph * (np.exp(1j * Lam * t) - e)
            hd = ph * (1j * (b + Lam) * np.exp(1j * Lam * t) - 1j * b * e)
        else:
            raise ValueError(model)
        nh2 += np.abs(h) ** 2
        nd2 += np.abs(hd) ** 2
    return nh2, nd2


def count_irregular(nh2, nd2, K, T, t):
    bad = nd2 > K * K * nh2
    npar = int(np.floor(1 / T))
    idx = np.minimum((t / T).astype(int), npar)
    sel = idx < npar
    return int(np.unique(idx[sel & bad]).size), npar


def run(model, s, Lam, Ks, ms, seeds=3):
    out = []
    for K in Ks:
        T = 1.0 / (4 * K)
        t = np.arange(0, 1, T / 64)
        for m in ms:
            cnts = []
            for sd in range(seeds):
                rng = np.random.default_rng(1000 * sd + 7)
                nh2, nd2 = accumulate(model, m, s, Lam, t, rng)
                c, npar = count_irregular(nh2, nd2, K, T, t)
                cnts.append(c)
            out.append((model, s, Lam, K, m, max(cnts), npar))
            print(f"{model:11s} s={s:2d} Lam={Lam:6.1f} K={K:5d} m={m:4d}  max#irregular={max(cnts):4d} of {npar:5d}"
                  f"   ratio to (s+Lam+1): {max(cnts)/(s+Lam+1):6.2f}", flush=True)
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    ms = [1, 4, 16, 64, 256]
    Ks = [100, 400]
    if which in ("all", "exp"):
        for s, Lam in [(4, 4.0), (8, 8.0), (8, 40.0)]:
            run("rand_exp", s, Lam, Ks, ms)
            run("common_exp", s, Lam, Ks, ms)
    if which in ("all", "poly"):
        for s in [4, 8, 16]:
            run("poly_near", s, 0.0, Ks, ms)
            run("poly_indep", s, 0.0, Ks, ms)
    if which in ("all", "lat"):
        for Lam in [20.0, 60.0, 200.0]:
            run("exp_lattice", 2, Lam, [400, 1600], ms)
