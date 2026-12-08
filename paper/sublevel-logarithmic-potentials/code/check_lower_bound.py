"""Numerical checks of the lower bound (Section 3): Lemmas 3.1, 3.2 and Theorem 1.1(a).

Evidence only; no proof in the paper uses this script.

  Lemma 3.2   with R = Lambda^{-2}, M = 2 sqrt(R) and l <= kappa_1 k^c Lambda^{-2(1-c)}:
              l <= R/2 and theta >= (M + c delta_0)/(M + delta_0), for random parameters
              (high-precision arithmetic in logarithmic form).
  Lemma 3.1   u(y) <= M - (M + delta) theta on I, for the potentials u_m of Section 4 and the
              polynomial potentials of Section 5, with K = F_delta(u) and random I, R.
  Thm 1.1(a)  |F_{c delta}(u)| >= kappa phi(|F_delta(u)|) for the same potentials and for random
              admissible discrete potentials (sublevel sets measured on a grid), together with
              the smallest observed value of |F_{c delta}(u)| / phi(|F_delta(u)|).
"""
import random

import mpmath as mp

mp.mp.dps = 60
random.seed(31)


def kappa1(c, d0):
    return 4 ** (-c) * mp.exp(-2 / d0) / 2


def check_lemma32(out):
    worst_theta = mp.inf
    worst_l = mp.inf
    for _ in range(20000):
        c = mp.mpf(random.uniform(1e-3, 1 - 1e-3))
        d0 = mp.mpf(10) ** mp.mpf(random.uniform(-3, 3))
        Lam = mp.mpf(10) ** mp.mpf(random.uniform(mp.log10(2), 6))
        U = mp.mpf(1) if random.random() < 0.5 else mp.mpf(random.uniform(0, 1))
        if U == 0:
            continue
        logl = mp.log(kappa1(c, d0)) - c * Lam - 2 * (1 - c) * mp.log(Lam) + mp.log(U)
        R = Lam ** -2
        M = 2 * mp.sqrt(R)
        l = mp.exp(logl)
        worst_l = min(worst_l, mp.log(R / 2) - logl)
        theta = (mp.log(R - l) - logl) / (mp.log(4) + mp.log(R - l) + Lam)
        worst_theta = min(worst_theta, theta - (M + c * d0) / (M + d0))
    out.append("Lemma 3.2 algebra (20000 random (c, delta_0, Lambda in [2,1e6], l)):")
    out.append("  min (log(R/2) - log l)                        = %s  (must be >= 0)" % mp.nstr(worst_l, 4))
    out.append("  min (theta - (M + c delta_0)/(M + delta_0))   = %s  (must be >= 0)" % mp.nstr(worst_theta, 4))


def Rm(m):
    return (1 + m) / (1 - m)


def u_m(m, x):
    if x >= m ** 2:
        return mp.mpf(0)
    if x <= 0:
        return -mp.inf
    return mp.acosh((1 + m ** 2 - 2 * x) / (1 - m ** 2)) - m * mp.acosh((2 * m ** 2 / x - 1 - m ** 2) / (1 - m ** 2))


def log_xt(m, t):
    R = Rm(m)

    def psi_y(y):
        rho = R - mp.exp(-y)
        return mp.log(rho) - m * y - m * mp.log(R * rho - 1)

    lo = -mp.log(R - 1)
    hi = lo + 1
    while psi_y(hi) > -t:
        hi = lo + 2 * (hi - lo)
    for _ in range(400):
        mid = (lo + hi) / 2
        if psi_y(mid) > -t:
            lo = mid
        else:
            hi = mid
        if hi - lo < mp.mpf(10) ** -45 * max(1, abs(hi)):
            break
    y = (lo + hi) / 2
    rho = R - mp.exp(-y)
    return mp.log((1 - m ** 2) / 4) - y + mp.log(R * rho - 1) - mp.log(R * rho)


def poly_example(c, a):
    n = int(mp.ceil(mp.log(1 / c) / mp.log((1 - a) / (1 - 2 * a))))
    q = (1 - a) ** n
    delta = -mp.log(1 - q) / n
    u = lambda x: mp.log(abs(1 - (1 - x) ** n)) / n if x > 0 else -mp.inf
    x_cd = 1 - (1 - (1 - q) ** c) ** (mp.mpf(1) / n)
    return u, delta, x_cd


def check_lemma31(out):
    worst = mp.inf
    count = 0
    for _ in range(60):
        if random.random() < 0.6:
            m = mp.mpf(10) ** mp.mpf(random.uniform(-2, mp.log10(0.5)))
            delta = mp.mpf(10) ** mp.mpf(random.uniform(-1, 1))
            k = mp.exp(log_xt(m, delta))
            u = lambda x, m=m: u_m(m, x)
        else:
            c = mp.mpf(random.uniform(0.1, 0.9))
            k = mp.mpf(10) ** mp.mpf(random.uniform(-4, -1))
            u, delta, _ = poly_example(c, k)
        if k > mp.mpf("0.4"):
            continue
        l = min(mp.mpf(1), k * mp.mpf(10) ** mp.mpf(random.uniform(0, 3)))
        R = 2 * l * mp.mpf(10) ** mp.mpf(random.uniform(0, 3))
        M = 2 * mp.sqrt(R)
        theta = mp.log((R - l) / l) / mp.log(4 * (R - l) / k)
        bound = M - (M + delta) * theta
        for _ in range(40):
            y = l * mp.mpf(random.uniform(0, 1))
            worst = min(worst, bound - u(y))
            count += 1
    out.append("Lemma 3.1 (K = F_delta(u) = [0,k], I = [0,l], R >= 2l; %d evaluations):" % count)
    out.append("  min (M - (M+delta) theta - u(y))              = %s  (must be >= 0)" % mp.nstr(worst, 4))


def phi(c, t):
    return t ** c * mp.log(1 / t) ** (-2 * (1 - c))


def check_theorem_examples(out):
    out.append("Theorem 1.1(a) on the examples (delta_0 = delta, kappa = kappa_1/16):")
    worst_um = mp.inf
    min_ratio_um = mp.inf
    for _ in range(300):
        c = mp.mpf(random.uniform(0.01, 0.99))
        delta = mp.mpf(10) ** mp.mpf(random.uniform(-1, 1.3))
        m = mp.mpf(10) ** mp.mpf(random.uniform(-4, mp.log10(0.5)))
        ls = log_xt(m, delta)
        if ls > -2:
            continue
        lf = log_xt(m, c * delta)
        lphi = c * ls - 2 * (1 - c) * mp.log(-ls)
        worst_um = min(worst_um, lf - lphi - mp.log(kappa1(c, delta) / 16))
        min_ratio_um = min(min_ratio_um, mp.exp(lf - lphi))
    out.append("  u_m: min log(|F_cd| / (kappa phi(|F_d|)))      = %s  (must be >= 0)" % mp.nstr(worst_um, 4))
    out.append("  u_m: min |F_cd| / phi(|F_d|) observed          = %s" % mp.nstr(min_ratio_um, 4))
    worst_poly = mp.inf
    for c in [mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf("0.9")]:
        for a in [mp.mpf(10) ** -k for k in range(1, 6)]:
            u, delta, x_cd = poly_example(c, a)
            if a > mp.e ** -2:
                continue
            worst_poly = min(worst_poly, mp.log(x_cd) - mp.log(kappa1(c, delta) / 16 * phi(c, a)))
    out.append("  polynomial examples: min log(|F_cd| / (kappa phi(|F_d|))) = %s  (must be >= 0)" % mp.nstr(worst_poly, 4))


def check_random_discrete(out):
    import numpy as np

    rng = np.random.default_rng(7)
    N = 400001
    xs = np.linspace(0.0, 1.0, N)
    h = 1.0 / (N - 1)
    worst = np.inf
    min_ratio = np.inf
    used = 0
    for trial in range(60):
        n = int(rng.integers(1, 9))
        m0 = float(rng.uniform(0.3, 1.0))
        zr = rng.uniform(-0.5, 1.5, n)
        zi = np.where(rng.random(n) < 0.6, 0.0, rng.uniform(-0.3, 0.3, n))
        w = rng.dirichlet(np.ones(n)) * m0
        with np.errstate(divide="ignore"):
            U = sum(wj * np.log(np.abs(xs - (a + 1j * b))) for wj, a, b in zip(w, zr, zi))
        U = U - U[np.isfinite(U)].max() - 1e-9
        for _ in range(5):
            c = float(rng.uniform(0.05, 0.95))
            delta = float(10 ** rng.uniform(-0.5, 1.0))
            s = h * np.count_nonzero(U <= -delta)
            f = h * np.count_nonzero(U <= -c * delta)
            if not (50 * h < s <= np.exp(-2)):
                continue
            used += 1
            ph = s ** c * np.log(1 / s) ** (-2 * (1 - c))
            kap = 4 ** (-c) * np.exp(-2 / delta) / 32
            worst = min(worst, np.log(f / (kap * ph)))
            min_ratio = min(min_ratio, f / ph)
    out.append("Theorem 1.1(a) on random admissible discrete potentials (grid of %d points, %d cases):" % (N, used))
    out.append("  min log(|F_cd| / (kappa phi(|F_d|)))           = %.4g  (must be >= 0)" % worst)
    out.append("  min |F_cd| / phi(|F_d|) observed               = %.4g" % min_ratio)


def main():
    out = []
    check_lemma32(out)
    check_lemma31(out)
    check_theorem_examples(out)
    check_random_discrete(out)
    text = "\n".join(out) + "\n"
    print(text, end="")
    with open(__file__.replace(".py", "_output.txt"), "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
