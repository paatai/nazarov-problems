# Curated by Paata Ivanisvili
"""End-to-end test in floating point (evidence only): random f on R^m; left side E f^3 L f - lam E f^4 by exact Gauss-Hermite quadrature of the polynomial,
right side sum <X, G> with G_q(T_a,T_b) computed directly from Lemma 1 as polynomials in (x,y): U_q, the projection pr built from E_+ and E_-, Fischer product."""
import json, itertools, sys
import numpy as np
from fractions import Fraction as Fr
from math import factorial as fac, comb
from numpy.polynomial.hermite_e import hermeval, hermegauss
rng = np.random.default_rng(4)
def symt(j, m):
    T = rng.normal(size=(m,) * j)
    return T if j < 2 else sum(np.transpose(T, p) for p in itertools.permutations(range(j))) / fac(j)
def poly(S, A, B, m):                                   # tensor -> dict {(exponents of x, exponents of y): coefficient}
    P = {}
    for idx in itertools.product(range(m), repeat=A + B):
        e = tuple(idx[:A].count(k) for k in range(m)) + tuple(idx[A:].count(k) for k in range(m)); P[e] = P.get(e, 0.0) + S[idx]
    return P
def Ep(P, m, s):                                        # s=+1: x.d/dy ; s=-1: y.d/dx
    R = {}
    for e, c in P.items():
        for k in range(m):
            i, o = (k, m + k) if s > 0 else (m + k, k)
            if e[o]:
                g = list(e); g[o] -= 1; g[i] += 1; g = tuple(g); R[g] = R.get(g, 0.0) + c * e[o]
    return R
def fischer(P, R): return sum(c * R.get(e, 0.0) * np.prod([float(fac(k)) for k in e]) for e, c in P.items())
def test(fn, m):
    J = json.load(open(fn)); d, D = J['window']; lam = float(Fr(J['lambda'])); f = {j: symt(j, m) / fac(j) ** .5 for j in range(d, D + 1)}
    x, w = hermegauss(2 * D + 1); w = w / w.sum(); H = [hermeval(x, [0] * n + [1]) for n in range(D + 1)]; F = 0; LF = 0; W = w
    for k in range(1, m): W = np.multiply.outer(W, w)
    for j in f:
        v = 0
        for idx in itertools.product(range(m), repeat=j):
            u = H[idx.count(0)]
            for k in range(1, m): u = np.multiply.outer(u, H[idx.count(k)])
            v = v + f[j][idx] * u
        F = F + v; LF = LF + j * v
    left = float((F ** 3 * (LF - lam * F) * W).sum()); right = 0.0; low = 0.0
    for bl in J['blocks']:
        q = bl['q']; al = bl['index']; N = bl['K'] - 2 * q; V = []
        for i, j, r in al:
            A, B = i - r, j - r; P = poly(np.tensordot(f[i], f[j], axes=(list(range(r)), list(range(r)))) if r else np.multiply.outer(f[i], f[j]), A, B, m)
            for k in range(B - q): P = Ep(P, m, 1)
            P = {e: c / fac(B - q) for e, c in P.items()}   # U_q
            tot = dict(P); up = P; co = 1.0
            for k in range(1, q + 1):                       # pr = sum (-1)^k/(k!(N+2)_k) E_-^k E_+^k
                up = Ep(up, m, 1); co *= -1.0 / (k * (N + 1 + k)); dn = up
                for _ in range(k): dn = Ep(dn, m, -1)
                for e, c in dn.items(): tot[e] = tot.get(e, 0.0) + co * c
            V.append(tot)
        G = np.array([[fischer(a, b) for b in V] for a in V]) / fac(N); X = np.array([[float(Fr(bl['X'][max(a, b)][min(a, b)])) for b in range(len(al))] for a in range(len(al))])
        right += (X * G).sum()
    print('%-22s m = %d   E f^3 L f - lam E f^4 = %.10e   certificate side = %.10e   relative difference %.1e' % (fn, m, left, right, abs(left - right) / abs(left)))
if __name__ == '__main__':
    for fn, m in (('cert_1_3_23-25.json', 2), ('cert_1_3_23-25.json', 3), ('cert_2_4_44-25.json', 2), ('cert_2_4_44-25.json', 3), ('cert_1_5_89-100.json', 2), ('cert_3_5_257-100.json', 2), ('cert_4_6_84-25.json', 2), ('cert_5_7_41-10.json', 2)): test(fn, m)
