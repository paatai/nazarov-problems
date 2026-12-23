# Curated by Paata Ivanisvili
"""Floating-point sanity checks (EVIDENCE ONLY) of Lemmas 4.1-4.3 and of formula (10.1):
 - signs of the coefficients r_k,
 - number of zeros of g - c e in the plane slit along (-inf,0] (winding number along the boundary),
 - monotonicity of v along the boundary curve for the polynomial analogue.
Usage: python3 check_lemmas.py [p m]      (without arguments: the list of cases quoted in the report)
"""
import sys
import numpy as np
from mpmath import mp, mpf, floor
from remez_check import remez
from second_family import zolotarev

mp.dps = 40


def monomials(co, extra=None):
    """coefficients in t of sum co[k] T_k(2t-1)  (+ extra t^m)"""
    m = len([1 for k in range(len(co) - 1)])
    tot = [mpf(0)] * (m + 1)
    # recurrence for T_k(2t-1)
    T0, T1 = [mpf(1)], [mpf(-1), mpf(2)]
    polys = [T0, T1]
    for k in range(2, m):
        a = polys[-1]
        b = polys[-2]
        c = [mpf(0)] * (k + 1)
        for i, v in enumerate(a):
            c[i] += -2 * v
            c[i + 1] += 4 * v
        for i, v in enumerate(b):
            c[i] -= v
        polys.append(c)
    for k in range(m):
        for i, v in enumerate(polys[k]):
            tot[i] += co[k] * v
    if extra is not None:
        tot[m] += extra
        return tot
    return tot[:m]


def count(r, al, e, c, R0=50.0, N=40000):
    """winding number of g - c e along the boundary of the slit disc"""
    r = np.array([complex(v) for v in r])
    g = lambda mod, arg: np.polyval(r[::-1], mod * np.exp(1j * arg)) - mod ** al * np.exp(1j * al * arg) - c * e
    th = np.linspace(-np.pi, np.pi, N)
    y = np.concatenate([[0], np.logspace(-40, np.log10(R0), N)])
    path = np.concatenate([g(R0, th), g(y[::-1], np.pi), g(y, -np.pi)])
    dphi = np.angle(path[1:] / path[:-1])
    return np.sum(dphi) / (2 * np.pi), np.max(np.abs(dphi))


CASES = [(0.5, 6), (1, 6), (1.5, 7), (3, 6), (3.7, 7), (5.3, 7)]
if len(sys.argv) == 3:
    CASES = [(sys.argv[1], int(sys.argv[2]))]
for p, m in CASES:
    p = mpf(p)
    al = p / 2
    ia = int(floor(al))
    sigma = (-1) ** ia
    E, ref, co, err = remez(al, m)
    r = monomials(co)
    pat = [int(mp.sign(sigma * (-1) ** k * r[k])) for k in range(m + 1)]
    cnt = [count(r, float(al), float(E), c) for c in (-0.9, 0.0, 0.7)]
    print(f"p={mp.nstr(p,3)}, m={m}, best approximation: sigma(-1)^k r_k signs {pat} ([alpha]={ia}); zeros in the slit plane: {[round(float(a),6) for a,b in cnt]} (expected {m+1})")
    Es = 2 * remez(al, m - 1)[0] * mpf(2 * m) ** p          # Lemma 4.3 needs e > E_{2m-2}
    sg, E1, ref1, R1, co1, c1 = zolotarev(p, Es, m)
    r1 = monomials(co1, extra=c1)
    pat1 = [int(mp.sign(sigma * (-1) ** k * r1[k])) for k in range(m + 1)]
    cnt1 = [count(r1, float(al), float(E1), c) for c in (-0.9, 0.0, 0.7)]
    print(f"      prescribed error 2 x E_(2m-2): {len(ref1)} alternation points; signs {pat1}; zeros in the slit plane: {[round(float(a),6) for a,b in cnt1]} (expected {m})")
    # v along the boundary: arg of cosh(u+iv) and v itself
    y = np.logspace(-6, 0.5, 2000)
    G = float(sigma) * (np.polyval([float(v) for v in r[::-1]], -y) - y ** float(al) * np.exp(1j * np.pi * float(al))) / float(E)
    w = np.arccos(G.astype(complex))
    a = np.where(w.imag > 0, w.real, -w.real)
    a = np.where(a < 0, a + 2 * np.pi, a)
    print(f"      Re Theta on the slit increasing from 0 to pi: {bool(np.all(np.diff(a) > 0))}, range [{a[0]:.2e}, {a[-1]:.6f}]")
