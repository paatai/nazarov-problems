# Curated by Paata Ivanisvili
# RIGOROUS sign of tr I(nu) for N-fold products of nu_1 = theta (2 pi)^{-j/2} sum_{|S|=j} 1_I^{(x)S} dH^j over ALL coordinate j-planes of R^k (overlapping planes, small codimension).
# s=jN, d=kN, theta = 1/(C(k,j) g0^j).  E = theta sum_l C(j,l)C(k-j,j-l) Ah^l (wh G)^{j-l};  A = same sum with l Ah^{l-1} al (wh G)^{j-l} + (j-l) Ah^l (wh G)^{j-l-1} be.
# NOTE: the maximum condition is certified separately by max_overlap_check.py (Lemma O of the report).
import sys, time
from math import comb
from rigorous_trace import *
class Ov(Ex):
    def __init__(s, j, k, N, q): Ex.__init__(s, j, comb(k, j), N, q); s.k = k; s.L = [(l, comb(j, l) * comb(k - j, j - l)) for l in range(max(0, 2 * j - k), j + 1)]
    def integrand(s, v, an=False, tol=arb(2) ** -34):
        A = s.Ah(v, tol); wh, G, be = s.rest(v); j = s.j; B = wh * G; al = s.al(v); E = 0; D = 0
        for l, c in s.L:
            E = E + c * A ** l * B ** (j - l)
            if l: D = D + c * l * A ** (l - 1) * al * B ** (j - l)
            if l < j: D = D + c * (j - l) * A ** l * B ** (j - l - 1) * be
        return s.th * D * (s.th * E) ** (s.n - 1)
    def trace(s, v0, V=12, tol=arb(2) ** -26, Emax=1):
        n, j = s.n, s.j; e1 = arb(1).exp(); cA = s.th * sum(c * (l * 8 * s.b * phi(s.a) / s.g0 + (j - l) * 2 / e1) for l, c in s.L)
        small = 2 * n * Q(v0) * cA * arb(Emax) ** (n - 1)                  # on [0,v0]: E <= theta C(k,j) max(Ah,..)... bounded below by Emax (checked: E <= theta sum c_l B^{j-l} with |Ah|<=1)
        L = 2 * (s.b - s.a) / R2PI; K = j * n; KA = s.th * L ** (j - 1) * sum(c * (l * 4 * s.b / R2PI + (j - l) * 2 * L / e1) for l, c in s.L)
        big = 2 * n * KA * (s.th * s.m * L ** j) ** (n - 1) * arb(V) ** (1 - K) / (K - 1)
        val = acb.integral(s.integrand, acb(Q(v0)), acb(V), abs_tol=tol, rel_tol=tol, eval_limit=10 ** 6); mid = -2 * n * val.real
        return mid + arb(0, float((small + big).upper()) * 1.0000001 + 1e-300), mid, small, big
    def Esmall(s, v0):                                                  # upper bound of E on (0,v0]: Ah<=1, wh<=(2/g0)e^{-a^2/2v0^2}, G<=1
        B = 2 / s.g0 * (-(s.a / Q(v0)) ** 2 / 2).exp(); return s.th * sum(c * B ** (s.j - l) for l, c in s.L)
if __name__ == "__main__":
    from rational_q import FAM, qof
    for key in sys.argv[1:]:
        j, k, N = FAM[key]; q = qof(j, k); t0 = time.time(); e = Ov(j, k, N, q); v0 = Fraction(1, 10 ** 9)
        Em = e.Esmall(v0); T, mid, sm, bg = e.trace(v0, Emax=Em)
        print(f"s={j*N} d={k*N} (all coordinate {j}-planes of R^{k}, {N}-fold product, q={q}): a={float(e.a):.6f} b={float(e.b):.6f} g0={float(e.g0):.6f} theta={e.th.str(8)} theta<=1: {bool(e.th <= 1)}")
        print(f"   tr I/c in {T.str(12)}   NEGATIVE: {bool(T < 0)}   (middle part {mid.str(12)}, |[0,v0]| <= {float(sm.upper()):.2e}, |tail| <= {float(bg.upper()):.2e}; {time.time()-t0:.0f} s)", flush=True)
