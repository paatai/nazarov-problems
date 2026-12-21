# Curated by Paata Ivanisvili
"""Numerical evidence (NOT proof) for the blind reconstruction A of B2-B8.

Family I : best even polynomial P of degree 2m to |x|^p on [-1,1]            (scaling limit: psi, L = L_0)
Family II: even polynomial of degree 2m with sigma(P-|x|^p) equioscillating
           at m+1 points of [0,1] with amplitude M = L|s|/(2m)^p, L > L_0      (scaling limit: psi_L)

For each we compute cosh psi_m(x) = sigma (P(-ix/N) - (-ix/N)^p)/M, N = 2m, and read off u, v.
Usage: nice -n 10 python3 check_families.py
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
from numpy.polynomial import chebyshev as Ch


def ev(c, t):
    return Ch.chebval(2 * t - 1, c)


def solve(p, m, ell, M=None, iters=60):
    """returns (Chebyshev coefficients in 2t-1, t = x^2), amplitude, alternation points x_j"""
    k = int(np.floor(p / 2)); sg = (-1) ** k
    if ell == m + 1:
        x = np.concatenate(([0.0, 0.8 / (2 * m)], np.sin(np.pi * np.arange(1, m + 1) / (2 * m))))
    else:
        x = np.sin(np.pi * np.arange(0, m + 1) / (2 * m))
    grid = np.sort(np.concatenate((np.sin(np.linspace(0, np.pi / 2, 400 * m)), np.linspace(0, 6.0 / m, 8000))))
    amp = M
    for it in range(iters):
        V = Ch.chebvander(2 * x ** 2 - 1, m)
        s = sg * (-1.0) ** np.arange(len(x))
        if ell == m + 1:
            sol = np.linalg.solve(np.column_stack((V, -s)), x ** p)
            c, amp = sol[:-1], sol[-1]
        else:
            c = np.linalg.solve(V, x ** p + s * M)
        e = sg * (ev(c, grid ** 2) - grid ** p)
        # local extrema, alternating; end points included
        idx = np.where(np.diff(np.sign(e)) != 0)[0]
        cuts = np.concatenate(([0], idx + 1, [len(grid)]))
        cand = [grid[a + np.argmax(np.abs(e[a:b]))] for a, b in zip(cuts[:-1], cuts[1:])]
        cand = np.array(cand)
        if len(cand) != ell + 1:
            raise RuntimeError(f"p={p} m={m} ell={ell}: {len(cand)} extrema, expected {ell+1} (iter {it})")
        cand[0] = 0.0
        cand[-1] = 1.0
        dc = Ch.chebder(c) * 2
        ddc = Ch.chebder(dc) * 2
        for _ in range(8):  # Newton polish of interior extrema of P(x^2) - x^p
            y = cand[1:-1]; t = y ** 2
            d1 = 2 * y * ev(dc, t) - p * y ** (p - 1)
            d2 = 2 * ev(dc, t) + 4 * t * ev(ddc, t) - p * (p - 1) * y ** (p - 2)
            cand[1:-1] = y - np.clip(d1 / d2, -0.2 * y, 0.2 * y)
        if np.max(np.abs(cand - x)) < 1e-13:
            x = cand
            break
        x = cand
    return c, amp, x


def coshpsi(c, amp, p, N, x):
    k = int(np.floor(p / 2)); sg = (-1) ** k
    z = -1j * x / N
    return sg * (ev(c, z ** 2) - np.exp(-1j * np.pi * p / 2) * (x / N) ** p) / amp


def uv(w):
    # w = cosh(u+iv), Im w > 0:  cosh u = (|w+1|+|w-1|)/2,  v = atan2(Im w/sinh u, Re w/cosh u)
    cu = (np.abs(w + 1) + np.abs(w - 1)) / 2
    u = np.arccosh(np.maximum(cu, 1))
    return u, np.arctan2(w.imag / np.sinh(u), w.real / np.cosh(u))


if __name__ == "__main__":
    m = 24; N = 2 * m
    xs = np.linspace(0.02, 14, 1500)
    print("Family I (extremal), m =", m)
    for p in (0.3, 0.5, 1.0, 1.5, 1.9, 2.5, 3.0, 3.7, 4.5, 5.0):
        s = np.sin(np.pi * p / 2)
        c, E, alt = solve(p, m, m + 1)
        E = abs(E)
        k = int(np.floor(p / 2)); sg = (-1) ** k
        # sign pattern eps_j = sigma (-1)^j a_j of the power coefficients (low order ones are stable)
        a = Ch.Chebyshev(c, domain=[0, 1]).convert(kind=np.polynomial.Polynomial).coef
        eps = [int(q) for q in np.sign(sg * (-1.0) ** np.arange(len(a)) * a)[:9]]
        w = coshpsi(c, E, p, N, xs)
        u, v = uv(w)
        eq = np.max(np.abs(np.sin(v) * np.sinh(u) * (E * N ** p / abs(s)) / xs ** p - 1))
        gaps = np.diff(alt[: 8]) * N
        print(f"p={p}: N^pE={E*N**p:.6f} L0~{E*N**p/abs(s):.5f}; min dv/dx={np.min(np.diff(v))/(xs[1]-xs[0]):.2e};"
              f" v(14)-pi={v[-1]-np.pi:.1e}; EQ err={eq:.1e}; eps_j={eps}")
        print("      x_k-pi(k-1), k=1..7:", np.round(alt[1:8] * N - np.pi * np.arange(0, 7), 4), " gaps:", np.round(gaps, 4))
    print("Family II, L = r L_0")
    for p in (0.5, 1.0, 1.5, 3.0, 3.7):
        s = np.sin(np.pi * p / 2)
        c, E, alt = solve(p, m, m + 1)
        lam0 = abs(E) * N ** p
        for r in (1.2, 1.5, 3.0):
            try:
                c2, M, alt2 = solve(p, m, m, M=r * lam0 / N ** p)
            except RuntimeError as err:
                print("  ", err); continue
            w = coshpsi(c2, M, p, N, xs)
            u, v = uv(w)
            i = np.argmax(v)
            ncross = np.sum(np.diff(np.sign(v - np.pi / 2)) != 0)
            print(f"p={p} r={r}: max v={v[i]:.3f} at x={xs[i]:.2f}; v(14)={v[-1]:.1e}; crossings of pi/2: {ncross};"
                  f" sign changes of v': {np.sum(np.diff(np.sign(np.diff(v)))!=0)}; y_j-pi(j-1), j=1..6: {np.round(alt2[1:7]*N-np.pi*np.arange(0,6),3)}")
