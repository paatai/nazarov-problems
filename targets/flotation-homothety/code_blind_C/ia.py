"""Interval-arithmetic helpers (mpmath.iv: outward rounding on every operation).

Every number that enters a proof is either an exact rational, or an interval produced by iv operations.
`hi(x)` / `lo(x)` return the endpoints as plain floats only for printing; comparisons are done on endpoints.
"""
from mpmath import iv, mpf

iv.prec = 100


def I(x):
    """Exact decimal/rational input as a (degenerate or tight) interval."""
    if isinstance(x, str):
        return iv.mpf(x)
    return iv.mpf(x)


def hi(x):
    return float(x.b) if hasattr(x, "b") else float(x)


def lo(x):
    return float(x.a) if hasattr(x, "a") else float(x)


def up(x):
    """Upper endpoint as a degenerate interval (to be used as a rigorous upper bound)."""
    return iv.mpf(x.b)


def dn(x):
    return iv.mpf(x.a)


def hull(a, b):
    return iv.mpf([min(a.a, b.a), max(a.b, b.b)])


def asin_bracket(lam, n=200):
    """Interval [b_lo, b_hi] containing arcsin(lam), lam in (0,1), by bisection with interval sin.
    Invariant: sin(b_lo) <= lam <= sin(b_hi), checked with outward-rounded sin (sin increasing on [0, pi/2])."""
    lam = I(lam)
    a, b = mpf(0), mpf("1.5707")
    assert iv.sin(iv.mpf(b)).a > lam.b
    for _ in range(n):
        m = (a + b) / 2
        s = iv.sin(iv.mpf(m))
        if s.b < lam.a:
            a = m
        elif s.a > lam.b:
            b = m
        else:
            break
    assert iv.sin(iv.mpf(a)).b <= lam.a and iv.sin(iv.mpf(b)).a >= lam.b
    return iv.mpf([a, b])


def acos_bracket(x, n=200):
    """Interval containing arccos(x), x in (0,1): cos(g_lo) >= x >= cos(g_hi), cos decreasing on [0, pi/2]."""
    x = I(x)
    a, b = mpf(0), mpf("1.5707")
    for _ in range(n):
        m = (a + b) / 2
        c = iv.cos(iv.mpf(m))
        if c.a > x.b:
            a = m
        elif c.b < x.a:
            b = m
        else:
            break
    assert iv.cos(iv.mpf(a)).a >= x.b and iv.cos(iv.mpf(b)).b <= x.a
    return iv.mpf([a, b])


def cosh(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


def sinh(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


def sup_abs_integral(fun, a, b, n):
    """Rigorous upper bound for (integral over [a,b] of |fun|): sum over n cells of width * sup|fun(cell)|,
    with fun evaluated on interval cells."""
    a, b = I(a), I(b)
    tot = I(0)
    for j in range(n):
        x0 = a + (b - a) * j / n
        x1 = a + (b - a) * (j + 1) / n
        cell = iv.mpf([x0.a, x1.b])
        val = fun(cell)
        m = max(abs(val.a), abs(val.b))
        tot += (x1 - x0) * iv.mpf(m)
    return tot
