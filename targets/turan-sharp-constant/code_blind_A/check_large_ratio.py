# Curated by Paata Ivanisvili
"""Case 2 of Proposition 4 (contour very close to the real line, R up to 1e30): numerical check that
    Q = e^{Rh} int_{Im zeta = -h} e^{-u(zeta)} |k(zeta-z)|/|zeta-z| |d zeta| / rho^{n-1},   Im z = -1,
stays below C n log n (exponent n-1 and not n), uniformly in the frequencies.
u is evaluated by the closed form  u(z) = sum_j U((z-lam_j)/n) - (1/n) sum_j Im lam_j  (Remark 4).
Everything is done with logarithms; the integral uses a mesh that is geometrically graded towards every Re lam_j.
Nothing in the proof depends on this file.
"""
import numpy as np


def U_low(w):
    """U at points of the closed lower half-plane, stable for tiny |w|"""
    w = w.real + 1j * np.minimum(w.imag, -1e-300)
    s = np.sqrt(1 - w * w)
    return s.real + np.log(np.abs(w)) - np.log(np.abs(1 + s))


def logQ(lam, R, z):
    lam = np.asarray(lam, dtype=complex)
    n = len(lam)
    root = np.sqrt((R - 1) * (R + 1))
    h = n / root
    eps = n ** -2.0
    sm = np.arcsinh(4e4 / h)
    base = h * np.sinh(np.linspace(-sm, sm, 3001))
    x = np.unique(np.concatenate([base + c for c in np.unique(lam.real)] + [np.linspace(-2000, 2000, 40001) + z.real]))
    # zeta - lam_j is formed from x - Re lam_j, so clusters are resolved up to rounding of x
    logf = np.zeros_like(x)
    for l in lam:
        logf -= U_low(((x - l.real) - 1j * (h + l.imag)) / n) - l.imag / n
    w = (x - z.real) - 1j * (h + z.imag)
    ker = np.abs(np.sin(eps * w) / (eps * w)) / np.abs(w)
    with np.errstate(divide="ignore"):
        lg = logf + np.log(ker)
    m = lg.max()
    integral = np.trapezoid(np.exp(lg - m), x)
    return R * h + m + np.log(integral) - (n - 1) * np.log(R + root)


def main():
    rng = np.random.default_rng(11)
    print("max over frequencies and over z in {Im z = -1, Re z near the frequencies} of Q/(n log n)")
    print("last column: the same quantity for equal frequencies with rho^(n-2) in place of rho^(n-1) (it must blow up with R)")
    print("%3s %8s %12s %12s %12s %12s" % ("n", "R", "all equal", "real", "complex", "rho^(n-2)"))
    for n in [2, 3, 6, 12, 25]:
        for R in [4.0 * n, 1e3 * n, 1e6, 1e12, 1e30]:
            if R < 2.2 * n:
                continue
            q0 = logQ(np.zeros(n), R, -1j)
            qr, qc = -1e300, -1e300
            for _ in range(8):
                scale = 10 ** rng.uniform(np.log10(n / R) - 1, 1.5)
                lam = scale * rng.standard_normal(n)
                if rng.uniform() < 0.4:
                    lam = np.where(rng.uniform(size=n) < 0.7, 0.0, lam)  # partial confluence
                z = lam[rng.integers(n)] - 1j
                qr = max(qr, logQ(lam, R, z))
                lamc = lam + 1j * scale * rng.exponential(1.0, n) * (rng.uniform(size=n) < 0.6)
                qc = max(qc, logQ(lamc, R, z))
            f = n * np.log(n)
            lrho = np.log(2 * R)
            print("%3d %8.1e %12.4g %12.4g %12.4g %12.3g" % (n, R, np.exp(q0) / f, np.exp(qr) / f, np.exp(qc) / f,
                                                               np.exp(q0 + lrho) / f))


if __name__ == "__main__":
    main()
