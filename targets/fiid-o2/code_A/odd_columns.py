"""Exact checks for Theorem B''' (constructor_A.md, section 10): tricosm, odd column generator a, even switch elements.

(i)   3 does not divide m = h(a) > 0, even b with ab != ba.  Columns kappa(v, n) = (v, n)<a>, 0 <= n < m.  For a choice
      sigma(n) in {0,1,2}: base point x(v,n) = (v,n) a^sigma(n), T(kappa(v,n)) = x(v,n) b <a>.  Checked by group
      multiplication: T(kappa(v,n)) = kappa(v + tau_n, n') with the tau_n of the proof; on each cycle of n -> n' the
      search over sigma(n0) in {0,1} gives tau* != 0; the labels i + [v not in V_C] satisfy label(T kappa) =
      label(kappa) + 1 on a box; the pairs {kappa, T kappa} (label 0) cover each column of a box exactly once; for each
      pair y(j) b = y'(j) for all j in 3Z (y(j) = x a^j, y'(j) = x b a^j), with chi(y(j)) = chi(y'(j)) taking both
      values; a^-j b a^j is 3-periodic.  Control: for b commuting with a, tau* = 0 for every sigma.
(ii)  a = t^m central (3 | m, m odd), b = (w_b, h_b), w_b != 0, 3 | h_b: in Q = Z^2 x|_rho Z/m the pairs {q, q b} with
      floor(f(q)/d) even, f(u, n) = lam(rho^-n u), cover each element of a box exactly once; switch edges at all j.
(iii) a = t^m central, b1 with gcd(h(b1), m) = 1, b2 not in <a, b1>: the pairing of the proof covers each element of a
      box of Q exactly once, every pair is {q, q b1} or {q, q b2} (multiplication in Q), and mu != 0.
Hexacosm diagnostic (evidence for the missing lemma): for odd a and even b with ab != ba, the j with y(j) b = y'(j)
(i.e. a^j b = b a^j) all have the same parity, so these switch edges have one chi-value only.

Usage: python3 odd_columns.py [break]   (break: labels without the V_C term, a negative control that must fail in (i))
"""

import sys
import random
from math import gcd

from helical_algebra import Group, add, sub, apply

T3 = Group('tri')
BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'


def chi(g):
    return g[1] % 2


def lam_part(D):
    m0 = gcd(abs(D[0]), abs(D[1]))
    d0 = (D[0] // m0, D[1] // m0)
    p, q = egcd(d0[0], d0[1])
    return (p, q), m0


def egcd(x, y):
    if y == 0:
        return (1 if x > 0 else -1), 0
    p, q = egcd(y, x % y)
    return q, p - (x // y) * q


def inV(lam, m0, v):
    return ((lam[0] * v[0] + lam[1] * v[1]) // m0) % 2 == 0


def col_rep(G, a, g):
    """representative (u, n) of the column g<a>, 0 <= n < m = h(a) > 0."""
    m = a[1]
    k = g[1] // m
    r = G.mul(g, G.pow(a, -k))
    assert 0 <= r[1] < m
    return r


def case_i(G, a, b, B=5):
    bad = 0
    if a[1] < 0:
        a = G.inv(a)
    m, hb = a[1], b[1]
    assert m % 3 != 0 and m % 2 == 1 and hb % 2 == 0
    bs = [G.mul(G.mul(G.pow(a, s), b), G.pow(a, -s)) for s in range(3)]
    for j in range(-6, 7):
        bad += G.mul(G.mul(G.pow(a, -j), b), G.pow(a, j)) != G.mul(G.mul(G.pow(a, -(j % 3)), b), G.pow(a, j % 3))
    nxt = {n: (n + hb) % m for n in range(m)}
    kn = {n: (n + hb - nxt[n]) // m for n in range(m)}

    def tau(n, s):
        return sub(add((0, 0), apply(G.R(n), bs[s][0])), apply(G.R(nxt[n]), G.pow(a, kn[n])[0]))

    cycles, seen = [], set()
    for n in range(m):
        if n in seen:
            continue
        cyc, x = [], n
        while x not in seen:
            seen.add(x)
            cyc.append(x)
            x = nxt[x]
        cycles.append(cyc)
    sigma = {n: 0 for n in range(m)}
    info = []
    for cyc in cycles:
        L = len(cyc)
        bad += L % 2 == 0
        tot = (0, 0)
        for n in cyc:
            tot = add(tot, tau(n, 0))
        if tot == (0, 0):
            sigma[cyc[0]] = 1
            tot = (0, 0)
            for n in cyc:
                tot = add(tot, tau(n, sigma[n]))
        bad += tot == (0, 0)
        info.append((L, tot))
    # T by multiplication vs formula
    for n in range(m):
        for v in [(0, 0), (2, -1), (-3, 4)]:
            x = G.mul((v, n), G.pow(a, sigma[n]))
            rep = col_rep(G, a, G.mul(x, b))
            bad += rep != (add(v, tau(n, sigma[n])), nxt[n])
    # labels on a box of columns
    label, T = {}, {}
    cyc_of = {}
    for ci, cyc in enumerate(cycles):
        for i, n in enumerate(cyc):
            cyc_of[n] = (ci, i)
    tstar = [t for (_, t) in info]
    lams = [lam_part(t) for t in tstar]
    pref = {}
    for ci, cyc in enumerate(cycles):
        acc = (0, 0)
        for i, n in enumerate(cyc):
            pref[n] = acc
            acc = add(acc, tau(n, sigma[n]))

    def lab(col):
        (u, n) = col
        ci, i = cyc_of[n]
        v = sub(u, pref[n])
        lam, m0 = lams[ci]
        return (i + (0 if (BREAK or inV(lam, m0, v)) else 1)) % 2

    cols = [((x, y), n) for x in range(-B, B + 1) for y in range(-B, B + 1) for n in range(m)]
    for col in cols:
        (u, n) = col
        Tc = (add(u, tau(n, sigma[n])), nxt[n])
        bad += lab(Tc) != (lab(col) + 1) % 2
    # perfect matching of the columns of a smaller box, and switch edges
    small = [((x, y), n) for x in range(-B + 2, B - 1) for y in range(-B + 2, B - 1) for n in range(m)]
    for col in small:
        (u, n) = col
        if lab(col) == 0:
            partner = (add(u, tau(n, sigma[n])), nxt[n])
        else:
            # col = T(prev) for the unique prev with nxt[prev_n] = n
            pn = [p for p in range(m) if nxt[p] == n][0]
            prev = (sub(u, tau(pn, sigma[pn])), pn)
            bad += lab(prev) != 0
            partner = prev
        bad += partner == col
    vals = set()
    for col in small[:40]:
        if lab(col) != 0:
            continue
        (u, n) = col
        x = G.mul((u, n), G.pow(a, sigma[n]))
        xb = G.mul(x, b)
        for j in range(-12, 13):
            y, y1 = G.mul(x, G.pow(a, j)), G.mul(xb, G.pow(a, j))
            if j % 3 == 0:
                bad += G.mul(y, b) != y1 or chi(y) != chi(y1)
                vals.add(chi(y))
    bad += vals != {0, 1}
    return bad, info, sigma


def control_commuting(G, a, b):
    """For ab = ba, tau* = 0 for every sigma (Lemma 7.2(iv) analogue)."""
    if a[1] < 0:
        a = G.inv(a)
    m, hb = a[1], b[1]
    bs = [G.mul(G.mul(G.pow(a, s), b), G.pow(a, -s)) for s in range(3)]
    nz = 0
    for n0 in range(m):
        cyc, x = [], n0
        while True:
            cyc.append(x)
            x = (x + hb) % m
            if x == n0:
                break
        for s0 in range(3):
            tot = (0, 0)
            for n in cyc:
                k = (n + hb - (n + hb) % m) // m
                s = s0 if n == n0 else 0
                tot = add(tot, sub(apply(G.R(n), bs[s][0]), apply(G.R((n + hb) % m), G.pow(a, k)[0])))
            nz += tot != (0, 0)
    return nz


def qmul(m, p, q):
    (u, n), (w, k) = p, q
    return (add(u, apply(T3.R(n), w)), (n + k) % m)


def qred(m, g):
    return (g[0], g[1] % m)


def case_ii(m, b, B=4):
    bad = 0
    wb, hb = b
    assert m % 3 == 0 and hb % 3 == 0 and wb != (0, 0)
    lam = (1, 0) if wb[0] != 0 else (0, 1)
    d = lam[0] * wb[0] + lam[1] * wb[1]
    if d < 0:
        lam, d = (-lam[0], -lam[1]), -d
    bq = qred(m, b)
    binv = qred(m, T3.inv(b))

    def par(q):
        u = apply(T3.R(-q[1]), q[0])
        return ((lam[0] * u[0] + lam[1] * u[1]) // d) % 2

    for x in range(-B, B + 1):
        for y in range(-B, B + 1):
            for n in range(m):
                q = ((x, y), n)
                up = par(q) == 0
                down = par(qmul(m, q, binv)) == 0
                bad += up == down
                bad += par(qmul(m, q, bq)) == par(q)
    for p in range(1, 25):
        bp = T3.pow(b, p)
        bad += bp[0] == (0, 0)
    a = ((0, 0), m)
    for g in [((1, 2), 0), ((-3, 1), 2), ((0, 4), m + 1)]:
        gb = T3.mul(g, b)
        vals = set()
        for j in range(-6, 7):
            y, y1 = T3.mul(g, T3.pow(a, j)), T3.mul(gb, T3.pow(a, j))
            bad += T3.mul(y, b) != y1
            vals.add(chi(y))
        bad += vals != {0, 1}
    return bad


def case_iii(m, b1, b2, B=4):
    bad = 0
    h1 = b1[1]
    assert gcd(h1, m) == 1 and m % 3 == 0
    inv_h1 = pow(h1 % m, -1, m)
    pw = [T3.pow(b1, p)[0] for p in range(m)]
    bad += T3.pow(b1, m) != ((0, 0), m * h1)

    def decomp(q):
        (u, n) = q
        p = (n * inv_h1) % m
        return sub(u, pw[p]), p

    b1q, b2q = qred(m, b1), qred(m, b2)
    mu, p0 = decomp(b2q)
    bad += mu == (0, 0)
    lam, m0 = lam_part(mu)

    def pair_of(q):
        """the partner of q and the element used (1 or 2)."""
        ell, p = decomp(q)
        if inV(lam, m0, ell):
            if p == 0:
                return qmul(m, q, b2q), 2
            if p % 2 == 1:
                return qmul(m, q, b1q), 1
            return qmul(m, q, qred(m, T3.inv(b1))), 1
        e = sub(ell, mu)
        if not inV(lam, m0, e):
            raise AssertionError
        k = (p - p0) % m
        if k == 0:
            return qmul(m, q, qred(m, T3.inv(b2))), 2
        if k % 2 == 1:
            return qmul(m, q, b1q), 1
        return qmul(m, q, qred(m, T3.inv(b1))), 1

    used = {1: 0, 2: 0}
    for x in range(-B, B + 1):
        for y in range(-B, B + 1):
            for n in range(m):
                q = ((x, y), n)
                pq, which = pair_of(q)
                back, which2 = pair_of(pq)
                bad += back != q or which != which2 or pq == q
                used[which] += 1
    return bad, mu, used


def hex_diag(a, b, J=30):
    G = Group('hex')
    x = ((0, 0), 0)
    xb = G.mul(x, b)
    js = [j for j in range(-J, J + 1) if G.mul(G.mul(x, G.pow(a, j)), b) == G.mul(xb, G.pow(a, j))]
    return sorted({j % 6 for j in js}), sorted({(x[1] + j * a[1]) % 2 for j in js})


def main():
    random.seed(1221)
    total = 0
    print('== (i) tricosm, 3 not dividing h(a), ab != ba')
    cfgs = [(((1, 0), 5), ((0, 1), 6)), (((1, 0), 1), ((0, 1), 2)), (((1, 0), 7), ((0, 0), 4))]
    while len(cfgs) < 14:
        ha = random.choice([-11, -7, -5, -1, 1, 5, 7, 11])
        a = ((random.randint(-2, 2), random.randint(-2, 2)), ha)
        b = ((random.randint(-2, 2), random.randint(-2, 2)), random.choice([-8, -6, -4, -2, 0, 2, 4, 6, 8, 12]))
        if T3.mul(a, b) != T3.mul(b, a):
            cfgs.append((a, b))
    for (a, b) in cfgs:
        bad, info, sigma = case_i(T3, a, b)
        total += bad
        print('  a=%s b=%s: cycles (length, tau*) %s; bad=%d' % (a, b, info, bad))
    print('  control (ab = ba): nonzero tau* counts (expected 0):', end=' ')
    for (a, b) in [(((1, 0), 1), T3.pow(((1, 0), 1), 6)), (((0, 1), 5), T3.pow(((0, 1), 5), 2)),
                   (((1, 1), 7), ((0, 0), 6))]:
        nz = control_commuting(T3, a, b)
        total += nz
        print(nz, end=' ')
    print()
    print('== (ii) a = t^m central, b = (w_b, h_b), w_b != 0, 3 | h_b')
    for (m, b) in [(3, ((1, 0), 6)), (3, ((1, 0), 0)), (9, ((-1, 2), 12)), (15, ((0, 1), -6)), (3, ((2, 1), 18))]:
        bad = case_ii(m, b)
        total += bad
        print('  a=t^%d b=%s: bad=%d' % (m, b, bad))
    print('== (iii) a = t^m central, gcd(h(b1), m) = 1, b2 not in <a, b1>')
    for (m, b1, b2) in [(3, ((0, 0), 8), ((1, 0), 8)), (3, ((1, 0), 4), ((0, 1), 2)), (9, ((0, 0), 10), ((1, 0), 10)),
                        (15, ((1, -1), 8), ((2, 0), 14)), (3, ((0, 0), 2), ((1, 0), -4))]:
        bad, mu, used = case_iii(m, b1, b2)
        total += bad
        print('  a=t^%d b1=%s b2=%s: mu=%s pairs via b1/b2 (points) %s; bad=%d' % (m, b1, b2, mu, used, bad))
    print('== hexacosm diagnostic (ab != ba): residues j mod 6 and chi-values of the switch edges y(j) b = y\'(j)')
    GH = Group('hex')
    for (a, b) in [(((1, 0), 5), ((1, 1), 6)), (((1, 0), 3), ((0, 1), 6)), (((1, 0), 1), ((1, 0), 6)),
                   (((1, 0), 5), ((1, 0), 8)), (((0, 0), 3), ((1, 0), 6)), (((1, 0), 7), ((1, -1), 12)),
                   (((2, 1), -1), ((0, 1), 4)), (((1, 0), 3), ((1, 0), 2))]:
        total += GH.mul(a, b) == GH.mul(b, a)
        res, vals = hex_diag(a, b)
        print('  a=%s b=%s: j mod 6 in %s, chi-values %s' % (a, b, res, vals))
        total += len(vals) != 1
    print('TOTAL bad =', total)


if __name__ == '__main__':
    main()
