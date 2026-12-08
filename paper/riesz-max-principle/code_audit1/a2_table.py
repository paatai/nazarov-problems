"""Audit 1: Appendix A.2 table (m=2, s=1) to 7 digits, so that truncated replacements can be given.

|F_eps(rho)| = (2 pi/rho) int_0^rho g(eps log r) dr,  N_eps(t) = 2 pi t int_0^inf g(eps log r) (r^2+t^2)^-1 dr,
g(tau) = (1-|tau|)_+.  Both integrals are done in closed form in u = log r on the two linear pieces of g.
Single-threaded; mpmath only.  Run:  python3 a2_table.py > a2_table.txt
"""
import mpmath as mp

mp.mp.dps = 30


def F(rho, eps):
    """(2 pi / rho) int_{-1/eps}^{log rho} g(eps u) e^u du, closed form on the pieces of g."""
    L = mp.log(rho)
    a, b = -1 / eps, min(L, 1 / eps)
    if b <= a:
        return mp.mpf(0)
    # antiderivatives of (1 + eps u) e^u and (1 - eps u) e^u
    Pm = lambda u: (1 + eps * u) * mp.exp(u) - eps * mp.exp(u)
    Pp = lambda u: (1 - eps * u) * mp.exp(u) + eps * mp.exp(u)
    tot = Pm(min(b, 0)) - Pm(a)
    if b > 0:
        tot += Pp(b) - Pp(0)
    return 2 * mp.pi / rho * tot


def N(t, eps):
    f = lambda u: max(0, 1 - abs(eps * u)) * mp.exp(u) / (mp.exp(2 * u) + t ** 2)
    pts = sorted(set([-1 / eps, 0, mp.log(t), 1 / eps] + [mp.log(t) + k for k in (-3, -1, 1, 3)]))
    pts = [p for p in pts if -1 / eps <= p <= 1 / eps]
    return 2 * mp.pi * t * mp.quad(f, pts)


def golden_max(fun, l, r, it=80):
    phi = (mp.sqrt(5) - 1) / 2
    for _ in range(it):
        x1, x2 = r - phi * (r - l), l + phi * (r - l)
        if fun(x1) < fun(x2):
            l = x1
        else:
            r = x2
    x = (l + r) / 2
    return fun(x), x


for eps in ("1", "0.5", "0.25", "0.1", "0.05", "0.02"):
    eps = mp.mpf(eps)
    # |F| is maximal for rho in the outer part of the support; scan log rho, then refine
    grid = [-1 / eps + (2 / eps + 1) * i / 400 for i in range(1, 401)]
    vals = [F(mp.exp(x), eps) for x in grid]
    i = max(range(len(grid)), key=lambda j: vals[j])
    Fm, xF = golden_max(lambda x: F(mp.exp(x), eps), grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)])
    grid = [-1 / eps - 1 + (2 / eps + 2) * i / 200 for i in range(201)]
    vals = [N(mp.exp(x), eps) for x in grid]
    i = max(range(len(grid)), key=lambda j: vals[j])
    Nm, xN = golden_max(lambda x: N(mp.exp(x), eps), grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)], it=60)
    print(f"eps={mp.nstr(eps, 3):<5} max|F|={mp.nstr(Fm, 9):<12} at rho=e^{mp.nstr(xF, 5):<8} max N={mp.nstr(Nm, 9):<12}"
          f" at t=e^{mp.nstr(xN, 5):<8} Q={mp.nstr(Nm / Fm, 9)}")
