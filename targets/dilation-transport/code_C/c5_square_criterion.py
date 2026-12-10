"""Uniform square: boundary-ray (I2) suffices  <=>  P(h) := int (r1 - r0)_+ dx <= 2 (1 - sqrt s)^2   (Section 6 of
constructor_C.md), where r0 = h + D h', r1 = T1' h, T1' = (1-h)/s, D = T1 - id; admissibility (a): r0 > 0.
(1) checks the identity  int Q = 1 - phi(s) - delta(1-delta)[(1-sqrt s)^2 - P/2]  against direct per-ray maxima;
(2) adversarial search (random restarts + Nelder-Mead) for  sup P / (2(1-sqrt s)^2)  over h = sigmoid(Fourier).
Evidence only.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize

X = np.linspace(0, 1, 4001)


def data(h, hp, x=X):
    s = np.trapezoid(1 - h, x)
    T1 = cumulative_trapezoid(1 - h, x, initial=0.0) / s
    D = T1 - x
    r0 = h + D * hp
    r1 = (1 - h) * h / s
    return s, D, r0, r1


def hfun(c, x=X):
    k = np.arange(len(c) - 1)
    z = c[0] + np.sum(c[1:, None] * np.cos(np.pi * (k[:, None] + 1) * x[None, :]), axis=0)
    zp = np.sum(-c[1:, None] * np.pi * (k[:, None] + 1) * np.sin(np.pi * (k[:, None] + 1) * x[None, :]), axis=0)
    h = 1 / (1 + np.exp(-z))
    return h, h * (1 - h) * zp


def ratio(c):
    h, hp = hfun(c)
    s, D, r0, r1 = data(h, hp)
    if np.min(r0) <= 0:
        return -1.0, s
    P = np.trapezoid(np.maximum(r1 - r0, 0), X)
    return P / (2 * (1 - np.sqrt(s)) ** 2), s


def check_identity(rng):
    for _ in range(3):
        c = rng.normal(size=6) * np.array([1, 1, .7, .5, .3, .2])
        h, hp = hfun(c)
        s, D, r0, r1 = data(h, hp)
        if np.min(r0) <= 0:
            continue
        for delta in (0.3, 0.8):
            w = 0.5 * (r0 + r1)
            far = delta * (r1 + 0.5 * delta * (r0 - r1))
            Q = np.where(r1 >= r0, far, delta * w)
            lhs = np.trapezoid(Q, X)
            P = np.trapezoid(np.maximum(r1 - r0, 0), X)
            phi = (delta * np.sqrt(s) + 1 - delta) ** 2
            rhs = 1 - phi - delta * (1 - delta) * ((1 - np.sqrt(s)) ** 2 - P / 2)
            print(f"identity check: s={s:.4f} delta={delta}: int Q = {lhs:.8f}, formula = {rhs:.8f}")


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    check_identity(rng)
    best = (0, None, None)
    for trial in range(120):
        m = rng.integers(2, 9)
        c0 = rng.normal(size=m) * np.concatenate([[1.5], 2.0 / np.arange(1, m)])
        f = lambda c: -ratio(c)[0]
        res = minimize(f, c0, method="Nelder-Mead", options=dict(maxiter=1500, xatol=1e-6, fatol=1e-9))
        val, s = ratio(res.x)
        if val > best[0]:
            best = (val, res.x.round(3), s)
    print(f"adversarial sup of P/(2(1-sqrt s)^2) found: {best[0]:.4f} at s={best[2]:.4f}, coefficients={best[1]}")
    for s_target in (0.05, 0.11, 0.2, 0.4, 0.6, 0.8, 0.95):
        bb = 0
        for trial in range(25):
            m = rng.integers(2, 8)
            c0 = rng.normal(size=m) * np.concatenate([[0.3], 2.0 / np.arange(1, m)])
            c0[0] += np.log((1 - s_target) / s_target)
            def f(c):
                v, s = ratio(c)
                return -v + 50 * (s - s_target) ** 2
            res = minimize(f, c0, method="Nelder-Mead", options=dict(maxiter=1200))
            v, s = ratio(res.x)
            if abs(s - s_target) < 0.02 and v > bb:
                bb = v
        print(f"s ~ {s_target}: best ratio {bb:.4f}")
