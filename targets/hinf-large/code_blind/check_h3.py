"""Numerical sanity check (evidence only) of the H3 construction in blind_reconstruction.md.

For a random finite real-Bessel system psi_1..psi_n of analytic trigonometric polynomials:
  * for every sign vertex x = (eps_j a_j) solve the truncated problem
        Psi_N(x) = min_{h in span{zbar,...,zbar^N}} int Phi(g_x + h) dm,   Phi(w) = phi(|w|),
        phi(r) = r arctan r - (1/2) log(1+r^2),
  * take the maximizing vertex, F = grad Phi(u) (|F| < pi/2), check F^(-m) = 0 for 1 <= m <= N,
  * report eps_k Re<F, psi_k> / (a_k b_k^4) and the Bang gap R_k / (a_k^2 b_k^4), where b_k is replaced by an
    UPPER bound for ||psi_k||_* (min over h in z*span{1..z^{L-1}} of ||conj(psi_k) - h||_1), which makes the test stricter.
The proof gives eps_k Re<F,psi_k> >= a_k b_k^4 / K with K ~ 77.47, and R_k >= a_k^2 b_k^4 / K_R with K_R = K/2.
Single-threaded; run: OMP_NUM_THREADS=1 python3 check_h3.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import numpy as np
from scipy.optimize import minimize

M = 2048                      # grid points on the circle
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

def phistar_of_F_from_u(u):
    # Phi*(grad Phi(u)) = -log cos(arctan|u|) = (1/2) log(1+|u|^2)
    return 0.5 * np.log1p(np.abs(u) ** 2)

def inner(u, v):
    return np.mean(u * np.conj(v))

def solve_truncated(g, N):
    """min over h = sum_{m=1}^N c_m zbar^m of mean Phi(g+h); returns u, value."""
    B = np.array([np.conj(Z) ** m for m in range(1, N + 1)])  # N x M

    def unpack(v):
        c = v[:N] + 1j * v[N:]
        return g + c @ B

    def fun(v):
        u = unpack(v)
        F = gradPhi(u)
        val = np.mean(phi(np.abs(u)))
        # d/d alpha_m = mean Re(F conj(zbar^m)) = mean Re(F z^m), d/d beta_m = mean Im(F z^m)
        FZ = (B.conj() * F[None, :]).mean(axis=1)  # mean F * z^m
        grad = np.concatenate([FZ.real, FZ.imag])
        return val, grad

    v0 = np.zeros(2 * N)
    res = minimize(fun, v0, jac=True, method="L-BFGS-B",
                   options={"maxiter": 5000, "ftol": 1e-15, "gtol": 1e-12})
    u = unpack(res.x)
    return u, res.fun

def dual_norm_upper(psi, L=40):
    """Upper bound for ||psi||_* = dist_{L^1}(conj psi, H^1_0): minimize a smoothed L^1 norm over
    h in span{z,...,z^L}, then evaluate the exact L^1 norm (grid) at the minimizer."""
    B = np.array([Z ** m for m in range(1, L + 1)])
    target = np.conj(psi)
    best = np.mean(np.abs(target))
    for eps in [1e-2, 1e-3, 1e-4]:
        def fun(v):
            h = (v[:L] + 1j * v[L:]) @ B
            d = target - h
            s = np.sqrt(np.abs(d) ** 2 + eps ** 2)
            val = np.mean(s)
            w = d / s
            gc = -(B.conj() * w[None, :]).mean(axis=1)  # derivative wrt conj coefficient pieces
            grad = np.concatenate([gc.real, gc.imag])
            return val, grad
        res = minimize(fun, np.zeros(2 * L), jac=True, method="L-BFGS-B",
                       options={"maxiter": 3000})
        h = (res.x[:L] + 1j * res.x[L:]) @ B
        best = min(best, np.mean(np.abs(target - h)))
    return best

def run(seed, n=4, deg=6, N=24, a=None, verbose=True):
    rng = np.random.default_rng(seed)
    psis = []
    for _ in range(n):
        c = (rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)) * rng.uniform(0.2, 1.0)
        psis.append(sum(c[k] * Z ** k for k in range(deg + 1)))
    psis = np.array(psis)
    G = np.array([[inner(psis[k], psis[j]) for k in range(n)] for j in range(n)])
    lam = np.linalg.eigvalsh(G.real).max()          # real Bessel constant (real coefficients)
    psis = psis / np.sqrt(lam)
    if a is None:
        a = rng.uniform(0.2, 1.0, size=n)
        a = a / np.linalg.norm(a)
    b_up = np.array([dual_norm_upper(p) for p in psis])
    best = None
    vals = {}
    for eps in itertools.product([1, -1], repeat=n):
        eps = np.array(eps)
        g = (eps * a) @ psis
        u, val = solve_truncated(g, N)
        vals[tuple(eps)] = (val, u)
        if best is None or val > best[0]:
            best = (val, eps, u)
    val, eps, u = best
    F = gradPhi(u)
    negcoef = max(abs(np.mean(F * Z ** m)) for m in range(1, N + 1))
    out = []
    for k in range(n):
        ck = eps[k] * inner(F, psis[k]).real
        epsp = eps.copy(); epsp[k] = -epsp[k]
        valp, _ = vals[tuple(epsp)]
        gp = (epsp * a) @ psis
        Dgp = inner(gp, F).real - np.mean(phistar_of_F_from_u(u))
        R = valp - Dgp
        out.append((k, a[k], b_up[k], ck, ck / (a[k] * b_up[k] ** 4), R, R / (a[k] ** 2 * b_up[k] ** 4)))
    if verbose:
        print(f"seed {seed}: n={n} N={N} max|F|={np.abs(F).max():.4f} (pi/2={np.pi/2:.4f}) "
              f"max_m<=N |F^(-m)|={negcoef:.2e}")
        for k, ak, bk, ck, ratio, R, Rr in out:
            print(f"   k={k} a={ak:.3f} b_up={bk:.3f}  eps*Re<F,psi>={ck:.4f}  ratio/(a b^4)={ratio:.2f}"
                  f"  R={R:.5f} R/(a^2 b^4)={Rr:.2f}")
    return out, negcoef

if __name__ == "__main__":
    K = 77.47
    worst = np.inf
    worstR = np.inf
    for seed in range(6):
        out, neg = run(seed)
        worst = min(worst, min(o[4] for o in out))
        worstR = min(worstR, min(o[6] for o in out))
    print(f"min over runs of eps Re<F,psi>/(a b_up^4) = {worst:.3f}   (proof: >= 1/K = {1/K:.4f})")
    print(f"min over runs of R/(a^2 b_up^4)          = {worstR:.3f}   (proof: >= 2/K = {2/K:.4f})")
