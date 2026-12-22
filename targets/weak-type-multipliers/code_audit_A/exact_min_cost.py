# Curated by Paata Ivanisvili
"""Audit A of N026: the key lemma tested with the EXACT minimal cost function, in rational arithmetic (independent of code_A).

Coordinates p = (1-psi-phi)/2, q = (1-psi+phi)/2.  For a finite dyadic tree of weights and a set T of leaves let g_J(p,q) be the
minimal <|phi|w>_J over +-1 strategies (with waiting steps) that reach psi >= 1 on T in J.  The report proves
   g_J = m_J |q-p| if p <= 0 or q <= 0;  g_J is homogeneous of degree one, and on p,q > 0 it is convex.
Hence on p+q = 1 it is a convex piecewise linear function c_J of theta = q/(p+q), and c_J is the lower convex hull of
   (0, m_J), (1, m_J) and of all values of axis-parallel splits (g_{J+}(P_+)+g_{J-}(P_-))/2, p_+ = p_- or q_+ = q_-.
The epigraph of an infimal convolution of piecewise linear convex functions is the Minkowski sum, so finitely many vertices
suffice: c_J can be computed exactly.

Test 1  Lemma 5: g_J((P_+ + P_-)/2) <= (g_{J+}(P_+)+g_{J-}(P_-))/2 for (p_+-p_-)(q_+-q_-) <= 0, random and special positions.
Test 2  end to end: random tree, phi, |eps_J| <= 1, psi; T = {psi >= 1}: g_I(P_I) <= <|phi|w>; local search for the worst ratio.
Test 3  power of test 1: positions with (p_+-p_-)(q_+-q_-) > 0 (multiplier |eps| > 1) must give violations.
usage: python3 exact_min_cost.py [number of trees] [seed]
"""
import random, sys
from flint import fmpq

Z, ONE, H = fmpq(0), fmpq(1), fmpq(1, 2)


def hull(pts):
    pts = sorted(set(pts))
    best = []
    for x, y in pts:
        if best and best[-1][0] == x:
            continue                                    # sorted by y: the first is the lowest
        while len(best) >= 2:
            (x1, y1), (x2, y2) = best[-2], best[-1]
            if (y2 - y1) * (x - x1) >= (y - y1) * (x2 - x1):
                best.pop()
            else:
                break
        best.append((x, y))
    return best


class Node:
    """w: mean, m: minimum, c: vertices (theta, value) of the convex piecewise linear function c_J"""

    def __init__(self, w=None, inT=None, kids=None):
        self.kids = kids
        if kids is None:
            self.w = self.m = w
            self.c = [(Z, w), (ONE, w)] if inT else [(Z, w), (H, Z), (ONE, w)]
            return
        a, b = kids
        self.w, self.m = (a.w + b.w) / 2, min(a.m, b.m)
        pts = [(Z, self.m), (ONE, self.m)]
        for th, v in a.c:
            for th2, v2 in b.c:
                if th > 0 and th2 > 0:                  # horizontal split, both scaled to q = 1
                    r = ((1 - th) / th + (1 - th2) / th2) / 2
                    k = (v / th + v2 / th2) / 2
                    pts.append((1 / (1 + r), k / (1 + r)))
                if th < 1 and th2 < 1:                  # vertical split, both scaled to p = 1
                    s = (th / (1 - th) + th2 / (1 - th2)) / 2
                    k = (v / (1 - th) + v2 / (1 - th2)) / 2
                    pts.append((s / (1 + s), k / (1 + s)))
        self.c = hull(pts)

    def g(self, p, q):
        if p <= 0 or q <= 0:
            return self.m * abs(q - p)
        s = p + q
        th = q / s
        c = self.c
        for i in range(len(c) - 1):
            if th <= c[i + 1][0]:
                (x0, y0), (x1, y1) = c[i], c[i + 1]
                return s * (y0 + (y1 - y0) * (th - x0) / (x1 - x0))
        raise AssertionError


def rtree(depth, rnd, wts):
    if depth == 0:
        return Node(rnd.choice(wts), rnd.random() < .5)
    return Node(kids=(rtree(depth - 1, rnd, wts), rtree(depth - 1, rnd, wts)))


def rpt(rnd):
    r = rnd.random()
    x, y = fmpq(rnd.randint(1, 60), 12), fmpq(rnd.randint(1, 60), 12)
    if r < .55:
        return x, y
    if r < .7:
        return rnd.choice(((Z, y), (x, Z)))
    if r < .8:
        return -x, -y
    return rnd.choice(((-x, y), (x, -y)))


def test1(ntrees, rnd, per=60):
    n = eq = viol = 0
    pviol = pn = 0
    worst = None
    for _ in range(ntrees):
        wts = [fmpq(rnd.randint(1, 40), rnd.randint(1, 8)) for _ in range(4)]
        T = rtree(rnd.choice((1, 2, 2, 3)), rnd, wts)
        a, b = T.kids
        for _ in range(per):
            P, R = rpt(rnd), rpt(rnd)
            if rnd.random() < .15:                      # scaled copies of the same position
                s = fmpq(rnd.randint(1, 20), 7)
                R = (P[0] * s, P[1] * s)
            pr = (P[0] - R[0]) * (P[1] - R[1])
            val = (a.g(*P) + b.g(*R)) / 2 - T.g((P[0] + R[0]) / 2, (P[1] + R[1]) / 2)
            if pr <= 0:
                n += 1
                eq += (val == 0)
                viol += (val < 0)
                worst = val if worst is None or val < worst else worst
            else:
                pn += 1
                pviol += (val < 0)
    print('Test 1: %d trees, %d admissible pairs (P_+,P_-): violations %d, equality %d, minimum of rhs-lhs: %s' % (ntrees, n, viol, eq, worst))
    print('Test 3: %d pairs with (p_+-p_-)(q_+-q_-) > 0 (not admissible): violations %d (must be > 0)' % (pn, pviol))
    assert viol == 0 and pviol > 0


def strategy_cost(depth, W, phi, eps, y0):
    """leaves in order; returns T-flags, cost, (p,q) of the root"""
    N = 1 << depth
    x = [Z] * (2 * N)
    for i in range(N):
        x[N + i] = phi[i]
    for i in range(N - 1, 0, -1):
        x[i] = (x[2 * i] + x[2 * i + 1]) / 2
    y = [Z] * (2 * N)
    y[1] = y0
    for i in range(1, N):
        d = (x[2 * i] - x[2 * i + 1]) / 2 * eps[i]
        y[2 * i], y[2 * i + 1] = y[i] + d, y[i] - d
    flags = [y[N + i] >= 1 for i in range(N)]
    cost = sum(abs(phi[i]) * W[i] for i in range(N)) / N
    return flags, cost, ((1 - y0 - x[1]) / 2, (1 - y0 + x[1]) / 2)


def build(depth, W, flags):
    lev = [Node(W[i], flags[i]) for i in range(1 << depth)]
    while len(lev) > 1:
        lev = [Node(kids=(lev[2 * i], lev[2 * i + 1])) for i in range(len(lev) // 2)]
    return lev[0]


def test2(nruns, rnd, steps=60):
    best = None
    n = nontriv = 0
    for _ in range(nruns):
        depth = rnd.choice((1, 2, 2, 3))
        N = 1 << depth
        W = [fmpq(rnd.randint(1, 24), rnd.choice((1, 2, 4))) for _ in range(N)]
        phi = [fmpq(rnd.randint(-24, 24), 8) for _ in range(N)]
        eps = [fmpq(rnd.randint(-6, 6), 6) for _ in range(N)]
        y0 = rnd.choice((Z, fmpq(-1, 2), fmpq(-1), fmpq(1, 2)))
        cur = None
        for st in range(steps):
            phi2, eps2 = list(phi), list(eps)
            if st:
                k = rnd.randrange(N)
                if rnd.random() < .6:
                    phi2[k] = phi2[k] + fmpq(rnd.randint(-6, 6), rnd.choice((8, 16, 64)))
                else:
                    eps2[k] = max(-ONE, min(ONE, eps2[k] + fmpq(rnd.randint(-6, 6), rnd.choice((6, 12, 48)))))
            fl, cost, P = strategy_cost(depth, W, phi2, eps2, y0)
            n += 1
            if not any(fl) or cost == 0:
                if st == 0:
                    break
                continue
            g = build(depth, W, fl).g(*P)
            assert g <= cost, (W, phi2, eps2, y0)
            if g == 0:
                continue
            nontriv += 1
            r = cost / g
            if cur is None or r <= cur:
                cur, phi, eps = r, phi2, eps2
        if cur is not None and (best is None or cur < best):
            best = cur
    print('Test 2: %d strategies with |eps| <= 1 (%d with cost, minimal cost > 0): always minimal +-1 cost <= cost; smallest ratio found %s = %.6f'
          % (n, nontriv, best, float(best)))


if __name__ == '__main__':
    nt = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 26)
    test1(nt, rnd)
    test2(nt, rnd)
    print('ALL CHECKS PASSED')
