"""Curated by Paata Ivanisvili

Sanity checks for blind_reconstruction_A.md (floating point, no proof depends on them).

A  R^3, radial f_R = min(1, 1/|x|) 1_{|x|<R}: ratio ||M_0 f - f||_p^p / ||f||_p^p for p below and at the critical exponent 3.
B  R^3, radial sets: hitting lemma M_0^J 1_E >= S_J / ||S_J||_infty with the heat kernel at time |E|^{2/3}.
C  R^3, grid: level sets of a lower bound for M_0^N 1_E for several shapes of E, compared with t^{-3} |E| (Lemma, n = 3, M = t^{-3}).
D  convolution powers of the uniform density of an interval / a cube marginal: two-sided bounds of Lemma 6.1.

Usage: OMP_NUM_THREADS=2 nice -n 10 python3 checks.py [A B C D]
"""
import sys
import numpy as np


# ---------- radial averages in R^3 ----------
def radial_average(P1, P2, P3, s, r):
    """Average over B(x, r), |x| = s, of a radial f with P_k(t) = int_0^t f(u) u^k du."""
    lo, hi = np.abs(r - s), r + s
    ring = (r * r - s * s) * (P1(hi) - P1(lo)) + 2 * s * (P2(hi) - P2(lo)) - (P3(hi) - P3(lo))
    core = P2(np.maximum(r - s, 0.0))
    return (np.pi / s * ring + 4 * np.pi * core) / (4 * np.pi / 3 * r ** 3)


def test_A():
    print("A: ratio ||M_0 f_R - f_R||_p^p / ||f_R||_p^p in R^3 (critical exponent p = 3)")
    for R in (1e1, 1e2, 1e3, 1e4, 1e5):
        def P(k):
            def F(t):
                t = np.minimum(t, R)
                return np.where(t <= 1, t ** (k + 1) / (k + 1), 1 / (k + 1) + (np.maximum(t, 1) ** k - 1) / k)
            return F
        P1, P2, P3 = P(1), P(2), P(3)
        # outside B_R only: inside B_R one has M_0 f_R = f_R because f_R <= min(1, 1/|x|) (superharmonic)
        s = R * np.concatenate([1 + np.geomspace(1e-7, 1, 400), np.geomspace(2.0001, 1e4, 400)])
        M = np.zeros_like(s)
        for i, si in enumerate(s):
            # r <= |x| - 1: only the part f = 1/|x| is met and the average has a closed form (no cancellation)
            r = (si - R) + np.geomspace(1e-9 * R, R, 900)
            r = r[r <= si - 1]
            v = np.minimum(1.0, (R - si) / r)
            M[i] = np.max(3 / (4 * si) * (v - v ** 3 / 3 + 2 / 3))
            r = np.geomspace(si - 0.999, 50 * si, 400)
            M[i] = max(M[i], np.max(radial_average(P1, P2, P3, si, r)))
        assert np.all(M <= 1 / s * (1 + 1e-6))
        row = []
        for p in (1.5, 2.0, 2.5, 2.9, 3.0):
            num = np.trapezoid(M ** p * s ** 2, s)
            u = np.geomspace(1, R, 20001)
            den = 1 / 3 + np.trapezoid(u ** (2 - p), u)
            row.append(num / den)
        print("  R=%8.0e  " % R + "  ".join("p=%.1f: %.4f" % (p, v) for p, v in zip((1.5, 2.0, 2.5, 2.9, 3.0), row)))


def test_B():
    print("B: hitting lemma for radial sets in R^3, min over the grid of M_0^J 1_E - S_J/||S_J||_inf")
    s = np.concatenate([np.linspace(1e-3, 3, 1200), np.geomspace(3.003, 60, 500)])
    shapes = {
        "ball": lambda t: (t < 1.0),
        "shell": lambda t: (t > 0.9) & (t < 1.0),
        "ball+shells": lambda t: (t < 0.2) | ((t > 0.5) & (t < 0.55)) | ((t > 1.0) & (t < 1.03)),
    }
    fine = np.linspace(0, 4, 400001)
    for name, ind in shapes.items():
        vol = 4 * np.pi * np.trapezoid(ind(fine) * fine ** 2, fine)
        t0 = vol ** (2 / 3)
        rho = fine[ind(fine)]
        h = fine[1] - fine[0]
        J = 12
        E = ind(s).astype(float)
        S = E.copy()
        for j in range(1, J + 1):
            t = j * t0
            ker = np.array([np.sum(rho * (np.exp(-(x - rho) ** 2 / (4 * t)) - np.exp(-(x + rho) ** 2 / (4 * t)))) * h for x in s])
            S += ker / (s * np.sqrt(4 * np.pi * t))
        u = E.copy()
        radii = np.geomspace(2e-3, 100, 260)
        for _ in range(J):
            # cumulative integrals of the current radial profile; zero beyond the grid (gives a lower bound)
            def cum(k):
                v = u * s ** k
                c = np.concatenate([[u[0] * s[0] ** (k + 1) / (k + 1)], u[0] * s[0] ** (k + 1) / (k + 1) + np.cumsum(0.5 * (v[1:] + v[:-1]) * np.diff(s))])
                return lambda t: np.interp(t, np.concatenate([[0.0], s]), np.concatenate([[0.0], c]))
            P1, P2, P3 = cum(1), cum(2), cum(3)
            new = u.copy()
            for r in radii:
                new = np.maximum(new, radial_average(P1, P2, P3, s, r))
            u = np.minimum(new, 1.0)
        diff = u - S / S.max()
        out = (s <= 6) & ~ind(s)
        print("  %-12s |E|=%.4f  ||S_J||_inf=%.4f (bound 2)  min diff=%.2e  min over |x|<=6 outside E of M_0^J 1_E/(S_J/||S_J||)=%.3f"
              % (name, vol, S.max(), diff.min(), np.min((u / (S / S.max()))[out])))


def test_C():
    import scipy.fft as sf
    print("C: grid test of the Lemma, n = 3. U = max over (t0, J) of S_J/||S_J||_inf is a lower bound for sup_N M_0^N 1_E;")
    print("   printed: t^3 |{U >= t}| / |E| for t = 1/2, 1/4, 1/8 (the Lemma, with M = t^{-3}, says: bounded below)")
    L = 256
    ax = np.arange(L) - L // 2
    X, Y, Z = np.meshgrid(ax, ax, ax, indexing="ij", sparse=True)
    rad = np.sqrt((X ** 2 + Y ** 2 + Z ** 2).astype(np.float32))
    k = 2 * np.pi * sf.fftfreq(L)
    kz = 2 * np.pi * sf.rfftfreq(L)
    K2 = (k[:, None, None] ** 2 + k[None, :, None] ** 2 + kz[None, None, :] ** 2)
    rng = np.random.default_rng(1)

    def balls(centers, r):
        E = np.zeros((L, L, L), bool)
        for c in centers:
            E |= ((X - c[0]) ** 2 + (Y - c[1]) ** 2 + (Z - c[2]) ** 2) <= r ** 2
        return E

    def rnd(num, spread):
        v = rng.normal(size=(num, 3))
        v /= np.linalg.norm(v, axis=1)[:, None]
        return np.rint(v * (spread * rng.random((num, 1)) ** (1 / 3))).astype(int)

    cantor = [np.array(p) * 14 + np.array(q) * 4 - 9 for p in np.ndindex(2, 2, 2) for q in np.ndindex(2, 2, 2)]
    shapes = {
        "one ball r=4": rad <= 4,
        "15 balls r=1.5 in B(16)": balls(rnd(15, 16), 1.5),
        "60 cubes 2^3 in B(16)": np.kron(balls(rnd(60, 8), 0.5)[64:192, 64:192, 64:192], np.ones((2, 2, 2), bool)),
        "Cantor-like, 64 cells": balls(cantor, 0.9),
        "disc r=10, thickness 1": (Z == 0) & (X ** 2 + Y ** 2 <= 100),
        "tube length 41": (np.abs(X) <= 20) & (Y ** 2 + Z ** 2 <= 1),
        "sphere r=6": np.abs(rad - 6) <= 0.5,
        "ball r=3 and 40 far cells": (rad <= 3) | balls(rnd(40, 25), 0.9),
    }
    for name, E in shapes.items():
        E = np.broadcast_to(E, (L, L, L))
        vol = int(E.sum())
        F = sf.rfftn(E.astype(np.float32), workers=2)
        U = E.astype(np.float32)
        for t0 in (0.6, 1.5, 4.0, 10.0, 25.0, 60.0):  # t0 >= 0.6: the discrete heat kernel is nonnegative up to 1e-3
            q = np.exp(-t0 * K2)
            for T in (10.0, 40.0, 160.0, 640.0, 2400.0):
                J = int(round(T / t0))
                if J < 1:
                    continue
                with np.errstate(divide="ignore", invalid="ignore"):
                    G = np.where(K2 > 0, q * (1 - q ** J) / (1 - q), J)
                S = E + sf.irfftn(F * G, s=(L, L, L), workers=2)
                np.maximum(U, S / S.max(), out=U)
        res = []
        for t in (0.5, 0.25, 0.125):
            V = (U >= t)
            res.append("%.2f%s" % (V.sum() * t ** 3 / vol, "" if rad[V].max() < 80 else "*"))
        print("  %-26s |E|=%5d   t=1/2: %s   t=1/4: %s   t=1/8: %s" % ((name, vol) + tuple(res)), flush=True)


def test_D():
    print("D: convolution powers, n = 1 and cube in R^3 (product): j^{n/2} phi^{*j}(0) and phi^{*j}(a_n sqrt j)/phi^{*j}(0)")
    from math import factorial, e
    h = 1e-3
    b = np.sqrt(3.0)  # [-b, b] has variance 1
    x = np.arange(-int(b / h), int(b / h) + 1) * h
    phi = np.ones_like(x) / (2 * b)
    cur, cx = phi.copy(), x.copy()
    for j in range(1, 9):
        if j > 1:
            cur = np.convolve(cur, phi) * h
            cx = (np.arange(cur.size) - cur.size // 2) * h
        c0 = cur[cur.size // 2]
        a1 = (e ** 2 * 1 * factorial(2)) ** -0.5
        a3 = (e ** 2 * 3 * factorial(4)) ** -0.5
        v1 = np.interp(a1 * np.sqrt(j), cx, cur) / c0
        v3 = (np.interp(a3 * np.sqrt(j), cx, cur) / c0)
        print("  j=%d  n=1: %.4f, %.4f   n=3 cube: %.4f, %.4f" % (j, np.sqrt(j) * c0, v1, (np.sqrt(j) * c0) ** 3, v3))


if __name__ == "__main__":
    which = sys.argv[1:] or ["A", "B", "D", "C"]
    for w in which:
        globals()["test_" + w]()
