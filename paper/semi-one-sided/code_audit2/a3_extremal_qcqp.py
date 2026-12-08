"""Audit 2, script 3: extremal target coefficient versus the bounds of the paper (evidence only).

For a support set S = head positions + {N, ..., Mmax}, a set F of normalized measure >= 1/2, and rho in (0,1):
    M(rho) = max { |c_N| : h = sum_{k in S} c_k z^k, ||h||_2 <= 1, int_F |h|^2 <= rho^2 }.
This complex QCQP with two constraints has an exact S-lemma dual
    M(rho)^2 = min_{t in [0,1]} (t rho^2 + 1 - t) * e_N^* (t A + (1-t) I)^{-1} e_N,
A = Gram matrix of {z^k}_{k in S} in L^2(F). Polynomials are in H^2, so any M(rho) above a proved bound would refute it.
We compare M(rho) with: Lemma 6.1(i) [one scale], Lemma 5.2 with L=0 and Nazarov's Lemma 2.5 (G <= sqrt2 rho^{1/2}),
and Prop 7.2 with L=0 [q groups]. All bounds are far from sharp; this is only a sanity check.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(20261208)
GRID = 1 << 15
tgrid = (np.arange(GRID) + 0.5) / GRID


def gram(S, Fmask):
    # A_{ab} = int_F z^{S_a} conj(z^{S_b}) dm = hatchi_F(S_b - S_a)
    S = np.asarray(S)
    diffs = S[None, :] - S[:, None]
    chi = np.fft.fft(Fmask.astype(float)) / GRID  # chi[k] = int chi_F e^{-2 pi i k t}
    return chi[diffs % GRID]


def max_coef(S, target, Fmask, rho):
    A = gram(S, Fmask)
    A = 0.5 * (A + A.conj().T)
    lam, V = np.linalg.eigh(A)
    lam = np.clip(lam, 0.0, 1.0)
    idx = list(S).index(target)
    w = np.abs(V[idx, :]) ** 2

    def obj(t):
        return np.log(t * rho ** 2 + 1 - t) + np.log(np.sum(w / (t * lam + 1 - t)))

    res = minimize_scalar(obj, bounds=(0.0, 1.0 - 1e-15), method="bounded", options={"xatol": 1e-14})
    best = min(res.fun, obj(0.0))
    return float(np.exp(0.5 * best))


def F_arc():
    return np.abs(((tgrid + 0.5) % 1.0) - 0.5) < 0.25


def F_random():
    # union of 16 random arcs of total normalized measure 1/2
    pts = np.sort(rng.random(16))
    mask = np.zeros(GRID, bool)
    for p in pts:
        mask |= np.abs(((tgrid - p + 0.5) % 1.0) - 0.5) < 1 / 64
    return mask


def bound_euler_i(rho, d, eta):
    ell = np.log(1 / rho)
    return 2 * np.sqrt(3) * rho ** 0.5 * (np.e * (5.74 + 4 * ell / d) / eta) ** d


def bound_block(rho, s):
    G = min(1.0, np.sqrt(2) * rho ** 0.5)
    return (np.e / 2) ** s * np.exp(4 / (3 * np.e)) * (2 ** s * (1 + np.log(1 / G)) ** s * G) ** (1 / 3)


def bound_nazarov(rho, n):
    G = min(1.0, np.sqrt(2) * rho ** 0.5)
    return np.e ** n * (1 + np.log(1 / G)) ** n * G


def bound_iter(rho, n, q, eta):
    return 2 * rho ** 0.125 * (4900 * q ** 2 / eta) ** (3.05 * n)


worst = {"euler": 0, "block": 0, "nazarov": 0, "iter": 0}
print(" case                                   rho      M(rho)     ratio to: Euler(i)  block  Nazarov  iter")
for trial in range(24):
    d = int(rng.integers(1, 6))
    eta = float(rng.choice([0.25, 0.5, 0.75]))
    N = int(rng.integers(max(d, 8), 60))
    hi = int(np.floor((1 - eta) * N))
    if hi + 1 < d:
        continue
    head = sorted(rng.choice(hi + 1, size=d, replace=False).tolist())
    Mmax = N + 80
    S = head + list(range(N, Mmax + 1))
    Fmask = F_arc() if trial % 2 == 0 else F_random()
    for rho in (0.5, 1e-2, 1e-4, 1e-6):
        M = max_coef(S, N, Fmask, rho)
        r1 = M / bound_euler_i(rho, d, eta)
        r2 = M / bound_block(rho, d)
        r3 = M / bound_nazarov(rho, d)
        r4 = M / bound_iter(rho, d, 1, eta)
        worst["euler"] = max(worst["euler"], r1)
        worst["block"] = max(worst["block"], r2)
        worst["nazarov"] = max(worst["nazarov"], r3)
        worst["iter"] = max(worst["iter"], r4)
        if rho in (1e-2, 1e-6):
            print(f" d={d} eta={eta:4.2f} N={N:2d} head={str(head):18s} {rho:8.0e} {M:10.3e}  {r1:9.2e} {r2:8.2e} {r3:8.2e} {r4:8.2e}")
print("max ratios (must be < 1):", {k: f"{v:.3e}" for k, v in worst.items()})

# Lemma 2.4 / Lemma 4.2 sanity: for random h, G(h) <= sqrt2 rho^{1/2} and the two-constants bound on |z| = r
print("\nLemma 2.4 / 4.2 random tests")
bad = 0
for trial in range(400):
    deg = int(rng.integers(1, 40))
    c = rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)
    c /= np.linalg.norm(c) * (1 + rng.random())
    Fmask = F_arc() if trial % 2 == 0 else F_random()
    z = np.exp(2j * np.pi * tgrid)
    hv = np.polyval(c[::-1], z)
    nu = Fmask.mean()
    rho = max(np.sqrt(np.mean(np.abs(hv) ** 2 * Fmask)), 1e-300)
    rho = min(rho, 1.0)
    G = np.exp(np.mean(np.log(np.abs(hv) + 1e-300)))
    bad += G > np.sqrt(2) * rho ** 0.5 * (1 + 1e-9)
    r = float(rng.choice([0.3, 0.5, 0.9]))
    zr = r * np.exp(2j * np.pi * rng.random(64))
    hz = np.abs(np.polyval(c[::-1], zr)).max()
    bd = np.sqrt(2 * (1 + r) / (1 - r)) * rho ** (nu * (1 - r) / (1 + r))
    bad += hz > bd * (1 + 1e-9)
print("violations:", bad)
