"""Non-rigorous sanity checks (floating point quadrature; evidence only).

1. Reproducing identities used in R2/R3:
     f(0) = 0:        f(z) = 2 int K_a(z,w) Re f(w) dA_a(w)
     Im f(0) = 0:     f(z) =   int (2 K_a(z,w) - 1) Re f(w) dA_a(w)
2. Column norm: int_D |1 - z s|^{-2-a} dA(z)/pi = 2F1(1+a/2, 1+a/2; 2; s^2).
3. Per-function forms of R1 and R5 on random polynomials p with p(0)=0, with C00 replaced by the
   function's own ratio kappa = ||p||_1/||Re p||_1 (this is exactly what the proofs use).
Run:  OMP_NUM_THREADS=2 nice -n 10 python3 sanity_checks.py > sanity_checks.out
"""
import numpy as np
from scipy.special import hyp2f1

rng = np.random.default_rng(20261209)


def disk_grid(nr=400, nt=800):
    x, w = np.polynomial.legendre.leggauss(nr)
    r = 0.5 * (x + 1)
    wr = 0.5 * w
    th = 2 * np.pi * np.arange(nt) / nt
    R, TH = np.meshgrid(r, th, indexing="ij")
    Z = R * np.exp(1j * TH)
    W = (wr * r)[:, None] * (2 * np.pi / nt) * np.ones((1, nt))   # dA weights
    return Z, W


Z, W = disk_grid()


def check_reproducing():
    print("== 1. reproducing identities ==")
    coef0 = np.array([0.0, 1.0, 0.3 - 0.7j, 0.0, 0.5 + 0.2j, -0.25j])     # f(0) = 0
    coefR = coef0.copy(); coefR[0] = 0.4                                 # Im f(0) = 0
    for a in [0.79, 1.14]:
        dAa = (a + 1) / np.pi * (1 - np.abs(Z) ** 2) ** a * W
        for z0 in [0.3 + 0.2j, -0.5j, 0.7]:
            K = (1 - z0 * np.conj(Z)) ** (-2 - a)
            f0 = np.polyval(coef0[::-1], Z); fR = np.polyval(coefR[::-1], Z)
            lhs0 = np.polyval(coef0[::-1], z0); lhsR = np.polyval(coefR[::-1], z0)
            rhs0 = 2 * np.sum(K * f0.real * dAa)
            rhsR = np.sum((2 * K - 1) * fR.real * dAa)
            print("  a=%.2f z0=%s  |f-2P(Re f)| = %.2e   |f-(2P-1)(Re f)| = %.2e" %
                  (a, z0, abs(lhs0 - rhs0), abs(lhsR - rhsR)))


def check_column_norm():
    print("== 2. column norm of K_a ==")
    for a in [0.79, 1.0, 1.14]:
        for s in [0.0, 0.5, 0.8]:
            num = np.sum(np.abs(1 - Z * s) ** (-2 - a) * W) / np.pi
            print("  a=%.2f s=%.1f  quadrature %.10f   2F1 %.10f" % (a, s, num, hyp2f1(1 + a / 2, 1 + a / 2, 2, s * s)))


def check_R1_R5(ntests=300):
    print("== 3. per-function R1 / R5 (random polynomials, p(0)=0) ==")
    eps_list = np.deg2rad([20, 45, 70, 80, 85, 90, 100, 120, 150, 170])
    worst = {"R1a": np.inf, "R1b": np.inf, "R5": np.inf}
    kmax = 0.0
    for t in range(ntests):
        n = rng.integers(1, 9)
        c = (rng.standard_normal(n) + 1j * rng.standard_normal(n)) * rng.uniform(0.2, 3.0, n) ** rng.uniform(0, 2, n)
        P = sum(c[k] * Z ** (k + 1) for k in range(n))
        absP = np.abs(P)
        L1 = np.sum(absP * W)
        kappa = L1 / np.sum(np.abs(P.real) * W)
        kmax = max(kmax, kappa)
        arg = np.angle(P)
        for e in eps_list:
            cc = np.cos(e)
            mu = np.sum(absP * (np.abs(arg) < e) * W) / L1
            if e <= np.pi / 2 + 1e-12:
                b = (1 - (2 * kappa - 1) * cc) / (2 * kappa * (1 - cc))
                worst["R1a"] = min(worst["R1a"], mu - b)
            if e >= np.pi / 2 - 1e-12:
                b = max(1 / (2 * kappa), abs(cc) / (1 + abs(cc)))
                worst["R1b"] = min(worst["R1b"], mu - b)
            mu2 = np.sum(absP * (np.abs(np.cos(arg)) > cc) * W) / L1
            b5 = (1 / kappa - cc) / (1 - cc)
            worst["R5"] = min(worst["R5"], mu2 - b5)
    print("  min over tests of (measured ratio - per-function bound):", {k: round(v, 6) for k, v in worst.items()})
    print("  (nonnegative up to quadrature error ~1e-3 means consistent)")
    print("  largest kappa = ||p||_1/||Re p||_1 seen: %.4f   (R2: C00 < 5.0543)" % kmax)


if __name__ == "__main__":
    check_reproducing()
    check_column_norm()
    check_R1_R5()
