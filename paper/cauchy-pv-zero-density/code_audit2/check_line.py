# Curated by Paata Ivanisvili
# Numerical check (evidence only) of the description on the real line proposed in fix 11 of the audit:
# H(z) = int dmu(t)/(t-z) with arg H(x+i0) in {0, pi/2, pi}.  Here arg = 0 left of -1, pi/2 on [-1,1] minus E, pi right of 1,
# and on the removed set E = union of [c_k,d_k] the argument is 0 or pi (choice s_k).  Then
#   H = ((-1-z)(1-z))^(-1/2) * prod exp(+- F_k/2),  F_k = log((d_k-z)/(c_k-z)),  density g = Im H/pi.
import numpy as np

gaps = [(-0.62, -0.41, -1), (-0.1, 0.05, +1), (0.33, 0.7, -1)]   # sign -1: arg 0 on the gap, +1: arg pi


def H(x):
    z = np.asarray(x, dtype=complex) + 1e-300j
    up = lambda w: np.log(np.abs(w)) - 1j * np.pi * (w.real < 0)       # log(t-z) for z = x+i0: argument in (-pi,0]
    L = -0.5 * (up(-1 - z) + up(1 - z))
    for c, d, s in gaps:
        L = L + s * 0.5 * (up(d - z) - up(c - z))
    return np.exp(L)


ends = [-1.0] + [e for c, d, s in gaps for e in (c, d)] + [1.0]
bands = [(ends[2 * i], ends[2 * i + 1]) for i in range(len(ends) // 2)]
x, w = np.polynomial.legendre.leggauss(200)


def band_int(F, p, q):
    """integral over [p,q] with inverse square root singularities allowed at both ends"""
    th = 0.5 * np.pi * (x + 1)
    t = 0.5 * (p + q) - 0.5 * (q - p) * np.cos(th)
    return np.sum(F(t) * 0.5 * (q - p) * np.sin(th) * w * 0.5 * np.pi)


g = lambda t: H(t).imag / np.pi
print("argument/pi of H on the bands:", [round(float(np.angle(H(0.5 * (p + q))) / np.pi), 6) for p, q in bands],
      " on the gaps:", [round(float(np.angle(H(0.5 * (c + d))) / np.pi), 6) for c, d, s in gaps])
print("total mass:", sum(band_int(g, p, q) for p, q in bands))


def piece(x0, a, b, u, v, near):
    """int_u^v g(t)/(x0-t) dt, [u,v] inside the band [a,b]; t = (a+b)/2 - (b-a)/2 cos(theta); near = end close to x0"""
    if v <= u:
        return 0.0
    c, r = 0.5 * (a + b), 0.5 * (b - a)
    lo, hi = np.arccos(np.clip((c - u) / r, -1, 1)), np.arccos(np.clip((c - v) / r, -1, 1))
    f = np.concatenate([[0], 0.5 ** np.arange(24, -1, -1)]) if near else np.array([0.0, 1.0])
    tot = 0.0
    for p, q in zip(f[:-1], f[1:]):
        A, B = (hi - (hi - lo) * q, hi - (hi - lo) * p) if near == "right" else (lo + (hi - lo) * p, lo + (hi - lo) * q)
        th = 0.5 * (A + B) + 0.5 * (B - A) * x
        t = c - r * np.cos(th)
        tot += np.sum(g(t) * r * np.sin(th) / (x0 - t) * w) * 0.5 * (B - A)
    return tot


for (p, q) in bands:
    x0 = p + 0.37 * (q - p)
    row = []
    for eps in (1e-2, 1e-3, 1e-4, 1e-5):
        tot = 0.0
        for (a, b) in bands:
            if a < x0 < b:
                tot += piece(x0, a, b, a, x0 - eps, "right") + piece(x0, a, b, x0 + eps, b, "left")
            else:
                tot += piece(x0, a, b, a, b, "")
        row.append(abs(tot))
    print("x=%.4f density %.3f  |C_eps mu(x)|, eps=1e-2..1e-5:" % (x0, g(np.array([x0]))[0]), " ".join("%.2e" % r for r in row))
