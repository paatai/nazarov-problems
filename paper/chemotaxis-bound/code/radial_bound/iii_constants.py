"""Constants for Section 3 (item (iii)) of constructor_C.md.

Mbar(gamma) := sup_{s in [l,2l]} sup_{d>0} e^{(gamma/2+1)s} d/(2 sqrt(pi) s^{3/2}) e^{gamma d/8 - d^2/(4s)},  l = 16/gamma^2
  bounded analytically by e^{(gamma+2) l} gamma^2/(32 sqrt(pi)) * max_w w e^{w/2 - w^2/8}
eps(gamma) := Mbar * [ 0.2929 v/(e^{gamma/4-1-v}-1) + 0.5 exp(-(0.248 v - 0.2929)^2/(4*0.248)) ],  v = (1+r1) sqrt(gamma)/2 - sqrt 2
"""
import numpy as np

r1 = 2 ** -0.5


def mbar_analytic(g):
    l = 16 / g**2
    w = 1 + np.sqrt(5)
    mw = w * np.exp(w / 2 - w * w / 8)
    return np.exp((g + 2) * l) * g**2 / (32 * np.sqrt(np.pi)) * mw


def mbar_numeric(g):
    l = 16 / g**2
    best = 0.0
    for s in np.linspace(l, 2 * l, 201):
        d = np.linspace(1e-6, 40 * np.sqrt(s) + g * s, 20001)
        val = np.exp((g / 2 + 1) * s) * d / (2 * np.sqrt(np.pi) * s**1.5) * np.exp(g * d / 8 - d * d / (4 * s))
        best = max(best, val.max())
    return best


def eps(g, t1=0.248, one_minus_a=1 - r1):
    v = (1 + r1) * np.sqrt(g) / 2 - np.sqrt(2)
    rstar = (g / 4 - 1) / v
    assert rstar > 1 and v * t1 > one_minus_a
    term1 = one_minus_a * v / np.expm1(g / 4 - 1 - v)
    term2 = 0.5 * np.exp(-(v * t1 - one_minus_a) ** 2 / (4 * t1))
    return mbar_analytic(g) * (term1 + term2), term1, term2, v, rstar


if __name__ == "__main__":
    print("w* = 1+sqrt5, max_w w e^{w/2-w^2/8} =", (1 + np.sqrt(5)) * np.exp((1 + np.sqrt(5)) / 2 - (1 + np.sqrt(5)) ** 2 / 8))
    for g in [100, 150, 200, 400, 1000, 1e4, 1e5, 1e6]:
        ma, mn = mbar_analytic(g), mbar_numeric(g)
        e, t1, t2, v, rs = eps(g)
        print(f"gamma={g:9.0f}: Mbar analytic={ma/g**2:.5f} g^2, numeric={mn/g**2:.5f} g^2;"
              f" v*={v:.4f}, R*={rs:.3f}; tail terms {t1:.3e}, {t2:.3e}; eps={e:.4g}")
    gs = np.geomspace(100, 1e7, 4000)
    es = np.array([eps(g)[0] for g in gs])
    print("max eps over gamma in [100,1e7]:", es.max(), "at gamma =", gs[es.argmax()])
    print("eps monotone decreasing on the grid:", bool(np.all(np.diff(es) <= 0)))
