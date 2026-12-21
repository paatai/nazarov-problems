"""Hostile audit D, item 3, 4, 8: exact checks of the group facts used in constructor_D.md.

  * associativity, inverses, (F1), (F2), t^3 / t^6 central, rho^3 = -I (hexacosm), directions d_n;
  * |det(rho - I)| (H_1), det(I + rho), index of (I + rho)Z^2, e_1 not in (I + rho)Z^2 (hexacosm);
  * psi_u is an automorphism with inverse psi_{-u}; psi_u(t^2) = ((I + rho)u, 2);
  * hexacosm remark: for every automorphism phi (A in GL_2(Z) with A rho = rho^{+-1} A, u in a box), the element of
    {phi(t^2), phi(t^-2)} with t-exponent 2 has translation part in (I + rho)Z^2;
  * Theorem B'' family 2: b a^i b = a^{2m'+i} for i = 3 - m' (mod 6) in the hexacosm, random a = (w, 1), b = (u, m').
Run: python3 check_algebra.py
"""
import itertools
import random

from gamma_group import Group, mmul, mvec, I2

random.seed(20261221)
bad = 0


def rnd(G, B=6, H=9):
    return (random.randint(-B, B), random.randint(-B, B), random.randint(-H, H))


for name in ('tri', 'hex'):
    G = Group(name)
    o = G.o
    rho = G.rho
    # associativity and inverses
    for _ in range(2000):
        a, b, c = rnd(G), rnd(G), rnd(G)
        bad += G.mul(G.mul(a, b), c) != G.mul(a, G.mul(b, c))
        bad += G.mul(a, G.inv(a)) != (0, 0, 0) or G.mul(G.inv(a), a) != (0, 0, 0)
    # (F1)
    for _ in range(2000):
        g = rnd(G)
        u = (random.randint(-5, 5), random.randint(-5, 5))
        lhs = G.mul(G.mul(G.inv(g), (u[0], u[1], 0)), g)
        w = mvec(G.rp(-g[2]), u)
        bad += lhs != (w[0], w[1], 0)
    # (F2)
    S = (0, 0)
    for r in range(o):
        S = (S[0] + G.rp(r)[0][0] + 0, S[1])
    tot = ((0, 0), (0, 0))
    for r in range(o):
        P = G.rp(r)
        tot = ((tot[0][0] + P[0][0], tot[0][1] + P[0][1]), (tot[1][0] + P[1][0], tot[1][1] + P[1][1]))
    bad += tot != ((0, 0), (0, 0))
    for _ in range(500):
        k = random.choice([x for x in range(-13, 14) if x % o != 0 and (o == 3 or x % 2 == 1 and x % 3 != 0)])
        w = (random.randint(-5, 5), random.randint(-5, 5), k)
        bad += G.pow(w, o) != (0, 0, k * o)
    # centrality
    cen = (0, 0, 3) if name == 'tri' else (0, 0, 6)
    for _ in range(500):
        g = rnd(G)
        bad += G.mul(cen, g) != G.mul(g, cen)
    if name == 'hex':
        bad += G.rp(3) != ((-1, 0), (0, -1))
    dirs = [mvec(G.rp(n), (1, 0)) for n in range(o)]
    # H_1, det(I + rho)
    detm = (rho[0][0] - 1) * (rho[1][1] - 1) - rho[0][1] * rho[1][0]
    detp = (rho[0][0] + 1) * (rho[1][1] + 1) - rho[0][1] * rho[1][0]
    print(name, 'directions d_n =', dirs, '| det(rho - I) =', detm, '| det(I + rho) =', detp)
    # psi_u automorphism: psi_u(v, n) = (v, 0)(u, 1)^n
    for _ in range(300):
        u = (random.randint(-4, 4), random.randint(-4, 4))
        tu = (u[0], u[1], 1)

        def psi(g, tu=tu):
            return G.mul((g[0], g[1], 0), G.pow(tu, g[2]))

        tmu = (-u[0], -u[1], 1)

        def psim(g, tmu=tmu):
            return G.mul((g[0], g[1], 0), G.pow(tmu, g[2]))

        for _ in range(5):
            x, y = rnd(G, 4, 7), rnd(G, 4, 7)
            bad += psi(G.mul(x, y)) != G.mul(psi(x), psi(y))
            bad += psim(psi(x)) != x or psi(psim(x)) != x
        IpR = ((1 + rho[0][0], rho[0][1]), (rho[1][0], 1 + rho[1][1]))
        w = mvec(IpR, u)
        bad += psi((0, 0, 2)) != (w[0], w[1], 2)
    if name == 'hex':
        # (I + rho)Z^2 = {(2a - b, a + b)}: membership test v in L iff (v_x + v_y) % 3 == 0 ... derive it
        IpR = ((1 + rho[0][0], rho[0][1]), (rho[1][0], 1 + rho[1][1]))
        lat = set()
        for a_, b_ in itertools.product(range(-30, 31), repeat=2):
            lat.add(mvec(IpR, (a_, b_)))
        inL = lambda v: (v[0] + v[1]) % 3 == 0  # conjectured description, checked on a box below
        for x_, y_ in itertools.product(range(-10, 11), repeat=2):
            bad += ((x_, y_) in lat) != inL((x_, y_))
        print('hex: (I + rho)Z^2 = {v : v_x + v_y = 0 mod 3} on the box, e1 in it:', inL((1, 0)))
        # all automorphisms: A in GL2(Z) (entries in [-3,3]) with A rho = rho^e A, e = +-1, and t -> (u, e)
        rinv = G.rp(-1)
        nA = 0
        for ent in itertools.product(range(-3, 4), repeat=4):
            A = ((ent[0], ent[1]), (ent[2], ent[3]))
            d = ent[0] * ent[3] - ent[1] * ent[2]
            if abs(d) != 1:
                continue
            for e, R in ((1, rho), (-1, rinv)):
                if mmul(A, rho) != mmul(R, A):
                    continue
                nA += 1
                for u in itertools.product(range(-3, 4), repeat=2):
                    tu = (u[0], u[1], e)

                    def phi(g, A=A, tu=tu):
                        v = mvec(A, (g[0], g[1]))
                        return G.mul((v[0], v[1], 0), G.pow(tu, g[2]))

                    for _ in range(3):
                        x, y = rnd(G, 3, 6), rnd(G, 3, 6)
                        bad += phi(G.mul(x, y)) != G.mul(phi(x), phi(y))
                    c2 = [g for g in (phi((0, 0, 2)), phi((0, 0, -2))) if g[2] == 2]
                    assert len(c2) == 1
                    bad += not inL((c2[0][0], c2[0][1]))
        print('hex: automorphisms checked (A-part count, each with 49 u):', nA)
    # Theorem B'' family 2 (hexacosm) and family 1 (both)
    for _ in range(3000):
        w = (random.randint(-5, 5), random.randint(-5, 5))
        a = (w[0], w[1], 1)
        mp = 2 * random.randint(-4, 4)
        b = (random.randint(-5, 5), random.randint(-5, 5), mp)
        for j in range(-12, 13):
            if j % o == 0:
                aj = G.pow(a, j)
                bad += G.mul(G.mul(G.inv(aj), b), aj) != b
        if name == 'hex':
            for i in range(-12, 13):
                if (i - (3 - mp)) % 6 == 0:
                    lhs = G.mul(G.mul(b, G.pow(a, i)), b)
                    bad += lhs != G.pow(a, 2 * mp + i)
print('TOTAL bad =', bad)
