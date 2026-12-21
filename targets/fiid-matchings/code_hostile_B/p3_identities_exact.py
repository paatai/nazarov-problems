"""Hostile audit B: exact check of the group identities and lattice facts used in constructor_B.md, Section 6.

Exact arithmetic in the Eisenstein integers Z[zeta] (zeta = e^{2 pi i/3}, zeta^2 = -1 - zeta); an element x + y*zeta is
stored as the integer pair (x, y).  Group elements (mu, k) stand for z -> zeta^k z + mu, with
(mu, k)(nu, l) = (mu + zeta^k nu, k + l).  Several translation vectors tau are tested (the claims are for every
translation t != 1 of p3; after conjugation a(z) = zeta z, t(z) = z + tau, M = Z[zeta] tau).

Checked (all exactly, for every tau in TAUS and every corner in a window):
  I1  (mu,k) a = (mu,k+1),  (mu,k) t = (mu + zeta^k tau, k)
  I2  b := a t = (zeta tau, 1), b^3 = 1, b is a rotation about zeta tau/(1 - zeta) != 0, and a^{-1} b = t
  I3  c b = (c a) t = (mu + zeta^{k+1} tau, k+1)  and  c b^{-1} = c t^{-1} a^{-1} = (mu - zeta^k tau, k-1)
  I4  the six b-neighbour sites of a site are the six distinct elements of mu + U, U = {+-tau, +-zeta tau, +-zeta^2 tau}
  D1  u_j := (1+zeta)^j tau equals e^{i j pi/3} tau (checked numerically), the list (u_0..u_5) is
      (tau, -zeta^2 tau, zeta tau, -tau, zeta^2 tau, -zeta tau), and u_{j+1} - u_j = u_{j+2}
  D2  the map {t-edges} -> {Lambda-edges} is a bijection on a window, and the t-edge over {mu, mu + eps zeta^k tau}
      uses corner k at both ends; classes of u_0..u_5 are 0,2,1,0,2,1
  ACT left multiplication by (nu,l) maps site mu to zeta^l mu + nu, corner k to corner k+l, direction u_j to u_{j+2l},
      t-edges to t-edges, a-edges to a-edges, b-edges to b-edges; Y-shapes {0,2,4},{1,3,5} are invariant under +2l
  Y   both Y-shapes use the three classes; the shapes that are both "t-valid" (one edge per class) and "b-valid" (one edge
      per sector {u_{2k+2}, u_{2k+3}} = b-directions at corner k) are exactly the two Y-shapes (Remark (1) of Section 6)
  GEN words of length <= 12 in a^{+-1}, t^{+-1} reach every (mu, k) with mu in a box of M (Gamma_0 = M x Z/3)
  C34 in the model L = (1 - zeta) Z[zeta] of p3: for rotations a, b with different centres, a b^{-1} (same angle) or
      a b (opposite angles) is a nonzero translation; the rotations of p3 about one point are at most {a, a^{-1}}
"""

import cmath
import itertools
import random

ZETA_C = cmath.exp(2j * cmath.pi / 3)


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def neg(p):
    return (-p[0], -p[1])


def sub(p, q):
    return add(p, neg(q))


def mul(p, q):
    a, b = p
    c, d = q
    return (a * c - b * d, a * d + b * c - b * d)


ONE, ZERO, ZETA = (1, 0), (0, 0), (0, 1)


def zpow(k):
    r = ONE
    for _ in range(k % 3):
        r = mul(r, ZETA)
    return r


def to_c(p):
    return p[0] + p[1] * ZETA_C


def g_mul(g, h):
    (mu, k), (nu, l) = g, h
    return (add(mu, mul(zpow(k), nu)), (k + l) % 3)


def g_inv(g):
    mu, k = g
    return (neg(mul(zpow(-k), mu)), (-k) % 3)


E_ID = (ZERO, 0)


def g_pow(g, n):
    r = E_ID
    for _ in range(n):
        r = g_mul(r, g)
    return r


def divides(tau, x):
    """Is x in Z[zeta] tau ?  x / tau = x * conj(tau) / N(tau)."""
    a, b = tau
    conj = (a - b, -b)  # conj(a + b zeta) = a + b zeta^2 = (a - b) - b zeta
    n = a * a - a * b + b * b
    y = mul(x, conj)
    return y[0] % n == 0 and y[1] % n == 0


TAUS = [(1, 0), (1, -1), (2, 3), (-1, 4), (5, 0), (3, -7)]


def check_tau(tau, R=4):
    a = (ZERO, 1)
    t = (tau, 0)
    U = [mul(e, tau) for e in (ONE, neg(ONE), ZETA, neg(ZETA), zpow(2), neg(zpow(2)))]
    assert len(set(U)) == 6
    # I2
    b = g_mul(a, t)
    assert b == (mul(ZETA, tau), 1)
    assert g_pow(b, 3) == E_ID and b != E_ID
    assert g_mul(g_inv(a), b) == t
    centre = to_c(mul(ZETA, tau)) / (1 - ZETA_C)
    assert abs(centre) > 1e-9
    assert abs(ZETA_C * centre + to_c(mul(ZETA, tau)) - centre) < 1e-9
    # sites in a window: mu = (x + y zeta) tau
    sites = [mul((x, y), tau) for x in range(-R, R + 1) for y in range(-R, R + 1)]
    bnext, bprev = b, g_inv(b)
    for mu in sites:
        bsites = set()
        for k in range(3):
            c = (mu, k)
            # I1
            assert g_mul(c, a) == (mu, (k + 1) % 3)
            assert g_mul(c, t) == (add(mu, mul(zpow(k), tau)), k)
            # I3
            cb = g_mul(c, bnext)
            assert cb == g_mul(g_mul(c, a), t) == (add(mu, mul(zpow(k + 1), tau)), (k + 1) % 3)
            cbi = g_mul(c, bprev)
            assert cbi == g_mul(g_mul(c, g_inv(t)), g_inv(a)) == (sub(mu, mul(zpow(k), tau)), (k - 1) % 3)
            assert cb[0] != mu and cbi[0] != mu  # b-edges join different sites
            bsites.add(sub(cb[0], mu))
            bsites.add(sub(cbi[0], mu))
        # I4
        assert bsites == set(U)
    # D1
    u = [tau]
    for j in range(1, 7):
        u.append(mul((1, 1), u[-1]))
    assert u[6] == tau
    u = u[:6]
    assert u == [tau, neg(mul(zpow(2), tau)), mul(ZETA, tau), neg(tau), mul(zpow(2), tau), neg(mul(ZETA, tau))]
    for j in range(6):
        assert abs(to_c(u[j]) - cmath.exp(1j * j * cmath.pi / 3) * to_c(tau)) < 1e-9
        assert sub(u[(j + 1) % 6], u[j]) == u[(j + 2) % 6]
        assert u[(j + 2) % 6] in U
    # D2: classes
    cls = []
    for j in range(6):
        ks = [k for k in range(3) if u[j] in (mul(zpow(k), tau), neg(mul(zpow(k), tau)))]
        assert len(ks) == 1
        cls.append(ks[0])
    assert cls == [0, 2, 1, 0, 2, 1]
    # D2: bijection t-edges -> Lambda-edges on a window, corner k at both ends
    big = [mul((x, y), tau) for x in range(-R - 2, R + 3) for y in range(-R - 2, R + 3)]
    image = {}
    for nu in big:
        for k in range(3):
            e = frozenset({nu, add(nu, mul(zpow(k), tau))})
            assert e not in image
            image[e] = ((nu, k), (add(nu, mul(zpow(k), tau)), k))
    for mu in sites:
        for k in range(3):
            for eps in (ONE, neg(ONE)):
                e = frozenset({mu, add(mu, mul(eps, mul(zpow(k), tau)))})
                assert e in image
                x, y = image[e]
                assert x[1] == k and y[1] == k
    # ACT
    rng = random.Random(7)
    for _ in range(200):
        nu = mul((rng.randint(-5, 5), rng.randint(-5, 5)), tau)
        l = rng.randrange(3)
        gam = (nu, l)
        mu = mul((rng.randint(-5, 5), rng.randint(-5, 5)), tau)
        k = rng.randrange(3)
        img = g_mul(gam, (mu, k))
        assert img == (add(mul(zpow(l), mu), nu), (k + l) % 3)
        for j in range(6):
            assert mul(zpow(l), u[j]) == u[(j + 2 * l) % 6]
        for s in (a, g_inv(a), t, g_inv(t), b, g_inv(b)):
            assert g_mul(gam, g_mul((mu, k), s)) == g_mul(img, s)
    for Y in ({0, 2, 4}, {1, 3, 5}):
        for l in range(3):
            assert {(j + 2 * l) % 6 for j in Y} == Y
    # Y and sectors
    sector = {}
    for k in range(3):
        d1 = mul(zpow(k + 1), tau)
        d2 = neg(mul(zpow(k), tau))
        sector[k] = {u.index(d1), u.index(d2)}
        assert sector[k] == {(2 * k + 2) % 6, (2 * k + 3) % 6}
    for Y in ({0, 2, 4}, {1, 3, 5}):
        assert {cls[j] for j in Y} == {0, 1, 2}
    both = []
    for sh in itertools.combinations(range(6), 3):
        tvalid = sorted(cls[j] for j in sh) == [0, 1, 2]
        bvalid = all(len(set(sh) & sector[k]) == 1 for k in range(3))
        if tvalid and bvalid:
            both.append(set(sh))
    assert sorted(map(sorted, both)) == [[0, 2, 4], [1, 3, 5]]
    # GEN: Gamma_0 = M x Z/3
    gens = [a, g_inv(a), t, g_inv(t)]
    seen = {E_ID}
    frontier = [E_ID]
    for _ in range(12):
        new = []
        for g in frontier:
            for s in gens:
                h = g_mul(g, s)
                if h not in seen:
                    seen.add(h)
                    new.append(h)
        frontier = new
    for x in range(-2, 3):
        for y in range(-2, 3):
            for k in range(3):
                assert (mul((x, y), tau), k) in seen
    for (mu, k) in seen:
        assert divides(tau, mu)
    return len(seen)


def check_cor34(trials=3000):
    """p3 in the model {z -> zeta^k z + mu : mu in L}, L = (1 - zeta) Z[zeta]."""
    rng = random.Random(11)
    one_minus_zeta = (1, -1)

    def rand_L():
        return mul(one_minus_zeta, (rng.randint(-6, 6), rng.randint(-6, 6)))

    def centre(g):
        mu, k = g
        return to_c(mu) / (1 - ZETA_C ** k)

    for _ in range(trials):
        a = (rand_L(), rng.choice([1, 2]))
        b = (rand_L(), rng.choice([1, 2]))
        if abs(centre(a) - centre(b)) < 1e-9:
            continue
        w = g_mul(a, g_inv(b)) if a[1] == b[1] else g_mul(a, b)
        assert w[1] == 0 and w[0] != ZERO
    # rotations about a fixed point p in p3: z -> zeta^k (z - p) + p needs (1 - zeta^k) p in L; k=1 and k=2 together
    for _ in range(trials):
        a = (rand_L(), 1)
        p = centre(a)
        cnt = 0
        for k in (1, 2):
            shift = (1 - ZETA_C ** k) * p  # must be in L
            # coordinates in basis 1, zeta
            y = shift.imag / ZETA_C.imag
            x = shift.real - y * ZETA_C.real
            xi, yi = round(x), round(y)
            if abs(x - xi) < 1e-7 and abs(y - yi) < 1e-7:
                q = (xi, yi)
                if divides(one_minus_zeta, q):
                    cnt += 1
        assert cnt == 2


def main():
    for tau in TAUS:
        n = check_tau(tau)
        print(f"tau = {tau[0]} + {tau[1]} zeta: I1-I4, D1, D2, ACT, Y, GEN OK ({n} group elements of word length <= 12)")
    check_cor34()
    print("Corollary 3.4 facts (translation in <a,b>, point stabilisers) OK")
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
