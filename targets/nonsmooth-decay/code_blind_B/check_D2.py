#!/usr/bin/env python3
"""Numerical evidence for claim D2 (blind reconstruction B, problem N180). Evidence only, not proof.

For random multi-scale self-adjoint A and P0 with ||P0|| = g (mostly non-normal, not commuting with A):
 (1) exact identities  w m' = -Q m,  w^2 m'' = 2 Q^2 m  with  Q = I - m (I - P0), checked against finite
     differences, and the bounds ||m|| <= 1/(1-g), ||w m'|| <= 2/(1-g)^2, ||w^2 m''|| <= 8/(1-g)^3 on a
     log grid of frequencies (A may be singular here);
 (2) for invertible A, the kernel K(t) = (2 pi)^{-1} int m(w) e^{iwt} dw from the eigen-decomposition of
     A^{-1}(I - P0), and the scale-invariant quantities
        S  = sup_t |t| ||K(t)||,   B = sup_s int_{|t|>2|s|} ||K(t-s) - K(t)|| dt .
All norms are spectral norms. Run:
    OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 nice -n 10 python3 check_D2.py
"""
import json
import os
import sys
import time

import numpy as np

rng = np.random.default_rng(20261221)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_D2_results.json")


def rand_orth(n):
    q, r = np.linalg.qr(rng.standard_normal((n, n)))
    return q * np.sign(np.diag(r))


def rand_A(n, invertible=True, lo=-6.0, hi=2.0):
    lam = rng.choice([-1.0, 1.0], n) * 10.0 ** rng.uniform(lo, hi, n)
    if not invertible:
        lam[: max(1, n // 4)] = 0.0
    U = rand_orth(n)
    return (U * lam) @ U.T, lam, U


P0_KINDS = ["gauss", "orth", "jordan", "rank1", "scale-swap", "scale-jordan"]


def rand_P0(kind, n, g, lam, U):
    if kind == "gauss":
        P = rng.standard_normal((n, n))
    elif kind == "orth":
        P = rand_orth(n)
    elif kind == "jordan":
        P = np.diag(np.ones(n - 1), 1)
    elif kind == "rank1":
        P = np.outer(rng.standard_normal(n), rng.standard_normal(n))
    else:
        order = np.argsort(np.abs(lam))
        Pm = np.zeros((n, n))
        if kind == "scale-swap":  # largest scale of A -> smallest, etc.
            Pm[order, order[::-1]] = 1.0
        else:  # "scale-jordan": nilpotent chain through the scales of A
            Pm[order[:-1], order[1:]] = 1.0
        P = U @ Pm @ U.T
    return g * P / np.linalg.norm(P, 2)


def spec_norms(Ms):
    return np.linalg.svd(Ms, compute_uv=False)[..., 0]


def mikhlin(A, P0, omegas):
    n = A.shape[0]
    I = np.eye(n)
    B = I - P0
    Ms = 1j * omegas[:, None, None] * A[None] + B[None]
    m = np.linalg.inv(Ms)
    Q = I[None] - m @ B[None]
    wm1 = -Q @ m
    w2m2 = 2.0 * Q @ Q @ m
    sup = [spec_norms(m).max(), spec_norms(wm1).max(), spec_norms(w2m2).max()]
    # finite-difference check of the identities, errors measured relative to the proven bounds 2/(1-g)^2, 8/(1-g)^3
    g = np.linalg.norm(P0, 2)
    err = 0.0
    f = lambda v: np.linalg.inv(1j * v * A + B)
    for w in [-1e4, -1.0, -1e-2, 1e-4, 1e-2, 1.0, 1e2, 1e4]:
        h = 1e-3 * abs(w)
        d1 = (f(w + h) - f(w - h)) / (2 * h)
        d2 = (f(w + h) - 2 * f(w) + f(w - h)) / h**2
        mw = f(w)
        Qw = I - mw @ B
        e1 = np.linalg.norm(w * d1 + Qw @ mw, 2) * (1 - g) ** 2 / 2
        e2 = np.linalg.norm(w * w * d2 - 2 * Qw @ Qw @ mw, 2) * (1 - g) ** 3 / 8
        err = max(err, e1, e2)
    return sup, err


class Kernel:
    """K(t) = V diag(k_lam(t)) V^{-1} A^{-1}, k_lam(t) = e^{-lam t} 1_{t>0} (Re lam>0), -e^{-lam t} 1_{t<0} (Re lam<0)."""

    def __init__(self, A, P0):
        n = A.shape[0]
        I = np.eye(n)
        Ainv = np.linalg.inv(A)
        lam, V = np.linalg.eig(Ainv @ (I - P0))
        self.lam, self.V = lam, V
        self.W = np.linalg.solve(V, Ainv)
        self.pos = lam.real > 0
        self.condV = np.linalg.cond(V)
        # sanity: Fourier transform of K equals m at a few frequencies
        B = I - P0
        rel = 0.0
        for w in [-3.7, -0.01, 0.0, 0.2, 55.0]:
            mk = (V * (1.0 / (1j * w + lam))) @ self.W
            mt = np.linalg.inv(1j * w * A + B)
            rel = max(rel, np.linalg.norm(mk - mt, 2) / np.linalg.norm(mt, 2))
        self.recon_err = rel
        self.rate = np.abs(lam.real).min()

    def __call__(self, t):
        t = np.asarray(t, float)
        sel = np.where(t[:, None] > 0, self.pos[None, :], ~self.pos[None, :])
        z = np.where(sel, -np.outer(t, self.lam), -800.0 + 0j)
        sign = np.where(t[:, None] > 0, 1.0, -1.0)
        E = sign * np.exp(z) * sel
        return np.einsum("ij,tj,jk->tik", self.V, E, self.W)


def kernel_stats(K, n_s=16, n_u=4000):
    tmax = 80.0 / K.rate
    tmin = 1e-3 / np.abs(K.lam).max()
    ts = np.geomspace(tmin, tmax, 3000)
    S = max((ts * spec_norms(K(ts))).max(), (ts * spec_norms(K(-ts))).max())
    Bsup = 0.0
    for s0 in np.geomspace(tmin, tmax / 10, n_s):
        for s in (s0, -s0):
            tot = 0.0
            U = np.log(tmax / (2 * s0))
            u = np.linspace(0.0, U, n_u)
            r = 2 * s0 * np.exp(u)
            for sig in (1.0, -1.0):
                t = sig * r
                f = spec_norms(K(t - s) - K(t)) * r
                tot += np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(u))
            Bsup = max(Bsup, tot)
    return S, Bsup


def main():
    quick = "--quick" in sys.argv
    t0 = time.time()
    omegas = np.concatenate([-np.geomspace(1e-9, 1e9, 300), [0.0], np.geomspace(1e-9, 1e9, 300)])
    res = {"part1": [], "part2": []}
    gammas = [0.5, 0.9, 0.99]
    ns = [2, 5, 12] if not quick else [3]
    # Part 1: Mikhlin bounds (A possibly singular)
    worst = {g: np.zeros(3) for g in gammas}
    maxerr = 0.0
    for g in gammas:
        for n in ns:
            for kind in P0_KINDS:
                for inv in (True, False):
                    for _ in range(3 if not quick else 1):
                        A, lam, U = rand_A(n, invertible=inv, lo=-8, hi=4)
                        P0 = rand_P0(kind, n, g, lam, U)
                        sup, err = mikhlin(A, P0, omegas)
                        normed = np.array(sup) * np.array([(1 - g), (1 - g) ** 2, (1 - g) ** 3])
                        worst[g] = np.maximum(worst[g], normed)
                        maxerr = max(maxerr, err)
        res["part1"].append({"gamma": g, "max ||m||(1-g)": worst[g][0], "max ||w m'||(1-g)^2": worst[g][1],
                             "max ||w^2 m''||(1-g)^3": worst[g][2]})
        print(f"[part1] gamma={g}: max ||m||(1-g)={worst[g][0]:.4f} (bound 1), "
              f"max ||w m'||(1-g)^2={worst[g][1]:.4f} (bound 2), max ||w^2 m''||(1-g)^3={worst[g][2]:.4f} (bound 8)", flush=True)
    print(f"[part1] max finite-difference error of the identities (relative to the bounds): {maxerr:.2e}", flush=True)
    res["fd_identity_max_rel_err"] = maxerr
    # Part 2: kernel quantities, A invertible, multi-scale
    n2 = 8 if not quick else 3
    for g in gammas:
        rows = []
        for kind in P0_KINDS + ["scalar"]:
            for _ in range(2 if not quick else 1):
                A, lam, U = rand_A(n2, invertible=True, lo=-4, hi=2)
                if kind == "scalar":
                    P0 = g * np.eye(n2)
                else:
                    P0 = rand_P0(kind, n2, g, lam, U)
                K = Kernel(A, P0)
                if K.condV > 1e10 or K.recon_err > 1e-6:
                    print(f"[part2] skip {kind}: cond(V)={K.condV:.1e}, recon={K.recon_err:.1e}", flush=True)
                    continue
                S, B = kernel_stats(K, n_s=40 if not quick else 6, n_u=4000 if not quick else 800)
                rows.append({"kind": kind, "S": S, "B": B, "condV": K.condV, "recon_err": K.recon_err,
                             "scale_ratio": float(np.abs(lam).max() / np.abs(lam).min())})
                print(f"[part2] gamma={g} {kind:12s} S={S:9.3f} B={B:9.3f}  S(1-g)={S*(1-g):.3f} B(1-g)={B*(1-g):.3f} "
                      f"B(1-g)^2={B*(1-g)**2:.4f}  cond(V)={K.condV:.1e} scales={rows[-1]['scale_ratio']:.1e}", flush=True)
        res["part2"].append({"gamma": g, "rows": rows})
    res["seconds"] = time.time() - t0
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1, default=float)
    print(f"done in {res['seconds']:.1f}s; wrote {OUT}")


if __name__ == "__main__":
    main()
