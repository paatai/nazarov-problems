"""Harder sanity check (evidence only): spiky systems of rotated normalized reproducing kernels
    psi_j = s * e^{i alpha_j} (1-|l_j|^2)^{1/2} / (1 - conj(l_j) z),   |l_j| close to 1, clustered arguments,
normalized to be real Bessel (s = 1/sqrt(lambda_max(Re Gram))). Here ||psi_j||_* = s (1-|l_j|^2)^{1/2} exactly
(sup |f(l)| over the H^infty ball is 1). The grid and truncation are larger so that |u| reaches large values.
Single-threaded; run: OMP_NUM_THREADS=1 python3 check_h3_kernels.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import numpy as np
from scipy.optimize import minimize

M = 8192
TH = 2 * np.pi * np.arange(M) / M
Z = np.exp(1j * TH)

def phi(r):
    return r * np.arctan(r) - 0.5 * np.log1p(r * r)

def gradPhi(u):
    r = np.abs(u)
    out = np.zeros_like(u)
    nz = r > 1e-300
    out[nz] = np.arctan(r[nz]) * u[nz] / r[nz]
    return out

def inner(u, v):
    return np.mean(u * np.conj(v))

def solve_truncated(g, N):
    # h = sum_{m=1}^N c_m zbar^m evaluated by FFT-free matrix product (N small enough)
    B = np.array([np.conj(Z) ** m for m in range(1, N + 1)])
    def fun(v):
        u = g + (v[:N] + 1j * v[N:]) @ B
        F = gradPhi(u)
        FZ = (B.conj() * F[None, :]).mean(axis=1)
        return np.mean(phi(np.abs(u))), np.concatenate([FZ.real, FZ.imag])
    res = minimize(fun, np.zeros(2 * N), jac=True, method="L-BFGS-B",
                   options={"maxiter": 20000, "ftol": 1e-15, "gtol": 1e-11})
    u = g + (res.x[:N] + 1j * res.x[N:]) @ B
    return u, res.fun

def run(seed, n=5, N=96, rad=(0.95, 0.985)):
    rng = np.random.default_rng(seed)
    lam = rng.uniform(*rad, size=n) * np.exp(1j * rng.uniform(0, 0.6, size=n))   # clustered arguments
    alpha = rng.uniform(0, 2 * np.pi, size=n)
    psis = np.array([np.exp(1j * alpha[j]) * np.sqrt(1 - abs(lam[j]) ** 2) / (1 - np.conj(lam[j]) * Z)
                     for j in range(n)])
    G = np.array([[inner(psis[k], psis[j]) for k in range(n)] for j in range(n)])
    s = 1 / np.sqrt(np.linalg.eigvalsh(G.real).max())
    psis = s * psis
    b = s * np.sqrt(1 - np.abs(lam) ** 2)
    a = rng.uniform(0.2, 1.0, size=n); a /= np.linalg.norm(a)
    best, vals = None, {}
    for eps in itertools.product([1, -1], repeat=n):
        eps = np.array(eps)
        u, val = solve_truncated((eps * a) @ psis, N)
        vals[tuple(eps)] = val
        if best is None or val > best[0]:
            best = (val, eps, u)
    val, eps, u = best
    F = gradPhi(u)
    neg = max(abs(np.mean(F * Z ** m)) for m in range(1, N + 1))
    rows = []
    for k in range(n):
        ck = eps[k] * inner(F, psis[k]).real
        e2 = eps.copy(); e2[k] = -e2[k]
        gp = (e2 * a) @ psis
        R = vals[tuple(e2)] - (inner(gp, F).real - np.mean(0.5 * np.log1p(np.abs(u) ** 2)))
        rows.append((a[k], b[k], ck, ck / (a[k] * b[k] ** 4), R / (a[k] ** 2 * b[k] ** 4), ck / (a[k] * b[k] ** 2)))
    print(f"seed {seed}: s={s:.3f} max|u|={np.abs(u).max():.2f} max|F|={np.abs(F).max():.4f} "
          f"max_m<=N|F^(-m)|={neg:.1e} int min(|u|,|u|^2)={np.mean(np.minimum(np.abs(u), np.abs(u)**2)):.3f}")
    for ak, bk, ck, r1, r2, r3 in rows:
        print(f"   a={ak:.3f} b={bk:.4f} eps*Re<F,psi>={ck:.5f} /(a b^4)={r1:.1f}  R/(a^2 b^4)={r2:.1f}  /(a b^2)={r3:.2f}")
    return min(r[3] for r in rows), min(r[4] for r in rows), min(r[2] for r in rows), min(r[5] for r in rows)

if __name__ == "__main__":
    out = [run(sd) for sd in range(4)]
    print("min eps Re<F,psi>/(a b^4) =", min(o[0] for o in out), " (proof: >= 1/K = 0.0129)")
    print("min R/(a^2 b^4)          =", min(o[1] for o in out), " (proof: >= 1/K_R = 0.0258)")
    print("min eps Re<F,psi>         =", min(o[2] for o in out), " (must be > 0)")
    print("min eps Re<F,psi>/(a b^2) =", min(o[3] for o in out), " (no claim; probes whether b^4 is sharp)")
