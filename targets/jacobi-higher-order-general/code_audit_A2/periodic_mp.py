# Curated by Paata Ivanisvili
# High precision tests on P-periodic sequences (mean of the density h over one period):
# (1) Lemma 1: the quartic part of the energy against the symbol (3.7), including the limits d -> 0, d' -> 0;
# (2) Lemma 4: F_6(zeta) from energies of periodic sequences against 2 sum D_k |zeta_k|^6, for sets of critical
#     frequencies WITH resonances omega_1+omega_2 = omega_3+omega_4 and with critical sums omega_a-omega_b+omega_c.
import random
from mpmath import mp, mpf, mpc
from math import factorial

mp.dps = 70
random.seed(149)
pi = mp.pi
rc = lambda: mpc(random.uniform(-1, 1), random.uniform(-1, 1))


def conv(a, b):
    r = [mpc(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def weight(points, mult):
    c = [mpc(1)]
    for om, m in zip(points, mult):
        for _ in range(m):
            c = conv(c, [-mp.expj(-om) / 2, mpc(1), -mp.expj(om) / 2])     # theta_k = -omega_k
    return c


def a_of(c, ph, der=0):
    M = (len(c) - 1) // 2
    return mp.re(sum(c[j + M] * mpc(0, -j)**der * mp.expj(-j * ph) for j in range(-M, M + 1)))


def mean_h(al, c):
    """mean of h over a period; al = list of length P"""
    P, M = len(al), (len(c) - 1) // 2
    F = [mpc(0)] * (M + 1)
    tot = mpf(0)
    for step in range(M + 1 + P, 0, -1):                       # n runs downwards; the first M+1 steps are warm-up
        x = al[step % P]
        zF = [mpc(0)] + F[:-1]
        u = [mp.conj(x) * y for y in zF]
        if step <= P:
            lg = [mpc(0)] * (M + 1)
            for k in range(1, M + 1):
                lg[k] = u[k] - sum(j * lg[j] * u[k - j] for j in range(1, k)) / k
            tot += -mp.re(c[M]) * mp.log(1 - abs(x)**2) + 2 * mp.re(sum(mp.conj(c[j + M]) * lg[j] for j in range(1, M + 1)))
        inv = [mpc(1)] + [mpc(0)] * M
        for k in range(1, M + 1):
            inv[k] = -sum(u[j] * inv[k - j] for j in range(1, k + 1))
        num = list(zF); num[0] += x
        F = conv(num, inv)[:M + 1]
    return tot / P


def tau4(c, p1, p2, p3, p4, tol=mpf(10)**-40):
    """(3.7); limits where d or d' is a multiple of 2 pi"""
    near = lambda x: abs(mp.sin(x / 2)) < tol
    d, dd = p1 - p2, p1 - p4
    s = a_of(c, p1) + a_of(c, p2) + a_of(c, p3) + a_of(c, p4)
    if near(d) and near(dd):
        k = 4 * a_of(c, p1, 2)
    elif near(d):
        k = mp.cot(dd / 2) * 2 * (a_of(c, p1, 1) - a_of(c, p4, 1))
    elif near(dd):
        k = mp.cot(d / 2) * 2 * (a_of(c, p1, 1) - a_of(c, p2, 1))
    else:
        k = mp.cot(d / 2) * mp.cot(dd / 2) * (a_of(c, p1) - a_of(c, p2) + a_of(c, p3) - a_of(c, p4))
    return (s + k) / 8


if __name__ == "__main__":
    print("(1) quartic part of the energy / symbol (3.7)")
    for P, hs in ((11, (0, 1, 3, 4, 7)), (12, (0, 2, 5, 7, 9)), (8, tuple(range(8)))):
        q = [rc() for _ in range(4)]                             # V = |q|^2, random, no zeros needed for (3.7)
        c = conv(q, [mp.conj(x) for x in reversed(q)])
        am = {h: rc() for h in hs}
        ph = lambda h: 2 * pi * h / P
        seq = [sum(am[h] * mp.expj(ph(h) * n) for h in hs) for n in range(P)]
        eps = mpf(10)**-14
        Q = sum(a_of(c, ph(h)) * abs(am[h])**2 for h in hs)
        num = (mean_h([eps * x for x in seq], c) - eps**2 * Q) / eps**4
        sym = sum(tau4(c, ph(a), ph(b), ph(e), ph(f)) * am[a] * mp.conj(am[b]) * am[e] * mp.conj(am[f])
                  for a in hs for b in hs for e in hs for f in hs if (a - b + e - f) % P == 0)
        print("   P=%d: from energies %s, from (3.7) %s, imaginary part %s" % (P, mp.nstr(num, 18), mp.nstr(mp.re(sym), 18), mp.nstr(abs(mp.im(sym)), 3)))

    print("(2) F_6(zeta) / (2 sum D_k|zeta_k|^6); critical set, multiplicities")
    tests = [(12, (0, 1, 5, 6), (2, 2, 2, 2)), (12, (0, 1, 5, 6), (2, 1, 2, 2)), (15, (0, 2, 5, 7), (2, 2, 2, 2)),
             (9, (0, 1, 2, 3), (2, 2, 2, 2)), (10, (0, 1, 2, 3, 5), (2, 2, 2, 1, 2)), (14, (0, 3), (2, 2)), (7, (0, 1, 3), (2, 2, 2))]
    for P, hs, ms in tests:
        ph = lambda h: 2 * pi * h / P
        c = weight([ph(h) for h in hs], ms)
        z = {h: (rc() if m == 2 else mpc(0)) for h, m in zip(hs, ms)}
        D = {h: a_of(c, ph(h), 2 * m) / factorial(2 * m) for h, m in zip(hs, ms)}
        n = {}
        for s in range(P):
            if s not in hs:
                n[s] = sum((1 + mp.cot((ph(s) - ph(a)) / 2) * mp.cot((ph(s) - ph(e)) / 2)) * z[a] * mp.conj(z[b]) * z[e]
                           for a in hs for b in hs for e in hs if (a - b + e - s) % P == 0) / 2
        out = []
        for eps in (mpf(10)**-6, mpf(10)**-8):
            seq = [eps * sum(z[h] * mp.expj(ph(h) * k) for h in hs) - eps**3 / 2 * sum(n[s] * mp.expj(ph(s) * k) for s in n) for k in range(P)]
            out.append(mean_h(seq, c) / eps**6 / (2 * sum(D[h] * abs(z[h])**6 for h in hs)))
        # without the cubic correction the energy must be larger by (1/4) sum a |n|^2
        seq0 = [eps * sum(z[h] * mp.expj(ph(h) * k) for h in hs) for k in range(P)]
        extra = (mean_h(seq0, c) / eps**6 - 2 * sum(D[h] * abs(z[h])**6 for h in hs)) / (sum(a_of(c, ph(s)) * abs(n[s])**2 for s in n) / 4)
        print("   P=%d, h=%s, m=%s: ratios %s; (energy without V - 2sum D|z|^6)/(1/4 sum a|n|^2) = %s" % (P, hs, ms, [mp.nstr(x, 12) for x in out], mp.nstr(extra, 12)))
