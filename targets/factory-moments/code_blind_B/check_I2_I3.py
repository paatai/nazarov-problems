"""I2 and I3, evidence only.

I2: e(f;x0;sigma) <= C [P(N>n) + sigma^2 E(N;N<=n)] for all n; the proof gives
    e <= (5/2) min_n [P(N>n) + (sigma^2/8) E(N;N<=n)]  (and even (5/2)-ish times E[1-exp(-N sigma^2/8)]).
I3: sum_j 2^{j alpha} e(f;x0;2^{-j/2}) <= C_alpha E N^alpha,
    C_alpha = (5/2) [2^alpha/(2^alpha-1) + 1/(8(1-2^{alpha-1}))].
"""
import numpy as np
from factories import random_factory, x_shift
from elog import e_from_F

rng = np.random.default_rng(7)


def main():
    worst_rhs, worst_T2 = 0.0, 0.0
    ncases = 0
    rows_I3 = []
    for trial in range(60):
        fac, name = random_factory(rng)
        x0 = rng.uniform(0.05, 0.95)
        P, tail = fac.joint_law(x0)
        if tail > 1e-12:
            continue
        f0 = fac.f(x0)[0]
        F = lambda v: fac.f(x_shift(x0, v)) - f0
        pN = P.sum(axis=(1, 2))
        K = len(pN) - 1
        ks = np.arange(K + 1)
        tailN = np.clip(1 - np.cumsum(pN), 0, None) + tail
        ENle = np.cumsum(ks * pN)
        for sigma in [3.0, 1.0, 0.5, 0.2, 0.1, 0.03, 0.01]:
            e = e_from_F(F, sigma)
            rhs = float((tailN + sigma**2 / 8 * ENle).min())
            T2 = float((pN * (1 - np.exp(-ks * sigma**2 / 8))).sum()) + tail
            ncases += 1
            if rhs > 1e-14:
                worst_rhs = max(worst_rhs, e / rhs)
            if T2 > 1e-14:
                worst_T2 = max(worst_T2, e / T2)
        # I3 at alpha in {0.3, 0.6, 0.9}
        fp0 = fac.fprime(x0)[0] * x0 * (1 - x0)  # F'(0)
        vv = np.concatenate([-np.geomspace(1e4, 1e-3, 3000), np.geomspace(1e-3, 1e4, 3000)])
        cF = float(np.max(np.abs(F(vv) - fp0 * vv) / vv**2))  # e(sigma) <= cF sigma^2
        J = 26
        ej = np.array([e_from_F(F, 2.0 ** (-j / 2)) for j in range(J + 1)])
        for alpha in [0.3, 0.6, 0.9]:
            s = float((2.0 ** (alpha * np.arange(J + 1)) * ej).sum())
            tail_bd = cF * sum(2.0 ** (j * (alpha - 1)) for j in range(J + 1, 4000))
            ENa = float((ks**alpha * pN).sum())  # truncated (tail < 1e-12): an underestimate, so the check is conservative
            Ca = 2.5 * (2**alpha / (2**alpha - 1) + 1 / (8 * (1 - 2 ** (alpha - 1))))
            rows_I3.append((name, x0, alpha, s, s + tail_bd, Ca * ENa))
    print(f"I2: {ncases} (factory, x0, sigma) cases")
    print(f"  max e / min_n[P(N>n) + (sigma^2/8)E(N;N<=n)] = {worst_rhs:.4f}   (proof: <= 2.5)")
    print(f"  max e / E[1 - exp(-N sigma^2/8)]             = {worst_T2:.4f}")
    print("I3: sum_j 2^{j alpha} e_j  (direct j<=26, + rigorous tail bound)  vs  C_alpha E N^alpha")
    worst = max(r[4] / r[5] for r in rows_I3 if r[5] > 0)
    for r in rows_I3[:12]:
        print(f"  {r[0]:28s} x0={r[1]:.3f} alpha={r[2]:.1f}: sum={r[3]:.4f} (<= {r[4]:.4f})  bound={r[5]:.4f}")
    print(f"  ... {len(rows_I3)} rows; max (sum incl. tail bound)/(C_alpha E N^alpha) = {worst:.4f}")


if __name__ == "__main__":
    main()
