"""Audit A: independent checks of Lemma 2.1, (R), Proposition P, Theorems 1-2 gadgets/windows, Corollary 1a constants.

Run:  nice -n 10 python3 check_facts.py > logs/check_facts.log
"""
import random
import sys
from math import gcd

from gamma import (Gamma, cyclotomic_companion, block_diag, matmul, identity, det, rank_Q, rank_F2,
                   random_unimodular, inverse_int, word_length_ball, matvec)
from subgroups import Subgroup

rng = random.Random(20261221)
BAD = []


def bad(msg):
    BAD.append(msg)
    print('BAD:', msg)


def comp(m):
    return cyclotomic_companion(m)


def matrices(conjugates=True):
    out = []
    for m in [3, 5, 6, 7, 9, 10, 12, 14, 15, 18, 20, 24, 30]:
        out.append(('Phi%d' % m, comp(m)))
    for a, b in [(3, 6), (3, 3), (6, 6), (3, 12), (5, 10), (3, 5), (6, 10), (7, 14)]:
        out.append(('Phi%d+Phi%d' % (a, b), block_diag(comp(a), comp(b))))
    if conjugates:
        for name, M in list(out[:6]) + [out[13]]:
            P = random_unimodular(len(M), rng, steps=8)
            Pi = inverse_int(P)
            out.append((name + '^P', matmul(matmul(P, M), Pi)))
    return out


def non_R_matrices():
    return [('Phi4', comp(4)), ('Phi8', comp(8)), ('Phi2+Phi3', block_diag(comp(2), comp(3))),
            ('Phi1+Phi3', block_diag(comp(1), comp(3))), ('Phi4+Phi3', block_diag(comp(4), comp(3))),
            ('Phi16', comp(16))]


def section_R():
    print('== (R) and Lemma 2.1')
    for name, M in matrices() + non_R_matrices():
        n = len(M)
        G = Gamma(M)
        dIR = det([[int(i == j) - M[i][j] for j in range(n)] for i in range(n)])
        RmI = [[M[i][j] - int(i == j) for j in range(n)] for i in range(n)]
        dimH1 = 1 + n - rank_F2(RmI)
        S_std = [G.t(1), G.t(-1)] + [G.trans(G.unit(i)) for i in range(n)] + [G.trans(tuple(-x for x in G.unit(i))) for i in range(n)]
        K = Subgroup(G, S_std)
        if K.dim_H1_F2() != dimH1:
            bad('%s: dim H1 mismatch %d vs %d' % (name, K.dim_H1_F2(), dimH1))
        R = (dIR % 2 == 1)
        if R != (dimH1 == 1):
            bad('%s: (R) <=> dim H1 = 1 fails' % name)
        # Lemma 2.1(c): u, rho u independent for every u != 0 (sampled) iff no real eigenvalue
        indep = True
        for _ in range(200):
            u = tuple(rng.randint(-3, 3) for _ in range(n))
            if not any(u):
                continue
            if rank_Q([list(u), list(matvec(M, u))]) < 2:
                indep = False
                break
        if R and not indep:
            bad('%s: Lemma 2.1(c) fails' % name)
        # (d), (e), a^k = t^k
        if R:
            for _ in range(20):
                w = tuple(rng.randint(-3, 3) for _ in range(n))
                a = (w, 1)
                ak = G.power(a, G.k)
                if ak != G.t(G.k):
                    bad('%s: a^k != t^k' % name)
                for j in range(-2 * G.k, 2 * G.k + 1, 3):
                    aj = G.power(a, j)
                    U = tuple(rng.randint(-3, 3) for _ in range(n))
                    lhs = G.mul(aj, G.trans(U))
                    rhs = G.mul(G.trans(G.act(j, U)), aj)
                    if lhs != rhs:
                        bad('%s: Lemma 2.1(e) fails' % name)
        print('%-14s n=%d k=%-3s det(I-rho)=%-5d dimH1(F2)=%d (R)=%s  u,rho u indep (sampled)=%s' %
              (name, n, G.k, dIR, dimH1, R, indep))


def J_e(G, e):
    out = []
    for j in range(G.k):
        v = G.act(j, e)
        if v == e or v == tuple(-x for x in e):
            out.append(j)
    return out


def section_P():
    print('== Proposition P: J_e for comp(Phi_m)')
    for m in range(3, 61):
        Mx = comp(m)
        n = len(Mx)
        if n > 16:
            continue
        G = Gamma(Mx)
        dIR = det([[int(i == j) - Mx[i][j] for j in range(n)] for i in range(n)])
        Js = set()
        for _ in range(30):
            e = tuple(rng.randint(-2, 2) for _ in range(n))
            if not any(e):
                continue
            J = J_e(G, e)
            g = 0
            for j in J:
                g = gcd(g, j)
            g = g if g else G.k
            Js.add(g)
        expect = m // 2 if m % 2 == 0 else m
        if Js != {expect}:
            bad('Phi%d: J_e generators %s, expected %d' % (m, Js, expect))
        print('Phi%-3d n=%-2d det(I-rho)=%-3d J_e = %sZ for all sampled e; J_e in 2Z: %s' %
              (m, n, dIR, sorted(Js), all(g % 2 == 0 for g in Js)))


def thm1_instance(G, a, b, report=False):
    """Check (E), groups, gadgets, window for Theorem 1; return dict of results."""
    n, k = G.n, G.k
    if abs(a[1]) != 1 or b[1] % 2 != 0:
        raise ValueError
    if a[1] == -1:
        a = G.inv(a)
    mprime = b[1]
    if G.power(a, mprime) == b:
        return None  # b in <a>
    U = tuple(x - y for x, y in zip(b[0], G.power(a, mprime)[0]))
    if G.mul(G.trans(U), G.power(a, mprime)) != b:
        bad('U formula fails')
    if not any(U):
        bad('U = 0 although b not in <a>')
    if rank_Q([list(U), list(G.act(1, U))]) < 2:
        bad('U, rho U dependent')

    def y(v, j):
        return G.mul(G.trans(v), G.power(a, j))

    for _ in range(8):
        v = tuple(rng.randint(-4, 4) for _ in range(n))
        j = rng.randint(-2 * k, 2 * k)
        lhs = G.mul(y(v, j), b)
        rhs = y(tuple(p + q for p, q in zip(v, G.act(j, U))), j + mprime)
        if lhs != rhs:
            bad('(E) fails')
    rU = G.act(1, U)
    add = lambda *vs: tuple(sum(c) for c in zip(*vs))
    gadgets = []  # (type, positions set)
    for j in range(-3 * k - 8, 4 * k + 8):
        c = tuple(rng.randint(-3, 3) for _ in range(n))
        if j % k == 0:
            holes = [(c, j), (add(c, U), j + mprime), (add(c, rU), j), (add(c, rU, U), j + mprime)]
            edges = [(0, 1), (2, 3)]
        elif j % k == 1:
            holes = [(c, j), (add(c, rU), j + mprime), (add(c, U), j), (add(c, U, rU), j + mprime)]
            edges = [(0, 1), (2, 3)]
        else:
            continue
        pts = [y(v, s) for v, s in holes]
        cols = set(v for v, s in holes)
        if len(cols) != 4 or set(cols) != {c, add(c, U), add(c, rU), add(c, U, rU)}:
            bad('gadget does not use the four columns once')
        for p, q in edges:
            if G.mul(pts[p], b) != pts[q]:
                bad('gadget edge is not a b-edge')
        if len(set(p[1] % 2 for p in pts)) != 1 or pts[0][1] % 2 != j % 2:
            bad('gadget holes have wrong parity')
        gadgets.append((j % 2, (min(j, j + mprime), max(j, j + mprime)), j))
    ell = k + 1 + abs(mprime)

    def window_types(alpha, L):
        return set(t for t, (lo, hi), j in gadgets if lo >= alpha and hi <= alpha + L - 1)

    fails, fails_short = 0, 0
    for alpha in range(-2 * k, 2 * k):
        if window_types(alpha, ell) != {0, 1}:
            fails += 1
        if window_types(alpha, ell - 1) != {0, 1}:
            fails_short += 1
    if fails:
        bad('window ell = k+1+|m\'| fails %d times' % fails)
    # pairs {kappa_v, kappa_{v+U}}: b-edges between them occur at positions j with rho^j U = +-U, type j mod 2
    pair_types = set(j % 2 for j in range(2 * k) if G.act(j, U) in (U, tuple(-x for x in U)))
    return {'ell': ell, 'window_fail': fails, 'window_fail_ell_minus_1': fails_short, 'pair_types': pair_types,
            'ngadgets': len(gadgets), 'mprime': mprime}


def section_T1():
    print('== Theorem 1: (E), gadgets, window ell = k + 1 + |m\'|; controls: window ell - 1, pairs {kappa_v, kappa_{v+U}}')
    total = 0
    for name, M in matrices():
        G = Gamma(M)
        n, k = G.n, G.k
        stats = {'inst': 0, 'gad': 0, 'short_fail_inst': 0, 'pairs_one_type': 0}
        for _ in range(12):
            w = tuple(rng.randint(-2, 2) for _ in range(n))
            a = (w, rng.choice([1, -1]))
            mprime = rng.choice([-6, -4, -2, 0, 2, 4, 6])
            u = tuple(rng.randint(-2, 2) for _ in range(n))
            b = (u, mprime)
            r = thm1_instance(G, a, b)
            if r is None:
                continue
            stats['inst'] += 1
            stats['gad'] += r['ngadgets']
            stats['short_fail_inst'] += (r['window_fail_ell_minus_1'] > 0)
            stats['pairs_one_type'] += (len(r['pair_types']) < 2)
        total += stats['gad']
        print('%-14s k=%-3d instances=%-3d gadgets checked=%-4d  [control] instances where ell-1 window fails: %d;'
              ' instances where pairs have one type only: %d' %
              (name, k, stats['inst'], stats['gad'], stats['short_fail_inst'], stats['pairs_one_type']))
    print('Theorem 1 gadgets checked in total:', total)


def section_T2():
    print('== Theorem 2: columns, (E2), cases P/Q, gadgets, windows')
    total = 0
    for name, M in matrices():
        G = Gamma(M)
        n, k = G.n, G.k
        cnt = {'P': 0, 'Q': 0, 'gad': 0}
        for _ in range(10):
            m = rng.choice([1, 3, 5, 7, 9, -3, -5])
            w = tuple(rng.randint(-2, 2) for _ in range(n))
            a = (w, m)
            if m < 0:
                a = G.inv(a)
                m = -m
            u = tuple(rng.randint(-2, 2) for _ in range(n))
            if not any(u):
                continue
            b = G.trans(u)
            # unique decomposition g = (x, r) a^j
            for _ in range(5):
                g = (tuple(rng.randint(-5, 5) for _ in range(n)), rng.randint(-40, 40))
                r = g[1] % m
                j = (g[1] - r) // m
                x = tuple(p - q for p, q in zip(g[0], G.act(r, G.power(a, j)[0])))
                if G.mul((x, r), G.power(a, j)) != g:
                    bad('Theorem 2 column decomposition fails')

            def y(x, r, j):
                return G.mul((x, r), G.power(a, j))

            for _ in range(5):
                x = tuple(rng.randint(-3, 3) for _ in range(n))
                r = rng.randrange(m)
                j = rng.randint(-2 * k, 2 * k)
                if G.mul(y(x, r, j), b) != y(tuple(p + q for p, q in zip(x, G.act(r + j * m, u))), r, j):
                    bad('(E2) fails')
            rm_u = G.act(m, u)
            case = 'P' if rank_Q([list(u), list(rm_u)]) == 1 else 'Q'
            cnt[case] += 1
            for r in range(m):
                x = tuple(rng.randint(-3, 3) for _ in range(n))
                if case == 'P':
                    eps = 1 if rm_u == u else -1
                    if rm_u not in (u, tuple(-z for z in u)):
                        bad('case P: rho^m u != +-u')
                    d_r = G.act(r, u)
                    for j in range(-k, k + 1):
                        p0, p1 = y(x, r, j), y(tuple(p + q for p, q in zip(x, d_r)), r, j)
                        ok = (G.mul(p0, b) == p1) if eps ** (j % 2) == 1 or eps == 1 else (G.mul(p1, b) == p0)
                        if not ok:
                            bad('case P gadget edge fails')
                        if p0[1] % 2 != (r + j) % 2:
                            bad('case P parity')
                        cnt['gad'] += 1
                else:
                    D0, D1 = G.act(r, u), G.act(r + m, u)
                    if rank_Q([list(D0), list(D1)]) < 2:
                        bad('case Q: Delta0, Delta1 dependent')
                    add = lambda *vs: tuple(sum(c) for c in zip(*vs))
                    for j in range(-2 * k, 2 * k + 1):
                        if j % k == 0:
                            pairs = [(x, add(x, D0)), (add(x, D1), add(x, D1, D0))]
                        elif j % k == 1:
                            pairs = [(x, add(x, D1)), (add(x, D0), add(x, D0, D1))]
                        else:
                            continue
                        for p, q in pairs:
                            if G.mul(y(p, r, j), b) != y(q, r, j):
                                bad('case Q gadget edge fails')
                        cnt['gad'] += 1
        total += cnt['gad']
        print('%-14s k=%-3d case P instances=%d, case Q instances=%d, gadgets checked=%d' %
              (name, k, cnt['P'], cnt['Q'], cnt['gad']))
    print('Theorem 2 gadgets checked in total:', total)


def section_D():
    print('== Corollary 1a: exact S-lengths of F = {(rho^i Delta, 0)} for S = {t^+-1, e1^+-1} (BFS in Gamma)')
    for m, Dtab in [(5, 8), (12, 16)]:
        G = Gamma(comp(m))
        n, k = G.n, G.k
        e = G.unit(0)
        re = G.act(1, e)
        add = lambda *vs: tuple(sum(c) for c in zip(*vs))
        neg = lambda v: tuple(-x for x in v)
        sub = lambda u, v: add(u, neg(v))
        Dset = [e, re, add(e, re), sub(e, re)]
        Dset += [neg(v) for v in Dset]
        F = set()
        for i in range(k):
            for v in Dset:
                F.add(G.trans(G.act(i, v)))
        S = [G.t(1), G.t(-1), G.trans(e), G.trans(neg(e))]
        # explicit words: t^i w t^-i, |i| <= k//2
        tt, ti, ee, ei = S
        words = {e: [ee], re: [tt, ee, ti], add(e, re): [ee, tt, ee, ti], sub(e, re): [ee, tt, ei, ti]}
        wmax = 0
        for v, wd in list(words.items()):
            for i in range(-(k // 2), k // 2 + 1):
                full = [tt] * i if i >= 0 else [ti] * (-i)
                full = full + wd + ([ti] * i if i >= 0 else [tt] * (-i))
                g = G.word(full)
                if g != G.trans(G.act(i, v)):
                    bad('explicit word wrong')
                wmax = max(wmax, len(full))
        lengths, ball = word_length_ball(G, S, F, Dtab + 1)
        Dex = max(lengths.values()) if None not in lengths.values() else None
        print('comp(Phi%d): k=%d, |F|=%d, explicit-word bound 2*floor(k/2)+4 = %d (realised max %d), exact max length = %s,'
              ' table D = %d, BFS ball size %d' % (m, k, len(F), 2 * (k // 2) + 4, wmax, Dex, Dtab, ball))
        if Dex is None or Dex > Dtab:
            bad('Cor 1a: D too small')


if __name__ == '__main__':
    section_R()
    section_P()
    section_T1()
    section_T2()
    section_D()
    print('== BAD count:', len(BAD))
