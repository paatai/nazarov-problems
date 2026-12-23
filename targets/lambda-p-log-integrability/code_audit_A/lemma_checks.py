# Curated by Paata Ivanisvili
# Hostile audit A, target lambda-p-log-integrability.  Evidence only, never a proof.
#  (1) (star): mu{|P| <= 2t} <= 14 (2t/A)^{1/M} for sparse polynomials with a constant term, also with cancelling constant term.
#  (2) (P4): |J_0(u)| <= (2/(pi u))^{1/2} and |J_0(u)| <= exp(-min(u^2,1)/5); monotonicity of the Sonin function.
#  (3) Lemma B: P(|sum c_i e^{i phi_i}| <= r) (G/r)^{1/4} by numerical inversion (Hankel formula), random and structured weights.
#  (4) Lemma A on examples: e(t,w) for a two-scale polynomial against its torus model, and the decay in n, m.
#  (5) Theorem 3(a): exact integer weights, the inequality |G| <= sqrt(m) e^{-(m-1)} on |theta| <= theta_0 and the final bound.
#  (6) Theorem 3(b): cubes with repeated sums and negative d_i, s < 1 and s > 1; mean of log|f| is 0; second moment bound.
#  (7) Proposition 4: E b_k^2, and E log^s(1+1/|f|) for several coefficient vectors.
import itertools
import math

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import j0, j1

rng = np.random.default_rng(7)
TWO_PI = 2 * np.pi


def part1():
    print("(1) (star)")
    worst = 0.0
    n = 2 ** 17
    x = (np.arange(n) + 0.3) * TWO_PI / n
    for trial in range(60):
        M = int(rng.integers(1, 9))
        nu = rng.choice(np.arange(1, 60), size=M, replace=False)
        c = rng.normal(size=M) + 1j * rng.normal(size=M)
        P = np.exp(1j * np.outer(x, nu)) @ c
        A = np.linalg.norm(c)
        if trial % 3 == 0:
            w = 0
        elif trial % 3 == 1:
            w = -P[rng.integers(0, n)]
        else:
            w = rng.normal() * A
        P = np.sort(np.abs(P + w))
        for t in 10.0 ** np.arange(-4, 0.6, 0.2):
            lhs = np.searchsorted(P, 2 * t) / n
            rhs = 14 * (2 * t / A) ** (1 / M)
            worst = max(worst, lhs / rhs)
    # near-extremal: (1-e^{ix})^M, constant term included
    for M in range(1, 12):
        c = np.array([(-1) ** k * math.comb(M, k) for k in range(M + 1)], dtype=float)
        P = np.sort(np.abs(1 - np.exp(1j * x)) ** M)
        A = np.linalg.norm(c[1:])
        for t in 10.0 ** np.arange(-6, 0.6, 0.2):
            worst = max(worst, np.searchsorted(P, 2 * t) / n / (14 * (2 * t / A) ** (1 / M)))
    print(f"  largest lhs/rhs = {worst:.4f} (must be <= 1)")
    assert worst <= 1


def part2():
    u = np.concatenate([np.linspace(1e-9, 3, 300001), np.linspace(3, 5000, 3000001)])
    a = np.max(np.abs(j0(u)) - np.sqrt(2 / (np.pi * u)))
    b = np.max(np.abs(j0(u)) - np.exp(-np.minimum(u * u, 1) / 5))
    w = np.sqrt(u) * j0(u)
    wp = 0.5 * j0(u) / np.sqrt(u) - np.sqrt(u) * j1(u)
    E = w * w + wp * wp / (1 + 1 / (4 * u * u))
    print(f"(2) max(|J0|-sqrt(2/(pi u))) = {a:.2e}, max(|J0|-exp(-min(u^2,1)/5)) = {b:.2e}, "
          f"Sonin function: min increment {np.min(np.diff(E)):.2e}, last value {E[-1]:.8f}, 2/pi = {2 / np.pi:.8f}")
    assert a <= 1e-9 and b <= 1e-9 and np.min(np.diff(E)) > -1e-9


def small_ball(c, r, N=2000000):
    # Monte Carlo with importance: condition on all phases but one and integrate the last one exactly
    c = np.sort(np.asarray(c, float))[::-1]
    Z = np.zeros(N // max(1, len(c)), dtype=complex)
    for ci in c[1:]:
        Z += ci * np.exp(1j * rng.uniform(0, TWO_PI, len(Z)))
    rho = np.abs(Z)
    c0 = c[0]
    # P(|rho + c0 e^{i phi}| <= r) = (1/pi) arccos((rho^2+c0^2-r^2)/(2 rho c0))
    with np.errstate(divide="ignore", invalid="ignore"):
        q = (rho ** 2 + c0 ** 2 - r ** 2) / (2 * rho * c0)
    q = np.where(rho * c0 == 0, np.where(np.maximum(rho, c0) <= r, -1.0, 1.0), q)
    return np.mean(np.arccos(np.clip(q, -1, 1)) / np.pi)


def part3():
    print("(3) Lemma B: largest P(|Z|<=r) (G/r)^{1/4}")
    worst = (0, None)
    configs = {"one": [1.0], "two equal": [1, 1], "1, 1-1e-3": [1, 1 - 1e-3], "three equal": [1, 1, 1], "1,1,0.01": [1, 1, 0.01],
               "ten equal": [1] * 10, "100 equal": [1] * 100, "geometric 1/2": list(0.5 ** np.arange(12)), "geometric 1/10": list(0.1 ** np.arange(6)),
               "big+small": [1.0] + [0.1] * 100}
    for k in range(20):
        configs[f"random {k}"] = list(rng.exponential(size=int(rng.integers(2, 12))) ** 2)
    for name, c in configs.items():
        c = np.asarray(c, float)
        c = c / np.linalg.norm(c)
        m = max(small_ball(c, r) * r ** -0.25 for r in 10.0 ** np.arange(-6, 0.001, 0.5))
        if m > worst[0]:
            worst = (m, name)
        if not name.startswith("random"):
            print(f"  {name:16s} {m:.4f}")
    print(f"  overall largest {worst[0]:.4f} at '{worst[1]}'")
    assert worst[0] < 3


def part4():
    print("(4) Lemma A on examples: sup over t and w of e = |int chi_t(|h|) - int chi_t(|h~|)|")
    chi = lambda r, t: np.clip(2 - r / t, 0, 1)
    L = [1, 2, 5]
    F = [0, 1, 3]
    cases = []
    for _ in range(3):
        v = rng.normal(size=3) + 1j * rng.normal(size=3)
        g = rng.normal(size=3) + 1j * rng.normal(size=3)
        A = math.sqrt(np.sum(np.abs(v) ** 2) + np.sum(np.abs(g) ** 2))
        cases.append((v / A, g / A))
    # an extreme case: the block g has a double zero, v is small, and w cancels
    g = np.array([2, -3, 1], dtype=complex)
    v = 0.02 * np.array([1, -1, 1], dtype=complex)
    A = math.sqrt(np.sum(np.abs(v) ** 2) + np.sum(np.abs(g) ** 2))
    cases.append((v / A, g / A))
    ws = [0, 0.3, -0.5 + 0.2j, 1.2j]
    ts = 10.0 ** np.arange(-3, 1.01, 0.25)
    nt = 160
    y = (np.arange(nt) + 0.5) * TWO_PI / nt
    for (n, m) in [(1, 6), (10, 60), (40, 1000), (160, 20000)]:
        ng = 2 ** 19
        x = (np.arange(ng) + 0.21) * TWO_PI / ng
        worst = 0.0
        for (v, g) in cases:
            vx = np.exp(1j * np.outer(x, L)) @ v
            gx = np.exp(1j * np.outer((n * x) % TWO_PI, F)) @ g
            base = vx + np.exp(1j * ((m * x) % TWO_PI)) * gx
            V = np.exp(1j * np.outer(y, L)) @ v
            Gm = np.exp(1j * np.outer(y, F)) @ g
            T = V[:, None, None] + np.exp(1j * y)[None, :, None] * Gm[None, None, :]
            for w in ws:
                ah = np.abs(base + w)
                at = np.abs(T + w)
                for t in ts:
                    worst = max(worst, abs(np.mean(chi(ah, t)) - np.mean(chi(at, t))))
        print(f"  n={n:4d} m={m:6d}: sup e = {worst:.5f}")


def part5():
    print("(5) Theorem 3(a)")
    mp.mp.dps = 50
    worst1 = worst2 = 0.0
    for N in (2, 3, 6, 12, 25, 60):
        for m in sorted({2, 3, min(N, 5), min(N, 10), min(N, 20), N}):
            if m > N:
                continue
            for rep in range(3):
                J = sorted(rng.choice(np.arange(N), size=m, replace=False).tolist())
                c = [mp.mpf(1) / mp.fprod([mp.mpf(j - l) for l in J if l != j]) for j in J]
                nr = mp.sqrt(sum(x * x for x in c))
                c = [x / nr for x in c]
                th0 = mp.mpf(m - 1) / (mp.e ** 2 * (N - 1))
                for q in (0.25, 0.5, 0.75, 1.0):
                    G = abs(sum(cj * mp.expj(j * th0 * q) for cj, j in zip(c, J)))
                    worst1 = max(worst1, float(G / (mp.sqrt(m) * mp.e ** (-(m - 1)))))
                    # and log(1/|G|) >= (m-1)/2
                    worst2 = max(worst2, float((m - 1) / 2 / mp.log(1 / G)))
    print(f"  largest |G|/(sqrt(m) e^-(m-1)) on |theta|<=theta_0: {worst1:.4f};  largest ((m-1)/2)/log(1/|G|): {worst2:.4f}  (both must be <= 1)")
    assert worst1 <= 1 and worst2 <= 1
    # consequence: arithmetic of the exponent
    for p in (2.1, 3, 4, 10, 50):
        s = (p - 2) / 2
        assert 2 ** (2 * s / p) <= 2


def part6():
    print("(6) Theorem 3(b)")
    n = 2 ** 20
    x = (np.arange(n) + 0.37) * TWO_PI / n
    rows = [[1] * 6, [1, 2, 4, 8, 16, 32], [1, -1, 2, -2, 3, -3, 1, 1], [5] * 12, [1, 1, 2, 3, 5, 8, 13, 21, 34], [7, -7] * 5, [1], [3, 3]]
    for d in rows:
        k = len(d)
        S = np.zeros(n)
        for di in d:
            S += np.log(np.abs(2 * np.cos(((di * x) % (2 * TWO_PI)) / 2)))
        # exact ||f||_2^2 from the coefficients
        coef = {0: 1}
        for di in d:
            new = dict(coef)
            for h, r in coef.items():
                new[h + di] = new.get(h + di, 0) + r
            coef = new
        L = 0.5 * math.log(sum(r * r for r in coef.values()))
        Z = np.maximum(L - S, 0)
        assert L >= k / 2 * math.log(2) - 1e-12
        m1, m2 = np.mean(Z), np.mean(Z ** 2)
        txt = []
        for s in (0.1, 0.5, 0.9, 1.5, 3.0):
            lhs = np.mean(np.log1p(np.exp(np.minimum(L - S, 700))) ** s)
            zs = np.mean(Z ** s)
            assert zs >= L ** s / 8 and lhs >= zs
            txt.append(f"{zs / L ** s:.3f}")
        print(f"  d={d}: mean log|f| = {np.mean(S):+.4f}, L={L:.3f} >= {k / 2 * math.log(2):.3f}, int Z / L = {m1 / L:.3f} >= 1,"
              f" int Z^2 / L^2 = {m2 / L ** 2:.3f} <= 8, int Z^s / L^s for s=.1,.5,.9,1.5,3: {txt}")
        assert m1 >= L * (1 - 1e-3) and m2 <= 8 * L * L
    print(f"  constant 1+(pi^2/12)(2/log 2)^2 = {1 + math.pi ** 2 / 12 * (2 / math.log(2)) ** 2:.4f}")


def part7():
    print("(7) Proposition 4")
    for k in range(1, 6):
        Eb2 = (1 - 4.0 ** -k) + 4.0 ** -k * (1 + 2.0 ** k) ** 2
        assert abs(Eb2 - (2 + 2.0 ** (1 - k))) < 1e-12 and 2 < Eb2 <= 3
    N = 400000
    for name, a in {"e_1": [1.0], "e_5": [0, 0, 0, 0, 1.0], "10 equal": [1.0] * 10, "2^{-k}": list(0.5 ** np.arange(12)), "30 equal": [1.0] * 30}.items():
        a = np.asarray(a, float)
        a = a / np.linalg.norm(a)
        K = np.arange(1, len(a) + 1)
        c = (2 + 2.0 ** (1 - K)) ** -0.5
        f = np.zeros(N, dtype=complex)
        for k, ak, ck in zip(K, a, c):
            if ak == 0:
                continue
            b = 1 + 2.0 ** k * (rng.uniform(size=N) < 4.0 ** -k)
            f += ak * ck * b * np.exp(1j * rng.uniform(0, TWO_PI, N))
        L = np.log1p(1 / np.abs(f))
        print(f"  coefficients {name:9s}: E log^s(1+1/|f|), s = 1/2, 1, 3, 6: " + ", ".join(f"{np.mean(L ** s):.3f}" for s in (0.5, 1, 3, 6)))


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    part7()
    print("ALL ASSERTIONS HOLD")
