# Independent solver for the mode-4 equation T_G a = 0 (Sections 5, 6, 8, 9 of constructor_A.md); nothing is taken from code_A.
# Method: the first-kind equation  int_0^P k_G(P^2-v^2;v) a(v) T_4(v/P) dv / sqrt(P^2-v^2) = 0  is collocated directly;
# a is a polynomial of degree m-1 on each panel, on the first panel an even polynomial with prescribed a(0), a''(0)/2.
# Quadrature: v on [0, P/2], and s with P^2 - v^2 = sinh(s)^2 on the rest, both split at the panel boundaries.
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander

m = 14
xg, wg = leggauss(24)


def T4(x):
    return 8 * x ** 4 - 8 * x ** 2 + 1


class Body:
    """G, G', G'' on [0, v_c) as functions; brk = breakpoints that the panels must respect"""

    def __init__(self, G, G1, G2):
        self.G, self.G1, self.G2 = G, G1, G2

    def k(self, r, v):
        g, g1, g2 = self.G(v), self.G1(v), self.G2(v)
        N = g - v * g1
        return (N + r * g2) / (g * g + r * (N * N + g1 * g1)) ** 1.5


def nodes(P, edges, top=None):
    """quadrature nodes and weights for f -> int_0^min(P,top) f(v) dv/sqrt(P^2-v^2), split at edges"""
    top = P if top is None else min(P, top)
    vs, ws = [], []
    e = np.array([x for x in edges if x < top - 1e-13] + [top])
    mid = min(P / 2, top)
    for a, b in zip(e[:-1], e[1:]):
        if a < mid:                                                          # in v
            bb = min(b, mid)
            v = a + (bb - a) * (xg + 1) / 2
            vs.append(v)
            ws.append(wg * (bb - a) / 2 / np.sqrt(P * P - v * v))
        if b > mid:                                                          # in s
            aa = max(a, mid)
            s1, s0 = np.arcsinh(np.sqrt((P - aa) * (P + aa))), np.arcsinh(np.sqrt(max((P - b) * (P + b), 0)))
            n = max(1, int(np.ceil((s1 - s0) / 1.0)))
            q = np.linspace(s0, s1, n + 1)
            for c, d in zip(q[:-1], q[1:]):
                s = c + (d - c) * (xg + 1) / 2
                v = np.sqrt((P - np.sinh(s)) * (P + np.sinh(s)))
                vs.append(v)
                ws.append(wg * (d - c) / 2 * np.cosh(s) / v)
    return np.concatenate(vs), np.concatenate(ws)


class Solution:
    """the two solutions with data (1,0), (0,1); coefficient array [panel, basis index, solution]"""

    def __init__(self, body, edges):
        self.edges = edges = np.asarray(edges, float)
        self.body = body
        n = len(edges) - 1
        self.co = np.zeros((n, m, 2))
        xc = np.cos(np.pi * (2 * np.arange(m) + 1) / (2 * m))                # collocation points: Chebyshev nodes
        # first panel: a = alpha0 + alpha1 v^2 + sum_{k>=2} c_k v^(2k)  in the variable y = v/edges[1]
        h = edges[1]
        mm = m
        P = h * np.sqrt((np.sort(xc) + 1) / 2)
        A = np.zeros((mm, mm + 2))
        for i, p in enumerate(P):
            v, w = nodes(p, edges)
            w = w * body.k(p * p - v * v, v) * T4(v / p) / p ** 4            # the equation is O(P^4) for free coefficients
            A[i] = w @ (v[:, None] / h) ** (2 * np.arange(mm + 2))
        self.first = np.zeros((mm + 2, 2))
        self.first[0, 0] = 1
        self.first[1, 1] = h * h
        sol = np.linalg.lstsq(A[:, 2:], -A[:, :2] @ self.first[:2], rcond=None)[0]
        self.first[2:] = sol
        for j in range(1, n):
            a, b = edges[j], edges[j + 1]
            P = a + (b - a) * (np.sort(xc) + 1) / 2
            D, rhs = np.zeros((m, m)), np.zeros((m, 2))
            for i, p in enumerate(P):
                v, w = nodes(p, edges[:j + 2])
                w = w * body.k(p * p - v * v, v) * T4(v / p)
                old = v < a
                rhs[i] = -w[old] @ self(v[old], upto=j)
                D[i] = w[~old] @ legvander(2 * (v[~old] - a) / (b - a) - 1, m - 1)
            self.co[j] = np.linalg.solve(D, rhs)

    def __call__(self, v, upto=None):
        v = np.asarray(v, float)
        j = np.clip(np.searchsorted(self.edges, v, side='right') - 1, 0, len(self.edges) - 2)
        out = np.zeros((v.size, 2))
        f = j == 0
        if f.any():
            out[f] = (v[f, None] / self.edges[1]) ** (2 * np.arange(len(self.first))) @ self.first
        for q in np.unique(j[~f]):
            i = j == q
            a, b = self.edges[q], self.edges[q + 1]
            out[i] = legvander(2 * (v[i] - a) / (b - a) - 1, m - 1) @ self.co[q]
        return out

    def integral(self, f, top=None):
        """int_0^top f(v) a(v) dv for both solutions"""
        tot = np.zeros(2)
        for a, b in zip(self.edges[:-1], self.edges[1:]):
            v = a + (b - a) * (xg + 1) / 2
            tot += (wg * (b - a) / 2 * f(v)) @ self(v)
        return tot
