"""
AB3 probe (numerical evidence only). Nazarov's normalization fhat(l) = int f e^{-2 pi i l x} dx.
Compares gamma^2 = ||P_E P_Sigma||^2 for E, Sigma unions of two intervals with the value
lambda_0(c), c = (pi/2)|E||Sigma|, for single intervals of the same lengths.
Also evaluates Nazarov's w = inf_{0<alpha<1} (2/alpha) log(16e/(pi(1-alpha))).
"""
import numpy as np
from scipy.optimize import minimize_scalar


def gl(n, lo, hi):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (hi - lo) * x + 0.5 * (hi + lo), 0.5 * (hi - lo) * w


def kernel_hat_indicator(u, pieces):
    """int_Sigma e^{2 pi i l u} dl for Sigma = union of [p, q]; returns complex array."""
    out = np.zeros_like(u, dtype=complex)
    small = np.abs(u) < 1e-14
    us = np.where(small, 1.0, u)
    for p, q in pieces:
        val = (np.exp(2j * np.pi * q * us) - np.exp(2j * np.pi * p * us)) / (2j * np.pi * us)
        out += np.where(small, q - p, val)
    return out


def gamma2(Epieces, Spieces, n=80):
    xs, ws = [], []
    for p, q in Epieces:
        x, w = gl(n, p, q)
        xs.append(x)
        ws.append(w)
    x, w = np.concatenate(xs), np.concatenate(ws)
    K = kernel_hat_indicator(x[:, None] - x[None, :], Spieces)
    A = np.sqrt(w)[:, None] * K * np.sqrt(w)[None, :]
    A = 0.5 * (A + A.conj().T)
    return np.linalg.eigvalsh(A).max()


def length(pieces):
    return sum(q - p for p, q in pieces)


if __name__ == "__main__":
    f = lambda a: (2 / a) * np.log(16 * np.e / (np.pi * (1 - a)))
    r = minimize_scalar(f, bounds=(1e-6, 1 - 1e-9), method="bounded", options={"xatol": 1e-12})
    print("Nazarov w = %.6f at alpha = %.6f ; w/pi = %.4f" % (r.fun, r.x, r.fun / np.pi))
    print()
    print("ell = |E| = |Sigma|; two-piece sets: two intervals of length ell/2 with gap g")
    print("columns: E=Sigma two equal pieces | E two pieces, Sigma interval | E two equal pieces, Sigma pieces 0.3ell,0.7ell")
    print("%5s %6s | %12s | %12s %12s %12s | %s" % ("ell", "gap", "1-lam0(int)", "E=S 2pc", "E 2pc,S int",
                                                    "E,S unequal", "ratio (1-g^2)/(1-lam0) min"))
    for ell in [1.0, 1.5, 2.0]:
        c = np.pi / 2 * ell * ell
        base = 1 - gamma2([(-ell / 2, ell / 2)], [(-ell / 2, ell / 2)])
        for gap in [0.0, 0.05, 0.2, 0.5, 1.0, 3.0]:
            h = ell / 2
            two = [(-gap / 2 - h, -gap / 2), (gap / 2, gap / 2 + h)]
            twoS = [(-gap / 2 - 0.3 * ell, -gap / 2), (gap / 2, gap / 2 + 0.7 * ell)]
            v1 = 1 - gamma2(two, two)
            v2 = 1 - gamma2(two, [(-ell / 2, ell / 2)])
            v3 = 1 - gamma2(two, twoS)
            print("%5.2f %6.2f | %12.5e | %12.5e %12.5e %12.5e | %.4f" % (ell, gap, base, v1, v2, v3,
                                                                          min(v1, v2, v3) / base))
    rng = np.random.default_rng(1)
    worst = {"one set non-interval": np.inf, "both non-intervals": np.inf}
    counts = {"one set non-interval": 0, "both non-intervals": 0}
    for trial in range(300):
        ell1, ell2 = rng.uniform(0.6, 2.0, 2)
        k1, k2 = rng.integers(1, 4, 2)

        def rand_set(total, k):
            cuts = np.sort(rng.uniform(0, 1, k - 1))
            lens = np.diff(np.concatenate([[0], cuts, [1]])) * total
            gaps = rng.exponential(0.3, k)
            pieces, pos = [], 0.0
            for L_, G_ in zip(lens, gaps):
                pieces.append((pos, pos + L_))
                pos += L_ + G_
            return pieces

        if k1 == 1 and k2 == 1:
            continue
        key = "both non-intervals" if (k1 >= 2 and k2 >= 2) else "one set non-interval"
        Ep, Sp = rand_set(ell1, k1), rand_set(ell2, k2)
        base = 1 - gamma2([(0, ell1)], [(0, ell2)], n=100)
        val = 1 - gamma2(Ep, Sp, n=60)
        worst[key] = min(worst[key], val / base)
        counts[key] += 1
    print()
    for key in worst:
        print("random unions of <=3 intervals, |E|,|Sigma| in [0.6,2], %s (%d samples): "
              "min (1-gamma^2)/(1-lam0) = %.4f" % (key, counts[key], worst[key]))
