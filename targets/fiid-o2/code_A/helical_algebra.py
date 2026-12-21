"""Exact integer checks of the algebra behind the helical columns (constructor_A.md, sections 2-3).

Group: Gamma = Z^2 x|_rho Z, (v,n)(w,m) = (v + rho^n w, n + m); tricosm rho = [[0,-1],[1,-1]], hexacosm rho = [[1,-1],[1,0]].
c = (w, 2), W_j := sum_{i<j} rho^{2i} w, so c^j = (W_j, 2j).  Columns kappa(v, eps) = (v, eps) <c>, eps in {0, 1},
positions y_{v,eps}(j) = (v, eps) c^j = (v + rho^eps W_j, eps + 2j).

Checked here (all exact, on boxes of parameters):
 (H0) I + rho^2 + rho^4 = 0, hence c^3 = t^6 = (0, 6) for every c = (w, 2); t^6 central.
 (H1) every g in Gamma is (v, eps) c^j for exactly one (v, eps, j) (column decomposition, formula col_of).
 (H2) c^j s c^-j = ((I - rho^m) W_j + rho^{2j} v_s, m) for s = (v_s, m), and it is 3-periodic in j.
 (H3) edge rules for j in 3Z and odd a = (w_a, h), eta0 = (h-1)/2, eta1 = (h+1)/2:
        y_{v,0}(j) a = y_{v + A0, 1}(j + eta0),  A0 = w_a - rho W_{eta0},
        y_{u,1}(j) a = y_{u + A1, 0}(j + eta1),  A1 = rho w_a - W_{eta1}.
 (H4) Delta := A0 + A1 equals (I + rho) u - w where (u, 1) = a c^{-eta0}; (Delta, 0) = a c^-eta0 a c^-eta1;
      Delta = 0 iff (a c^{-eta0})^2 = c.
 (H5) hexacosm: (I + rho) Z^2 = {(x, y) : x + y = 0 mod 3}; if w is outside it then Delta != 0 for every odd a
      (checked on a box; the proof is one line).
 (H6) the conjugation formula y(j)^-1 y'(j) = c^-j g c^j depends only on j mod 3 (for the pair and bridge offsets).
 (H7) generation of the hexacosm example S = {(e1 t^3)^{+-1}, (e1 t^2)^{+-1}}, and its Delta values.
 (H8) phase parities: pi_eps(r) for R_c^(r) = {{g, gc} : h(g) - r = 0, 1 (mod 4)} on helical columns, by direct
      evaluation of the definition on points (not by the formula), and the active/passive pattern.

Usage: python3 helical_algebra.py
"""

import itertools

RHOS = {'tri': ((0, -1), (1, -1)), 'hex': ((1, -1), (1, 0))}


def mat_mul(M, N):
    return ((M[0][0] * N[0][0] + M[0][1] * N[1][0], M[0][0] * N[0][1] + M[0][1] * N[1][1]),
            (M[1][0] * N[0][0] + M[1][1] * N[1][0], M[1][0] * N[0][1] + M[1][1] * N[1][1]))


def apply(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def add(v, w):
    return (v[0] + w[0], v[1] + w[1])


def sub(v, w):
    return (v[0] - w[0], v[1] - w[1])


def neg(v):
    return (-v[0], -v[1])


class Group:
    def __init__(self, name):
        P = [((1, 0), (0, 1))]
        while True:
            Q = mat_mul(P[-1], RHOS[name])
            if Q == P[0]:
                break
            P.append(Q)
        self.P, self.o, self.name = P, len(P), name

    def R(self, k):
        return self.P[k % self.o]

    def mul(self, g, k):
        (v, n), (w, m) = g, k
        return (add(v, apply(self.R(n), w)), n + m)

    def inv(self, g):
        (v, n) = g
        return (neg(apply(self.R(-n), v)), -n)

    def pow(self, g, k):
        r = ((0, 0), 0)
        b = g if k >= 0 else self.inv(g)
        for _ in range(abs(k)):
            r = self.mul(r, b)
        return r


def W(G, w, j):
    """W_j with c^j = (W_j, 2j), for every integer j."""
    return G.pow(((w), 2), j)[0]


def ypos(G, w, v, eps, j):
    return G.mul((v, eps), G.pow((w, 2), j))


def col_of(G, w, g):
    (x, n) = g
    eps = n % 2
    j = (n - eps) // 2
    return (sub(x, apply(G.R(eps), W(G, w, j))), eps, j)


def in_IplusRho(G, x):
    """membership in (I + rho) Z^2 (exact: solve the 2x2 system)."""
    M = ((1 + G.R(1)[0][0], G.R(1)[0][1]), (G.R(1)[1][0], 1 + G.R(1)[1][1]))
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    a = M[1][1] * x[0] - M[0][1] * x[1]
    b = -M[1][0] * x[0] + M[0][0] * x[1]
    return a % det == 0 and b % det == 0


def offsets(G, w, a):
    (wa, h) = a
    e0, e1 = (h - 1) // 2, (h + 1) // 2
    A0 = sub(wa, apply(G.R(1), W(G, w, e0)))
    A1 = sub(apply(G.R(1), wa), W(G, w, e1))
    return A0, A1, add(A0, A1), e0, e1


def phase_rung_lower(r, g):
    """True iff g is the lower end of its R_c^(r)-rung."""
    return (g[1] - r) % 4 in (0, 1)


def main():
    bad = 0
    box = range(-3, 4)
    for name in ('tri', 'hex'):
        G = Group(name)
        # (H0)
        S3 = add(add(apply(G.R(0), (1, 0)), apply(G.R(2), (1, 0))), apply(G.R(4), (1, 0)))
        S3b = add(add(apply(G.R(0), (0, 1)), apply(G.R(2), (0, 1))), apply(G.R(4), (0, 1)))
        bad += (S3 != (0, 0)) + (S3b != (0, 0))
        t6 = ((0, 0), 6)
        for w in itertools.product(box, box):
            c = (w, 2)
            bad += G.pow(c, 3) != t6
        for g in [((x, y), n) for x in box for y in box for n in range(-7, 8)]:
            bad += G.mul(g, t6) != G.mul(t6, g)
        # (H1), (H2), (H6)
        cnt = 0
        for w in [(1, 0), (0, 1), (2, -1), (1, 1), (-3, 2), (0, 0)]:
            for g in [((x, y), n) for x in box for y in box for n in range(-9, 10)]:
                v, eps, j = col_of(G, w, g)
                bad += ypos(G, w, v, eps, j) != g
                cnt += 1
            for s in [((1, 0), 3), ((0, 1), -3), ((2, 1), 5), ((1, -1), 2), ((0, 0), 1), ((1, 2), 4), ((1, 0), 0)]:
                (vs, m) = s
                for j in range(-7, 8):
                    cj = G.pow((w, 2), j)
                    lhs = G.mul(G.mul(cj, s), G.inv(cj))
                    Wj = W(G, w, j)
                    rhs = (add(sub(Wj, apply(G.R(m), Wj)), apply(G.R(2 * j), vs)), m)
                    bad += lhs != rhs
                    cj3 = G.pow((w, 2), j + 3)
                    bad += G.mul(G.mul(cj3, s), G.inv(cj3)) != lhs
                for j in range(-7, 8):
                    cj = G.pow((w, 2), j)
                    cj3 = G.pow((w, 2), j + 3)
                    bad += G.mul(G.mul(G.inv(cj), s), cj) != G.mul(G.mul(G.inv(cj3), s), cj3)
        print('%s: (H0)-(H2), (H6): %d column decompositions checked' % (name, cnt))
        # (H3), (H4)
        nH3 = 0
        for w in itertools.product(range(-2, 3), range(-2, 3)):
            for wa in itertools.product(range(-2, 3), range(-2, 3)):
                for h in (-7, -5, -3, -1, 1, 3, 5, 7):
                    a = (wa, h)
                    A0, A1, D, e0, e1 = offsets(G, w, a)
                    for v in [(0, 0), (2, -1), (-3, 4)]:
                        for j in (-6, -3, 0, 3, 6):
                            bad += G.mul(ypos(G, w, v, 0, j), a) != ypos(G, w, add(v, A0), 1, j + e0)
                            bad += G.mul(ypos(G, w, v, 1, j), a) != ypos(G, w, add(v, A1), 0, j + e1)
                            nH3 += 2
                    b = G.mul(a, G.pow((w, 2), -e0))
                    bad += b[1] != 1
                    u = b[0]
                    bad += D != sub(add(u, apply(G.R(1), u)), w)
                    bad += G.mul(G.mul(G.mul(a, G.pow((w, 2), -e0)), a), G.pow((w, 2), -e1)) != (D, 0)
                    bad += (D == (0, 0)) != (G.mul(b, b) == (w, 2))
                    if name == 'hex' and not in_IplusRho(G, w):
                        bad += D == (0, 0)
                        bad += in_IplusRho(G, D)
        print('%s: (H3) %d edge-rule instances, (H4)-(H5) checked' % (name, nH3))
        # (H5) description of (I + rho) Z^2 in the hexacosm
        if name == 'hex':
            for x in itertools.product(range(-6, 7), range(-6, 7)):
                bad += in_IplusRho(G, x) != ((x[0] + x[1]) % 3 == 0)
        # (H8) parities by direct evaluation
        for w in [(1, 0), (0, 1), (2, -1)]:
            for r in range(4):
                for eps in (0, 1):
                    par = set()
                    for v in [(0, 0), (1, 2)]:
                        for j in range(-6, 7):
                            g = ypos(G, w, v, eps, j)
                            if phase_rung_lower(r, g):
                                par.add(j % 2)
                    bad += len(par) != 1
                    pi = par.pop()
                    formula = ((r + 1) // 2) % 2 if eps == 0 else (r // 2) % 2
                    bad += pi != formula
    # (H7) the hexacosm example
    G = Group('hex')
    a, c = ((1, 0), 3), ((1, 0), 2)
    gens = [a, G.inv(a), c, G.inv(c)]
    # words: g = c a^-1 ... as in audit_hostile_D item 11, recomputed
    g = G.mul(c, G.inv(a))
    g3 = G.pow(g, 3)
    ag3 = G.mul(a, g3)
    conj = G.mul(G.mul(g, ((1, 0), 0)), G.inv(g))
    print('hex example: c a^-1 =', g, ' (c a^-1)^3 =', g3, ' a (c a^-1)^3 =', ag3, ' g e1 g^-1 =', conj)
    bad += g[1] != -1
    bad += ag3 != ((-1, 0), 0)
    # e1 in <S>, then e2 = -(g e1 g^-1) in <S>, and t = (x, 1) with x known
    e1 = G.inv(ag3)
    bad += e1 != ((1, 0), 0)
    bad += conj != ((0, -1), 0)
    tt = G.mul(G.inv(e1), G.mul(c, G.inv(a)))
    tt = G.inv(G.mul(c, G.inv(a)))  # (c a^-1)^-1 has t-exponent +1
    print('hex example: (c a^-1)^-1 =', tt, '(an element of t-exponent 1; with e1, e2 in <S> it gives t)')
    A0, A1, D, e0, e1_ = offsets(G, (1, 0), a)
    print('hex example: eta0=%d eta1=%d A0=%s A1=%s Delta=%s in (I+rho)Z^2: %s' % (e0, e1_, A0, A1, D, in_IplusRho(G, D)))
    bad += D == (0, 0)
    # also every odd a in a box, for c = e1 t^2
    for wa in itertools.product(range(-4, 5), range(-4, 5)):
        for h in range(-9, 10, 2):
            _, _, D, _, _ = offsets(G, (1, 0), (wa, h))
            bad += D == (0, 0)
    print('TOTAL bad =', bad)


if __name__ == '__main__':
    main()
