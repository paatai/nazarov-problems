# Curated by Paata Ivanisvili
"""Numerical sanity checks (evidence only, never proof) for blind_reconstruction_A.md.

1. kernel Theta(j,k) of Lemma 5.1: decay like |j-k|^{-1-gamma}, and its sign change at 2*gamma-1 = beta(Q).
2. power weight w = |cot(t/2)|^beta: max_m ||P_m||^2 <= Q, growth of the unconditional constant.
3. the N x N Haar weight of C4(b): A_2 constant <= Q, lower bounds for K_N and for the alternating Haar multiplier.
4. the lacunary weight of C6: A_2 constant over sampled intervals, lower bound for the Hilbert transform.
5. the weight of C3(b): K_N >= (N+1)/2.
"""
import numpy as np
from mpmath import mp, mpf, gamma as G, pi as mpi, cos as mcos
from scipy.integrate import quad
from scipy.linalg import eigh

mp.dps = 40


def fourier_w(beta, N):
    """Fourier coefficients of |cot(t/2)|^beta (normalized measure), n = 0..N-1.

    h = ((1+z)/(1-z))^beta has Taylor coefficients c_n and Re h = cos(pi beta/2) w on the circle,
    so w^(0) = c_0/cos and w^(n) = c_n/(2 cos) for n >= 1.
    Recurrence from (1-z^2) h' = 2 beta h: (n+1) c_{n+1} = 2 beta c_n + (n-1) c_{n-1}.
    """
    b = mpf(beta)
    c = [mpf(1), 2 * b]
    for n in range(1, N):
        c.append((2 * b * c[n] + (n - 1) * c[n - 1]) / (n + 1))
    co = mcos(mpi * b / 2)
    return np.array([float(c[0] / co)] + [float(x / (2 * co)) for x in c[1:N]])


def toeplitz(v):
    n = len(v)
    idx = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    return v[idx]


def rel_max(A, B):
    """largest lambda with det(A - lambda B) = 0, i.e. the best constant in A <= lambda B"""
    return eigh(A, B, eigvals_only=True)[-1]


def theta(j, k, gam, rho):
    n = abs(j - k)
    g = lambda x: abs(x) ** (-gam) if abs(x) >= 0.5 else 2 ** gam / (1 - gam)
    out = 0.0
    pts = [0, 0.5, n - 0.5, n] if n > 1 else [0, 0.5, 1]
    for a, b in zip(pts[:-1], pts[1:]):
        out -= quad(lambda m: g(m) * g(n - m), a, b, epsabs=1e-13, epsrel=1e-12, limit=400)[0]
    tail = quad(lambda m: g(m) * g(n + m), 0, 0.5, epsabs=1e-13)[0]
    tail += quad(lambda m: g(m) * g(n + m), 0.5, np.inf, epsabs=1e-13, epsrel=1e-12, limit=800)[0]
    return out + 2 * rho * tail


print("1. Theta(j,k): exponent beta' = 2 gamma - 1 against beta")
beta = 0.5
rho = np.sin(np.pi * beta / 2)
for bp in (beta - 0.1, beta, beta + 0.1):
    gam = (1 + bp) / 2
    vals = [theta(0, n, gam, rho) for n in (4, 16, 64)]
    print(f"   beta'={bp:.2f}: Theta*n^beta' at n=4,16,64:", [f"{v * n ** bp:+.5f}" for v, n in zip(vals, (4, 16, 64))],
          " Theta*n^(1+gamma):", [f"{v * n ** (1 + gam):+.3f}" for v, n in zip(vals, (4, 16, 64))])

print("2./3. power weight and Haar weight")
for beta in (0.25, 0.5, 0.75):
    Q = 1 / np.cos(np.pi * beta / 2) ** 2
    prev = None
    for N in (8, 32, 128, 512):
        Gm = toeplitz(fourier_w(beta, N))
        Gi = np.linalg.inv(Gm)
        steps = range(1, N) if N <= 128 else range(16, N, 32)
        pm = max(rel_max(Gi[:m, :m], np.linalg.inv(Gm[:m, :m])) for m in steps)
        diag = np.max(np.diag(Gm) * np.diag(Gi))
        a2 = max(pm, diag)
        KN = np.linalg.eigvalsh(Gm)[-1] / Gm[0, 0]
        s = (-1.0) ** np.arange(N)
        T = np.sqrt(rel_max(Gm * np.outer(s, s), Gm))
        rate = "" if prev is None else f" local exponents K_N: {np.log(KN / prev[0]) / np.log(4):.3f}, T: {np.log(T / prev[1]) / np.log(4):.3f}"
        print(f"   beta={beta} N={N:4d}: A2={a2:.4f} <= Q={Q:.4f}; K_N>= {KN:.3f}, |T|>= {T:.3f}, (N/pi)^beta={(N / np.pi) ** beta:.3f};{rate}")
        prev = (KN, T)

print("4. lacunary weight on R (C6)")
rng = np.random.default_rng(1)
for beta, n in ((0.3, 6), (0.5, 6), (0.7, 6)):
    r = np.sin(np.pi * beta / 2)
    Gm = toeplitz(fourier_w(beta, n))
    Gi = np.linalg.inv(Gm)
    M = 200.0
    lam = np.array([(-1) ** k * M ** (k + 1) for k in range(n)])
    D = np.subtract.outer(lam, lam)
    worst = 0.0
    for L in np.exp(rng.uniform(np.log(M ** (-n - 2)), np.log(10.0), 6000)):
        S = np.sinc(D * L / (2 * np.pi))
        worst = max(worst, rel_max(Gi * S, np.linalg.inv(Gm * S)))
    s = (-1.0) ** np.arange(n)
    H = np.sqrt(rel_max(Gm * np.outer(s, s), Gm))
    print(f"   beta={beta} n={n}: max sampled A2 = {worst:.4f}, (1+rho)/(1-rho) = {(1 + r) / (1 - r):.4f}; |H| >= {H:.3f} >= n^beta/pi = {n ** beta / np.pi:.3f}")

print("5. C3(b): best constant for test functions D(t)a")
for N in (4, 16, 64):
    Gm = np.eye(N) + np.ones((N, N))
    print(f"   N={N}: {np.linalg.eigvalsh(Gm)[-1] / Gm[0, 0]:.3f} against (N+1)/2 = {(N + 1) / 2}")
