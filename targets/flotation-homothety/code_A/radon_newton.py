"""Accurate smooth Radon bodies via Gauss-Newton on h(t) - c / rho(t + pi/2) = 0 (cosine series, x-axis symmetric),
and the tests of Lemmas 6-8 / Proposition 10 of constructor_A.md."""
import numpy as np
from fastbody import FB

KMAX = 96
KS = np.arange(0, KMAX + 1, 2)
M = 400
T = np.pi * (np.arange(M) + 0.5) / M  # theta in (0, pi)


def body(c):
    a = np.zeros(KMAX + 1); a[KS] = c
    return FB(a)


def resid(c):
    K = body(c)
    F = K.F(T)
    cc = np.exp(np.mean(np.log(F)))
    return F / cc - 1.0


def solve_radon(c0, fixed=(), iters=30, verbose=False):
    """Gauss-Newton (min-norm steps) for F/geomean(F) = 1; coefficients listed in `fixed` (indices into KS) are frozen."""
    c = np.array(c0, float)
    free = [i for i in range(len(KS)) if i not in fixed]
    for it in range(iters):
        r = resid(c)
        if verbose:
            print(it, np.max(np.abs(r)))
        if np.max(np.abs(r)) < 1e-14:
            break
        J = np.zeros((M, len(free)))
        for j, i in enumerate(free):
            e = np.zeros_like(c); e[i] = 1e-7
            J[:, j] = (resid(c + e) - resid(c - e)) / 2e-7
        step = np.linalg.lstsq(J, -r, rcond=1e-11)[0]
        c[free] += step
    return c


def report(c, label):
    K = body(c)
    th = np.linspace(0, np.pi, 3001)
    F = K.F(T); cc = np.exp(np.mean(np.log(F)))
    p = K.psi(T)
    x = K.x(T)
    nrm = np.stack([np.cos(p), np.sin(p)], -1)
    perp = np.sum(nrm * x, -1) / np.linalg.norm(x, axis=-1)
    kx, ky = K.kca(T), K.kca(p)
    P2 = K.Psi2(T); P2psi = K.Psi2(p % np.pi)
    print(f"[{label}] c={cc:.12f} min r={np.min(K.r(th)):.4f}  max|F/c-1|={np.max(np.abs(F / cc - 1)):.2e}")
    print(f"   conjugacy max|<n_y,x/|x|>| = {np.max(np.abs(perp)):.2e};  psi(psi(t)) - t - pi: "
          f"{np.max(np.abs(((K.psi(p) - T - np.pi) + np.pi) % (2 * np.pi) - np.pi)):.2e}")
    print(f"   centro-affine: max|k(x)k(x*)c^4 - 1| = {np.max(np.abs(kx * ky * cc ** 4 - 1)):.2e};  "
          f"max|k(x)/k(x*) - 1| = {np.max(np.abs(kx / ky - 1)):.3e}")
    print(f"   Psi2 vs -(1/6)|x|^3 kappa(y): {np.max(np.abs(P2 + np.linalg.norm(x, axis=-1) ** 3 / K.r(p) / 6)):.2e}")
    print(f"   solvability defect max|Psi2 - Psi2 o psi| = {np.max(np.abs(P2 - P2psi)):.4e}")
    return K, cc, P2 - P2psi


if __name__ == "__main__":
    for eps in [0.002, 0.01, 0.02]:
        c0 = np.zeros(len(KS)); c0[0] = 1.0; c0[3] = eps  # 1 + eps cos(6t)
        c = solve_radon(c0, fixed=(0, 3))
        K, cc, d = report(c, f"eps={eps}")
        pred = (32.0 / 3.0) * eps * np.cos(6 * T)
        print(f"   linear prediction (32/3) eps cos 6t: rel. error {np.max(np.abs(d - pred)) / np.max(np.abs(pred)):.3e}")
        np.savetxt(f"radon_eps{eps}.txt", c)
