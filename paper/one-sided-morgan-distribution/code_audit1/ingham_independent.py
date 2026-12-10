"""Independent check of Proposition 7.3 (Ingham's inequality with the cosine weight).

Claim: for 0 = s_0 < s_1 < ... < s_n with gaps >= L, an interval J with L|J| > 1 and q = sum_{j>=0} c_j e^{-2 pi i s_j xi},
c_0 = 1:   int_J |q|^2 >= (1/L) cot(pi/(2 L |J|)) * sum_j |c_j|^2,
i.e. the smallest eigenvalue of the Gram matrix G_jk = int_J e^{-2 pi i (s_j - s_k) xi} d xi is at least the bound.
Tests: lattices s_j = jL (n up to 80), random gap sequences, and gap sequences optimized (L-BFGS-B, gaps >= L)
to minimize lambda_min / bound.  Also: the partial-fraction identity, the kernel K(s) of the proof, and, for
L|J| < 1, the exact minimum of int_J |q|^2 over c (c_0 = 1), which must tend to 0 (Runge).
"""
import numpy as np
import mpmath as mp
from scipy import optimize, integrate

PI = np.pi
rng = np.random.default_rng(20261210)


def gram(s, ell):
    d = s[:, None] - s[None, :]
    return ell * np.sinc(d * ell)      # int_{-ell/2}^{ell/2} e^{-2 pi i d u} du = ell sinc(d ell), np.sinc(x) = sin(pi x)/(pi x)


def lam_min(s, ell):
    return np.linalg.eigvalsh(gram(s, ell))[0]


def bound(L, ell):
    return (1 / L) / np.tan(PI / (2 * L * ell))


def adversarial(L, ell, n, starts=6):
    best = np.inf
    for _ in range(starts):
        g0 = L * (1 + rng.exponential(0.2, size=n))
        fun = lambda g: lam_min(np.concatenate([[0.0], np.cumsum(g)]), ell) / bound(L, ell)
        res = optimize.minimize(fun, g0, method="L-BFGS-B", bounds=[(L, 6 * L)] * n)
        best = min(best, res.fun)
    return best


def main():
    print("1. identity sum_{m>=1} 1/(4 m^2 a^2 - 1) = 1/2 - (pi/(4a)) cot(pi/(2a))")
    for a in [1.01, 1.5, 3.0, 10.0]:
        m = np.arange(1, 2_000_001)
        lhs = np.sum(1 / (4 * m * m * a * a - 1)) + 1 / (4 * a * a * 2_000_000)   # tail ~ 1/(4 a^2 M)
        rhs = 0.5 - PI / (4 * a) / np.tan(PI / (2 * a))
        print(f"   a={a:5.2f}: lhs={lhs:.12f} rhs={rhs:.12f}")
    print("2. kernel K(s) = int_{-l/2}^{l/2} cos(pi u/l) e^{-2 pi i s u} du = 2 l cos(pi s l)/(pi (1 - 4 s^2 l^2))")
    ell = 1.7
    for s in [0.0, 0.2, 0.9, 2.3]:
        num = integrate.quad(lambda u: np.cos(PI * u / ell) * np.cos(2 * PI * s * u), -ell / 2, ell / 2)[0]
        print(f"   s={s}: quadrature {num:.12f}, formula {2 * ell * np.cos(PI * s * ell) / (PI * (1 - 4 * s * s * ell * ell)):.12f}")
    print("3. lambda_min / bound (must be >= 1), L = 1")
    worst = np.inf
    for a in [1.01, 1.05, 1.2, 1.5, 2.0, 4.0]:
        L, ell = 1.0, a
        lat = min(lam_min(np.arange(n + 1) * L, ell) for n in [1, 2, 5, 10, 20, 40, 80]) / bound(L, ell)
        rnd = np.inf
        for _ in range(300):
            n = int(rng.integers(1, 30))
            s = np.concatenate([[0.0], np.cumsum(L * (1 + rng.exponential(0.5, size=n) * (rng.random(n) < 0.6)))])
            rnd = min(rnd, lam_min(s, ell) / bound(L, ell))
        adv = min(adversarial(L, ell, n) for n in [1, 2, 3, 5, 8, 12])
        worst = min(worst, lat, rnd, adv)
        print(f"   L|J|={a:4.2f}: bound={bound(L, ell):.5f}; lattice min ratio={lat:.4f}; random (300) min ratio={rnd:.4f}; "
              f"optimized min ratio={adv:.4f}")
    print(f"   worst ratio over all tests: {worst:.4f}")
    print("4. scaling: lambda_min(L, l) = lambda_min(1, L l)/L  (checked on random sets)")
    s = np.concatenate([[0.0], np.cumsum(1 + rng.random(7))])
    print(f"   {2.5 * lam_min(2.5 * s, 1.3 / 2.5):.12f} = {lam_min(s, 1.3):.12f}")
    print("5. below the threshold: exact min over c (c_0 = 1) of int_J |q|^2 for s_j = jL, L = 1 (60-digit arithmetic)")
    mp.mp.dps = 60
    for a in [0.5, 0.8, 0.95]:
        vals = []
        for n in [4, 8, 16, 24, 48]:
            M = mp.matrix(n + 1, n + 1)
            for j in range(n + 1):
                for k in range(n + 1):
                    d = j - k
                    M[j, k] = mp.mpf(a) if d == 0 else mp.sin(mp.pi * d * a) / (mp.pi * d)
            vals.append(1 / (M ** -1)[0, 0])
        print(f"   L|J|={a}: n=4,8,16,24,48: " + ", ".join(mp.nstr(v, 3) for v in vals))


if __name__ == "__main__":
    main()
