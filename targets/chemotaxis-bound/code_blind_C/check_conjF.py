"""R2 check: density f(s; y0) of T_{1/2} for BESQ of dimension 2-2mu, mu=gamma/8, via Laplace inversion of
E e^{-lam T} = (y0/(1/2))^{mu/2} K_mu(sqrt(2 lam y0)) / K_mu(sqrt(lam)).  Report max_s s f(s)/sqrt(gamma).
Coarse grid in s, then a local refinement around the grid maximum."""
import mpmath as mp

mp.mp.dps = 20


def lt(lam, y0, mu):
    return (2 * y0) ** (mu / 2) * mp.besselk(mu, mp.sqrt(2 * lam * y0)) / mp.besselk(mu, mp.sqrt(lam))


def g(s, y0, mu, gamma):
    try:
        return s * mp.invertlaplace(lambda p: lt(p, y0, mu), s, method="talbot") / mp.sqrt(gamma)
    except Exception:
        return mp.mpf(0)


def scan(y0, mu, gamma, s_lo, s_hi, n=24):
    ss = [s_lo * (s_hi / s_lo) ** (mp.mpf(i) / (n - 1)) for i in range(n)]
    vals = [g(s, y0, mu, gamma) for s in ss]
    i = max(range(n), key=lambda k: vals[k])
    lo, hi = ss[max(i - 1, 0)], ss[min(i + 1, n - 1)]
    ss2 = [lo * (hi / lo) ** (mp.mpf(k) / 10) for k in range(11)]
    vals2 = [g(s, y0, mu, gamma) for s in ss2]
    j = max(range(11), key=lambda k: vals2[k])
    return vals2[j], ss2[j]


def main():
    for gamma in [100, 400]:
        mu = mp.mpf(gamma) / 8
        for T in [0.01, 1.0]:
            y0 = mp.mpf(1) / 2 + (mp.mpf(gamma) / 4 - 2) * T  # E T_{1/2} = T
            v, s = scan(y0, mu, gamma, T / 5, 5 * T)
            print(f"gamma={gamma} T=E T_1/2={T}: max s f(s)/sqrt(gamma) ~ {mp.nstr(v,6)} at s/T={mp.nstr(s/T,4)}  (Gaussian value 0.14105)", flush=True)
        for y0 in [0.501, 0.55]:
            y0 = mp.mpf(y0)
            d2 = (y0 - mp.mpf(1) / 2) ** 2
            v, s = scan(y0, mu, gamma, d2 / 20, 50 * d2)
            print(f"gamma={gamma} y0={mp.nstr(y0,6)}: max s f(s)/sqrt(gamma) ~ {mp.nstr(v,6)} at s={mp.nstr(s,4)}", flush=True)


if __name__ == "__main__":
    main()
