# Curated by Paata Ivanisvili
"""Point 4.  Two blocks with the SAME gaps 1 and 1+(1-b)/2:
 A  block of Proposition 3.2 with r=2 (one run of L per period, one additional frequency with coefficient 0);
 A' the same, but the additional frequency gets the coefficient g*(-1)^{ir} c_i with g=1 instead of 0;
 B  half jumps: two runs of L/2 per period, second run shifted by theta=(1-b)/2 and multiplied by the phase
    e(theta/2), which makes the block good near tau=0.
J_left, J_right = integral of (|h| - cut*|D_n|)_+ over tau in [0,1/2] and in [1/2,1]."""
from fractions import Fraction as F
import cmath
import math
import numpy as np
from check_block import coeffs, direct
from growth import snodes, ints


def e(x):
    return cmath.exp(2j * math.pi * float(x))


def lists(L, n, b):
    c = coeffs(n)
    A, A1, B = [], [], []
    PA = L + 2 - b
    PB = L + 1 - b
    th = (1 - b) / 2
    for i in range(4 * n - 3):
        for l in range(L):
            A.append((i * PA + l, float((-1) ** l * c[i])))
        A1 += A[-L:]
        if i < 4 * n - 4:
            x = i * PA + L - 1 + (3 - b) / 2
            A.append((x, 0.))
            A1.append((x, float(c[i])))
        for l in range(L // 2):
            B.append((i * PB + l, float((-1) ** (i + l) * c[i])))
        for l in range(L // 2):
            B.append((i * PB + L // 2 + th + l, float((-1) ** (i + l + L // 2) * c[i]) * e(th / 2)))
    for X in (A, A1, B):
        fr = [x for x, _ in X]
        g = {q - p for p, q in zip(fr, fr[1:])}
        assert g == {F(1), 1 + (1 - b) / 2}, g
    return (A, PA), (A1, PA), (B, PB)


def J(X, P, n, b, cut):
    fr = np.array([float(x) for x, a in X])
    co = np.array([a for x, a in X], complex)
    G = 2 * int(12 * (fr[-1] + 10))
    tau = (np.arange(G) + .5) / G
    h = np.abs(direct(fr, co, tau - .5))
    y = float(P) * tau + float(b) / 2
    D = np.abs(np.exp(2j * np.pi * np.outer(y, np.arange(n))).sum(1)) ** 4 / n**3
    w = np.maximum(h - cut * D, 0)
    return w[tau < .5].sum() / G, w[tau > .5].sum() / G


def halfjump_large(k, al):
    """J_left, J_right of block B for L=2^k, b=al/k, n=ceil(k/al^2) from |h| = |D_n||E_B|, all lattice points m summed"""
    L, b, n = 2**k, al / k, math.ceil(k / al**2)
    lam, th = L // 2, (1 - b) / 2
    P = L + 1 - b
    s, w, D = snodes(n)
    out = []
    for side in (0, 1):
        tot = 0.
        for a in range(0, L // 2 + 1, 2000):
            m = np.arange(a, min(a + 2000, L // 2 + 1), dtype=float)[:, None]
            q = m + s - b / 2                                 # P*tau (left) or P*sigma (right)
            ok = (q > 0) & (q <= P / 2)
            t = np.where(ok, q / P, .25)
            lt = (q - (1 - b) * t) / 2                         # Lambda*tau or Lambda*sigma
            if side == 0:
                f = np.abs(1 + np.exp(2j * np.pi * (lt + th * t)))
            else:
                f = np.abs(1 + np.exp(2j * np.pi * (th - lt - th * t)))
            aE = np.abs(np.sin(np.pi * lt)) / np.sin(np.pi * t) * f
            tot += ((D * np.maximum(aE - math.pi, 0) * ok) @ w).sum() / P
        out.append(tot)
    return out


print("direct sums over the lists (b=1/8, n=16, cut=pi; for A' cut=pi+1)")
print("  L | A : J_left  J_right | A': J_left  J_right | B : J_left  J_right | (2/(3 pi)) log L")
for L in (8, 16, 32, 64):
    (A, PA), (A1, PA), (B, PB) = lists(L, 16, F(1, 8))
    a, a1, b_ = J(A, PA, 16, F(1, 8), math.pi), J(A1, PA, 16, F(1, 8), math.pi + 1), J(B, PB, 16, F(1, 8), math.pi)
    print("%3d |    %.4f  %.4f  |    %.4f  %.4f  |    %.4f  %.4f  | %.4f" % (L, *a, *a1, *b_, 2 / (3 * math.pi) * math.log(L)))
print()
print("L=2^k, b=alpha/k, n=ceil(k/alpha^2), alpha=1/4: J_left, J_right of B; int|v|/2 of A (r=2); slope of J_right(B) in log L; predicted 2/(3pi)=%.4f" % (2 / (3 * math.pi)))
old = None
for k in (4, 6, 8, 10, 12, 14, 16):
    l, r = halfjump_large(k, .25)
    A = ints(2**k, 2, math.ceil(k * 16), .25 / k)[1] / 2
    print("k=%2d  B: %.4f  %.4f   A: %.4f   slope %s" % (k, l, r, A, "" if old is None else "%.4f" % ((r - old) / (2 * math.log(2)))))
    old = r
