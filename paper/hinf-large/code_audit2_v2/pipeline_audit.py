"""Discrete end-to-end spot check of the mechanism of Theorem 1.9 (paper audit 2, version 2). Evidence only.

Grid of N points on T, normalized counting measure; "analytic" = DFT frequencies 0..N/2-1, "anti-analytic" = -N/2..-1.
For amplitudes a_j/sqrt6 and the functional Phi of Section 3 (phi' = arctan), maximize Psi_lambda(f_eps) over signs,
take F_lambda = P_+ grad Phi(g) and report
  * min_j eps_j Re<F_lambda, psi_j> / (a_j b_j^2 / (2 sqrt6))   (Theorem 1.9 predicts >= 1 in the continuum),
  * ||g||^2 / (3 ||f||^2)                                         (Corollary 9.11 predicts <= 1),
  * the identity of Lemma 9.4(b): (||W||^2 + (int W)^2) / (2 ||P_+(f conj G)||^2)  (= 1 up to aliasing),
  * the ratio of int v^2 to its bound 2 (pi/2)^2 ||f||^2.
b_j is a lower bound for the dual norm: exact (Schwarz-Pick) for span{1, z}; otherwise the best of a few test functions.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import numpy as np
from scipy.optimize import minimize

N = 256
H = np.arange(N // 2)            # analytic frequencies
K = np.arange(N // 2, N)         # anti-analytic frequencies (-N/2..-1)
zeta = np.exp(2j * np.pi * np.arange(N) / N)


def coef(u):
    return np.fft.fft(u) / N


def from_coef(c):
    return np.fft.ifft(c) * N


def phi(r):
    return r * np.arctan(r) - 0.5 * np.log1p(r * r)


def gradPhi(z):
    r = np.abs(z)
    out = np.zeros_like(z)
    nz = r > 0
    out[nz] = np.arctan(r[nz]) * z[nz] / r[nz]
    return out


def partial_min(f, lam, x0=None):
    def unpack(x):
        c = np.zeros(N, complex)
        c[K] = x[: len(K)] + 1j * x[len(K):]
        return from_coef(c)

    def J(x):
        k = unpack(x)
        g = f + k
        val = np.mean(phi(np.abs(g))) + 0.5 * lam * np.mean(np.abs(k) ** 2)
        gr = coef(gradPhi(g) + lam * k)[K]
        return val, np.concatenate([gr.real, gr.imag])

    x0 = np.zeros(2 * len(K)) if x0 is None else x0
    res = minimize(J, x0, jac=True, method="L-BFGS-B", options=dict(maxiter=20000, maxcor=50, gtol=1e-13, ftol=1e-16))
    k = unpack(res.x)
    return res.fun, k, res.x


def dual_lower(psi):
    c = coef(psi)
    if np.max(np.abs(c[2:])) < 1e-13 and abs(c[0].imag) < 1e-13 and abs(c[1].imag) < 1e-13:
        u, v = abs(c[0].real), abs(c[1].real)
        xs = np.linspace(0, 1, 200001)
        return np.max(xs * u + (1 - xs ** 2) * v)          # Schwarz-Pick: exact dual norm on span{1, z}
    best = abs(c[0])
    for n in range(1, 12):
        best = max(best, abs(c[n]))                         # tau = z^n
    nrm = np.sqrt(np.mean(np.abs(psi) ** 2))
    return best if best > 0 else nrm


def run(psis, a, lam, label):
    n = len(psis)
    rho = 1 / np.sqrt(6)
    ah = a / np.sqrt(6)
    best = None
    x0 = None
    for tail in itertools.product([1, -1], repeat=n - 1):
        eps = np.array((1,) + tail)
        f = sum(e * aj * p for e, aj, p in zip(eps, ah, psis))
        val, k, x0 = partial_min(f, lam, None)
        if best is None or val > best[0]:
            best = (val, eps, f, k)
    val, eps, f, k = best
    g = f + k
    G = gradPhi(g)
    F = from_coef(np.where(np.isin(np.arange(N), H), coef(G), 0))
    b = np.array([dual_lower(p) for p in psis])
    ip = np.array([np.mean(F * np.conj(p)) for p in psis])
    ratio = np.min(eps * ip.real / (a * b ** 2 / (2 * np.sqrt(6))))
    f2 = np.mean(np.abs(f) ** 2)
    g2 = np.mean(np.abs(g) ** 2)
    v = np.abs(g) * np.arctan(np.abs(g))
    W = v + lam * np.abs(k) ** 2
    lhs = np.mean(W ** 2) + np.mean(W) ** 2
    cfG = coef(f * np.conj(G))
    rhs = 2 * np.sum(np.abs(cfG[H]) ** 2)
    antinorm = np.sqrt(np.sum(np.abs(coef(G)[K]) ** 2))
    print(f"{label:34s} lam={lam:.0e}: min ratio Thm1.9 = {ratio:7.3f}; ||g||^2/(3||f||^2) = {g2/(3*f2):.3f}; "
          f"Lemma9.4(b) identity lhs/rhs = {lhs/rhs:.4f}; int v^2/bound = {np.mean(v**2)/(2*(np.pi/2)**2*f2):.3f}; "
          f"||P_-G|| = {antinorm:.1e}; max|G| = {np.max(np.abs(G)):.3f}")
    return ratio


if __name__ == "__main__":
    rng = np.random.default_rng(20261208)
    for n in [4, 6]:
        al = np.pi * np.arange(1, n + 1) / n
        psis = [np.sqrt(2 / n) * (np.cos(t) + zeta * np.sin(t)) for t in al]
        a = np.full(n, n ** -0.5)
        for lam in [1e-2, 1e-3]:
            run(psis, a, lam, f"Prop1.10 system n={n}")
    for seed in range(2):
        n = 5
        raw = []
        for j in range(n):
            c = np.zeros(N, complex)
            c[:8] = rng.normal(size=8) + 1j * rng.normal(size=8)
            raw.append(from_coef(c))
        Gm = np.array([[np.real(np.mean(p * np.conj(q))) for q in raw] for p in raw])
        s = np.sqrt(np.max(np.linalg.eigvalsh(Gm)))
        psis = [p / s for p in raw]                          # (B_R) with constant 1
        a = rng.uniform(0.2, 1, n)
        a /= np.linalg.norm(a)
        run(psis, a, 1e-3, f"random degree-7 system seed {seed}")
    # Szego kernels near the boundary (large minimizers)
    n = 4
    ws = 0.95 * np.exp(2j * np.pi * np.arange(n) / n)
    raw = [np.sqrt(1 - abs(w) ** 2) / (1 - np.conj(w) * zeta) for w in ws]
    Gm = np.array([[np.real(np.mean(p * np.conj(q))) for q in raw] for p in raw])
    s = max(1.0, np.sqrt(np.max(np.linalg.eigvalsh(Gm))))
    psis = [p / s for p in raw]
    run(psis, np.full(n, 0.5), 1e-3, "Szego kernels r=0.95")
