"""Curated by Paata Ivanisvili

Sanity check for Lemmas 5 and 6 of the blind reconstruction A (NOT part of any proof).

For scalar test functions f on (0,oo) and several s in (1/2,1):
  Hardy ratio = int |f(t)-f(0)|^2 t^{-2s} dt / [f]_s^2     (Lemma 5: at most C(1-s) as s -> 1),
  [S f]_s/[f]_s with S f = e^{-t/a} f(0) + (1/a) int_0^t e^{-(t-u)/a} f(u) du
                                                            (Lemma 6: at most (1 + ratio/s)^{1/2}).
[f]_s^2 = 2 int_0^oo g(h) h^{-1-2s} dh, g(h) = int_0^oo |f(t+h)-f(t)|^2 dt, on logarithmic grids.
"""
import numpy as np

t = np.concatenate([[0.0], np.logspace(-7, np.log10(80), 6000)])
hs = np.logspace(-6, np.log10(200), 500)


def trapz(y, x):
    return np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x))


def seminorm2(F, s):
    g = np.array([trapz((F(t + h) - F(t)) ** 2, t) for h in hs])
    small_h = 2 * g[0] / hs[0] ** 2 * hs[0] ** (2 - 2 * s) / (2 - 2 * s)      # g(h) ~ c h^2
    large_h = 2 * trapz(F(t) ** 2, t) * hs[-1] ** (-2 * s) / (2 * s)          # g(h) -> int |f|^2
    return trapz(2 * g * hs ** (-1 - 2 * s), hs) + small_h + large_h


def S(F, a):
    T = np.concatenate([[0.0], np.logspace(-8, np.log10(400), 20000)])
    z = np.diff(T) / a
    f, u = F(T), np.zeros_like(T)
    e, p = np.exp(-z), -np.expm1(-z) / z
    for n in range(len(z)):
        u[n + 1] = e[n] * u[n] + f[n] * (1 - e[n]) + (f[n + 1] - f[n]) * (1 - p[n])
    u = u + np.exp(-T / a) * f[0]
    return lambda x: np.interp(x, T, u)


if __name__ == "__main__":
    tests = {"exp(-t)": lambda t: np.exp(-t),
             "exp(-t)cos(5t)": lambda t: np.exp(-t) * np.cos(5 * t),
             "1/(1+t^2)": lambda t: 1 / (1 + t * t),
             "exp(-3t)-exp(-t/2)": lambda t: np.exp(-3 * t) - np.exp(-t / 2)}
    print("s     f                     Hardy ratio  ratio/(1-s)  [Sf]/[f]: a=0.1      a=1   (1+ratio/s)^{1/2}")
    for s in (0.6, 0.75, 0.9, 0.97, 0.99):
        for name, F in tests.items():
            q = seminorm2(F, s)
            H = trapz(np.concatenate([[0.0], (F(t[1:]) - F(0.0)) ** 2 * t[1:] ** (-2 * s)]), t)
            H += F(0.0) ** 2 * t[-1] ** (1 - 2 * s) / (2 * s - 1)             # tail: f(t) -> 0
            r = [np.sqrt(seminorm2(S(F, a), s) / q) for a in (0.1, 1.0)]
            ok = max(r) <= np.sqrt(1 + H / q / s)
            print(f"{s:4.2f}  {name:20s} {H/q:11.4f} {H/q/(1-s):12.4f} {r[0]:16.4f} {r[1]:9.4f}"
                  f" {np.sqrt(1 + H/q/s):14.4f}   {'ok' if ok else 'VIOLATED'}")
