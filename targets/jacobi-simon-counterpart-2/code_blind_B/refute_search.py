# Curated by Paata Ivanisvili
"""Attempts to refute (N2) and (N3).

(a) Minimise and maximise  Lambda^Z / N2  over finitely supported (P,q) with sup norm <= delta,
        N2 = sum P^6 + q^6 + (q_{n-1}+2q_n+q_{n+1})^2 + (P_n+2P_{n+1}+P_{n+2} + q_n^2/2)^2 .
    (N2) fails if the infimum of the ratio tends to 0 (or the supremum to infinity).
(b) Same for the circle functional Q (complex alpha) against
        N3 = sum |alpha|^6 + |alpha_{j+1}-alpha_j|^4 + |(S-1)^2(S+1) alpha|^2 .
(c) Explicit slowly decaying examples: the constant 1/2 and the exponent 6.
Gradients by complex step; numerics are evidence only.
"""
import sys

import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)


def lam_Z(P, q):
    """two-sided functional, arrays (..., L) padded with zeros by the caller"""
    p = 1 + P
    s = lambda a, i: np.roll(a, -i, axis=-1)          # s(a,i)_n = a_{n+i}
    l = s(p, 1) * s(p, 2) - 1
    k = p ** 2 + s(p, 1) ** 2 + q ** 2 - 2
    m = s(p, 1) * (q + s(q, 1))
    X, Y, Z = k + l + s(l, -2), l - s(l, -2), m + s(m, 1)
    # g(l) by series for small l to avoid cancellation
    g = 2 * (l ** 4 / 4 - l ** 5 / 5 + l ** 6 / 6 - l ** 7 / 7 + l ** 8 / 8 - l ** 9 / 9)
    C = (k ** 3 / 6 + k * (l ** 2 + s(l, -2) ** 2) / 2 - 2 / 3 * l ** 3
         + k * (m ** 2 + s(m, -1) ** 2) / 2 + m * s(m, 1) * l)
    return np.sum((X ** 2 + Y ** 2 + Z ** 2) / 2 + C + g, axis=-1)


def norm2(P, q, c=0.5):
    s = lambda a, i: np.roll(a, -i, axis=-1)
    return np.sum(P ** 6 + q ** 6 + (s(q, -1) + 2 * q + s(q, 1)) ** 2
                  + (P + 2 * s(P, 1) + s(P, 2) + c * q ** 2) ** 2, axis=-1)


def Q_circle(a, b):
    s = lambda x, i: np.roll(x, -i, axis=-1)
    r2 = 1 - a ** 2 - b ** 2
    rho = np.sqrt(r2)
    k = -2 * (a * s(a, -1) + b * s(b, -1))
    l = rho * s(rho, 1) - 1
    m1, m2 = rho * (s(a, 1) - s(a, -1)), rho * (s(b, 1) - s(b, -1))
    lm = s(l, -2)
    X, Y = k - l - lm, l - lm
    Z1, Z2 = s(m1, 1) - m1, s(m2, 1) - m2
    g = 2 * (l ** 4 / 4 - l ** 5 / 5 + l ** 6 / 6 - l ** 7 / 7 + l ** 8 / 8 - l ** 9 / 9)
    mm = m1 ** 2 + m2 ** 2
    C = (-k ** 3 / 3 - k * (l ** 2 + lm ** 2) - 4 / 3 * l ** 3 - k * (mm + s(mm, -1))
         - 2 * (m1 * s(m1, 1) + m2 * s(m2, 1)) * l)
    return np.sum(X ** 2 + Y ** 2 + Z1 ** 2 + Z2 ** 2 + C + 2 * g, axis=-1)


def norm3(a, b):
    s = lambda x, i: np.roll(x, -i, axis=-1)
    f = lambda x: s(x, 3) - s(x, 2) - s(x, 1) + x
    d1, d2 = s(a, 1) - a, s(b, 1) - b
    return np.sum((a ** 2 + b ** 2) ** 3 + (d1 ** 2 + d2 ** 2) ** 2 + f(a) ** 2 + f(b) ** 2, axis=-1)


def optimise(num, den, L, delta, sign, start):
    """sign=+1 minimises num/den, sign=-1 maximises; variables = delta*tanh(u)."""
    pad = 5
    n = 2 * L

    def split(U):
        V = delta * np.tanh(U)
        z = np.zeros(V.shape[:-1] + (pad,), dtype=V.dtype)
        return (np.concatenate([z, V[..., :L], z], -1), np.concatenate([z, V[..., L:], z], -1))

    H = 1e-30

    def fg(u):
        U = np.tile(u, (n, 1)).astype(complex)
        U[np.arange(n), np.arange(n)] += 1j * H
        a, b = split(U)
        val = np.log(num(a, b)) - np.log(den(a, b))
        return sign * val[0].real, sign * val.imag / H

    res = minimize(fg, start, jac=True, method="L-BFGS-B", options=dict(maxiter=1500, maxfun=2500))
    return np.exp(sign * res.fun), res.x


def starts(L, kind):
    t = np.linspace(-1, 1, L)
    sg = (-1.0) ** np.arange(L)
    bump = (1 - t ** 2)
    if kind == 0:
        return rng.normal(size=2 * L) * 0.7
    a = rng.normal(size=4)
    env = bump * np.polyval(a, t)
    env2 = bump * np.polyval(rng.normal(size=4), t)
    if kind == 1:
        return np.concatenate([sg * env, sg * env2]) + 0.01 * rng.normal(size=2 * L)
    if kind == 2:
        return np.concatenate([0.05 * env, sg * env2]) + 0.01 * rng.normal(size=2 * L)
    return np.concatenate([env, env2]) + 0.01 * rng.normal(size=2 * L)


def run(name, num, den, configs, tries):
    print(name)
    for L, delta in configs:
        lo, hi = np.inf, -np.inf
        for t in range(tries):
            st = starts(L, t % 4)
            v, _ = optimise(num, den, L, delta, +1, st)
            lo = min(lo, v)
            v, _ = optimise(num, den, L, delta, -1, st)
            hi = max(hi, v)
        print("   support %3d, sup norm <= %.3f :  inf ratio %.5f   sup ratio %.4f" % (L, delta, lo, hi))
        sys.stdout.flush()


def examples():
    print("(c) explicit examples (two-sided functional of the truncations to n <= N)")
    Ns = [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]
    n = np.arange(1, 10 ** 6 + 1, dtype=float)
    sg = (-1.0) ** np.arange(1, 10 ** 6 + 1)

    def series(P, q):
        out = []
        for N in Ns:
            z = np.zeros(5)
            out.append(lam_Z(np.concatenate([z, P[:N], z]), np.concatenate([z, q[:N], z])))
        return out

    q = 0.5 * sg * (n + 5) ** (-0.2)
    for c in (0.5, 0.4, 0.6, 0.0):
        v = series(-c / 4 * q ** 2, q)
        print("   q=(-1)^n (n+5)^{-1/5}/2, p-1 = -(c/4) q^2, c=%.1f :" % c, " ".join("%10.5f" % x for x in v))
    for kap in (0.14, 0.16, 0.18, 0.20):
        P = 0.4 * sg * (n + 5) ** (-kap)
        v = series(P, 0 * P)
        print("   q=0, p-1 = 0.4(-1)^n (n+5)^{-%.2f} :" % kap, " ".join("%10.6f" % x for x in v),
              "  sum of 4 P^6:", " ".join("%.6f" % (4 * np.sum(P[:N] ** 6)) for N in Ns))
    for kap in (0.14, 0.18):
        ph = 3 * np.log(n + 5)
        r = 0.2 * (n + 5) ** (-kap) * np.cos(ph)
        s = 0.4 * (n + 5) ** (-kap) * np.sin(ph)
        v = series(sg * r - s ** 2 / 8, sg * s)
        print("   rotating mode, |z| = 0.4 (n+5)^{-%.2f} :" % kap, " ".join("%10.6f" % x for x in v),
              "  sum |z|^6/16:", " ".join("%.6f" % (np.sum((4 * r[:N] ** 2 + s[:N] ** 2) ** 3) / 16) for N in Ns))


def flat_top():
    print("(d) long flat-top profiles, sup norm delta; predicted limits of F/N2: 1/16 = 0.0625 (pure q),"
          " 4 (pure p);\n    of Q/N3: 8 (slowly varying alpha), 1 (alternating alpha: Q = 16 eta^4, N3 = (2 eta)^4 + eta^6)")
    for delta in (0.2, 0.1, 0.05):
        for L in (200, 2000, 20000, 200000):
            t = np.linspace(0, 1, L)
            w = 0.25
            x = np.clip(np.minimum(t, 1 - t) / w, 0, 1)
            env = delta * (x ** 3 * (10 - 15 * x + 6 * x * x))
            sg = (-1.0) ** np.arange(L)
            z = np.zeros(6)
            pad = lambda a: np.concatenate([z, a, z])
            q = pad(sg * env)
            P = -(q ** 2 + np.roll(q, 1) ** 2) / 16
            r1 = lam_Z(P, q) / norm2(P, q)
            P2 = pad(sg * env)
            r2 = lam_Z(P2, 0 * P2) / norm2(P2, 0 * P2)
            r3 = Q_circle(pad(env), 0 * P2) / norm3(pad(env), 0 * P2)
            r4 = Q_circle(P2, 0 * P2) / norm3(P2, 0 * P2)
            print("   delta=%.2f L=%6d : pure q %.5f   pure p %.5f   circle slow %.5f   circle alternating %.5f"
                  % (delta, L, r1, r2, r3, r4))
    print("   optimisation started from flat-top pure-q profiles (support L, delta = 0.3):")
    for L in (60, 120, 200):
        t = np.linspace(0, 1, L)
        x = np.clip(np.minimum(t, 1 - t) / 0.3, 0, 1)
        env = 1.2 * (x ** 3 * (10 - 15 * x + 6 * x * x))
        sg = (-1.0) ** np.arange(L)
        q0 = 0.3 * np.tanh(sg * env)
        P0 = -q0 ** 2 / 8
        st = np.concatenate([np.arctanh(P0 / 0.3), sg * env])
        v0 = np.exp(np.log(lam_Z(P0, q0)) - np.log(norm2(P0, q0)))
        v, _ = optimise(lam_Z, norm2, L, 0.3, +1, st)
        print("      L=%4d  start %.5f  -> optimised infimum %.5f" % (L, v0, v))
        sys.stdout.flush()


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    conf = [(8, 0.2), (16, 0.2), (40, 0.2), (40, 0.1), (80, 0.1), (120, 0.05)]
    if which in ("all", "a"):
        run("(a) Lambda^Z / N2  (Jacobi, A = x^4)", lam_Z, norm2, conf, 12)
    if which in ("all", "b"):
        run("(b) Q / N3  (circle, complex coefficients)", Q_circle, norm3, conf, 12)
    if which in ("all", "c"):
        examples()
    if which in ("all", "d"):
        flat_top()
