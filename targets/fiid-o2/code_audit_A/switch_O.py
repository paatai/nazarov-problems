"""Theorem O (hexacosm), Lemma S+, Lemma Sp and (TL) of Proposition C: an independent finite check (auditor's code).

Written from the text of constructor_A.md (Theorem O, Lemma O.1, Lemma S, Lemma S+, Lemma Sp, Proposition C), not
from code_A.  Exact integer arithmetic in the hexacosm group.

Setting: S contains a = t^q (q odd) and b = (w, 6k), k >= 1, w != 0.  Phases P_r, r in Z/2q:
g is the lower end of its a-rung in P_r iff (h(g) - r) mod 2q < q.  System for (P_0, P_1): pairs
{kappa(v,0), kappa(v+w,0)}, v in V0 (Z^2 = V0 u (V0+w)); forward gadget from (v, 6qn) along b, hop, b, ..., b;
reverse gadget from (v, 3q + 6qn) along b^-1, hop, ..., b^-1; hop = a^{3 sigma}, sigma = +1 at a lower rung end.

Checks, for random finite F (a few random points of a box) and every r in Z/2q:
 1. the one-step switch M of Lemma S+ (P_r -> P_{r+1} and P_{r+1} -> P_r, the latter two obtained from the base
    system by the automorphism L_{t^r}) is a perfect matching of Cay(Gamma,S) (fixed-point-free involution, every
    pair an S-edge) on the region where it differs from the target phase and its neighbors; it agrees with the
    starting phase on B(F,1); every window contains a gadget (with the constructor's ell = 2e + 6);
 2. the splice of Lemma Sp along the chain P_0 -> ... -> P_x, x = h(k) mod 2q, for random k (with F_{i+1} :=
    F_i u {points where the step-i switch differs from Q_{i+1}}, which is all the proof of Lemma Sp uses), gives a
    perfect matching equal to P_0 on B(F,1) and to P_x off a finite set; and k P_0 = P_{h(k)} (L_k P_r = P_{r+h(k)}).
Negative controls (must fail): 'break1' starts the reverse gadget at (v, q) instead of (v, 3q);
'break2' always hops up (sigma = +1).

Usage: python3 switch_O.py [break1|break2]
"""

import random
import sys
from math import gcd

from gamma import Gamma

MODE = sys.argv[1] if len(sys.argv) > 1 else ''
G = Gamma('hex')


class SystemO:
    def __init__(self, q, w, k, extra=()):
        assert q % 2 == 1 and q > 0 and k >= 1 and w != (0, 0)
        self.q, self.w, self.k = q, w, k
        self.a = (0, 0, q)
        self.b = (w[0], w[1], 6 * k)
        gens = [self.a, self.b] + list(extra)
        S = set()
        for g in gens:
            S.add(g)
            S.add(G.inv(g))
        self.S = sorted(S)
        self.Sset = set(self.S)
        self.L = q // gcd(q, 6 * k)
        self.taus = {(6 * k * i) % q: i for i in range(1, self.L)}
        assert len(self.taus) == self.L - 1 and 0 not in self.taus
        self.fw = w[0] * w[0] + w[1] * w[1]
        e = self.L * (-(-6 * k // q) + 4)
        self.ell = 2 * e + 6
        self.D1 = self.ell + 3
        self.fwd = self.template(start=(0, 0, 0), sign=+1)
        rev_start = (0, 0, q) if MODE == 'break1' else (0, 0, 3 * q)
        self.rev = self.template(start=rev_start, sign=-1)

    # ----- phases -----
    def lower(self, r, g):
        return (g[2] - r) % (2 * self.q) < self.q

    def P(self, r, g):
        return G.mul(g, self.a) if self.lower(r, g) else G.mul(g, G.inv(self.a))

    def other(self, r, g):
        return G.mul(g, G.inv(self.a)) if self.lower(r, g) else G.mul(g, self.a)

    # ----- columns -----
    def col(self, g):
        eps = g[2] % self.q
        return (g[0], g[1], eps), (g[2] - eps) // self.q

    def in_V0(self, x):
        f = x[0] * self.w[0] + x[1] * self.w[1]
        return (f // self.fw) % 2 == 0

    def pair_of(self, colkey):
        """(v, role) if the column lies in G_pi for the pair of v (base system for (P_0, P_1)), else None."""
        x = (colkey[0], colkey[1])
        eps = colkey[2]
        if eps != 0 and eps not in self.taus:
            return None
        if self.in_V0(x):
            return x, 'X0'
        v = (x[0] - self.w[0], x[1] - self.w[1])
        assert self.in_V0(v)
        return v, 'Xw'

    # ----- gadgets -----
    def template(self, start, sign):
        b = self.b if sign > 0 else G.inv(self.b)
        pts = [start]
        g = start
        for i in range(1, self.L + 1):
            g = G.mul(g, b)
            pts.append(g)
            if i <= self.L - 1:
                if MODE == 'break2':
                    sig = 1
                else:
                    sig = 1 if self.lower(0, g) else -1
                g = G.mul(g, G.pow(self.a, 3 * sig))
                pts.append(g)
        return pts

    def instance(self, tmpl, v, s):
        """left-translate by (v,0); right-multiply by t^{q (s - s0)} with s - s0 in 6Z (central)."""
        s0 = self.col(tmpl[0])[1]
        assert (s - s0) % 6 == 0
        sh = (0, 0, self.q * (s - s0))
        return [G.mul(G.mul((v[0], v[1], 0), p), sh) for p in tmpl]


def gadget_parts(sysO, pts):
    """edges (consecutive pairs 0-1, 2-3, ...), holes (first, last), defects (pairs 1-2, 3-4, ...)."""
    edges = [(pts[2 * i], pts[2 * i + 1]) for i in range(len(pts) // 2)]
    defects = [(pts[2 * i - 1], pts[2 * i]) for i in range(1, len(pts) // 2)]
    return edges, defects


def base_switch(sysO, src, F, stats):
    """Lemma S+ for (P,Q) = (P_src, P_{1-src}) in the base system (src in {0,1}).  Returns (dict M on region, Q index)."""
    q = sysO.q
    dst = 1 - src
    S = sysO.S
    B1 = set(F)
    for f in F:
        for s in S:
            B1.add(G.mul(f, s))
    H = {}
    for z in B1:
        ck, j = sysO.col(z)
        pr = sysO.pair_of(ck)
        if pr is None:
            continue
        H.setdefault(pr[0], set()).add(j)
    M = {}
    # gadget roles: (Q,P)-gadget in I-, (P,Q)-gadget in I+; forward = (P_0,P_1), reverse = (P_1,P_0)
    QP = sysO.rev if src == 0 else sysO.fwd
    PQ = sysO.fwd if src == 0 else sysO.rev
    for v, Hv in H.items():
        ivs = []
        for n in sorted(Hv):
            lo, hi = n - sysO.D1, n + sysO.D1
            if ivs and lo <= ivs[-1][1] + 1:
                ivs[-1][1] = max(ivs[-1][1], hi)
            else:
                ivs.append([lo, hi])
        cols = {}
        for X in ((0, 0), sysO.w):
            x = (v[0] + X[0], v[1] + X[1])
            cols[(x[0], x[1], 0)] = 'active'
            for tau in sysO.taus:
                cols[(x[0], x[1], tau)] = 'bridge'
        holes = {ck: [] for ck in cols}
        defects = {ck: [] for ck in cols}
        partner = {}
        for (al, be) in ivs:
            for tmpl, (wlo, whi) in ((QP, (al, al + sysO.ell - 1)), (PQ, (be - sysO.ell + 1, be))):
                s0 = sysO.col(tmpl[0])[1] % 6
                found = None
                for s in range(wlo, whi + 1):
                    if s % 6 != s0:
                        continue
                    pts = sysO.instance(tmpl, v, s)
                    if all(wlo <= sysO.col(p)[1] <= whi for p in pts):
                        found = pts
                        break
                if found is None:
                    stats['no gadget in window'] = stats.get('no gadget in window', 0) + 1
                    continue
                edges, defs = gadget_parts(sysO, found)
                for (p, p2) in edges:
                    if G.mul(G.inv(p), p2) not in sysO.Sset:
                        stats['gadget edge not in S'] = stats.get('gadget edge not in S', 0) + 1
                    partner[p] = p2
                    partner[p2] = p
                ckh0, jh0 = sysO.col(found[0])
                ckh1, jh1 = sysO.col(found[-1])
                if ckh0 not in holes or ckh1 not in holes or cols[ckh0] != 'active' or cols[ckh1] != 'active':
                    stats['hole off the pair'] = stats.get('hole off the pair', 0) + 1
                    continue
                holes[ckh0].append(jh0)
                holes[ckh1].append(jh1)
                for (p1, p2) in defs:
                    c1, j1 = sysO.col(p1)
                    c2, j2 = sysO.col(p2)
                    if c1 != c2 or c1 not in cols or cols[c1] != 'bridge':
                        stats['defect off a bridge'] = stats.get('defect off a bridge', 0) + 1
                        continue
                    defects[c1].append((min(j1, j2), max(j1, j2)))
        lo_all = min(iv[0] for iv in ivs) - 3
        hi_all = max(iv[1] for iv in ivs) + 3
        for ck, kind in cols.items():
            hs = sorted(holes[ck])
            for j in range(lo_all, hi_all + 1):
                g = (ck[0], ck[1], ck[2] + q * j)
                if g in partner:
                    M[g] = partner[g]
                    continue
                if kind == 'active':
                    inside = False
                    for i in range(0, len(hs) - 1, 2):
                        if hs[i] < j < hs[i + 1]:
                            inside = True
                    M[g] = sysO.P(src, g) if inside else sysO.P(dst, g)
                else:
                    ins = any(t1 < j < t2 for (t1, t2) in defects[ck])
                    M[g] = sysO.other(src, g) if ins else sysO.P(src, g)
    return M, dst


def check_matching(sysO, M, default_r, region, stats, key):
    bad = 0
    Mf = lambda g: M[g] if g in M else sysO.P(default_r, g)
    for g in region:
        m = Mf(g)
        if m == g or Mf(m) != g or G.mul(G.inv(g), m) not in sysO.Sset:
            bad += 1
    stats[key] = stats.get(key, 0) + bad
    return bad


def transported_switch(sysO, r, up, F, stats):
    """switch P_r -> P_{r+1} (up) or P_{r+1} -> P_r (down) via L_{t^r} applied to the base system."""
    tr = (0, 0, r)
    tinv = (0, 0, -r)
    F0 = [G.mul(tinv, f) for f in F]
    src = 0 if up else 1
    M0, dst = base_switch(sysO, src, F0, stats)
    M = {G.mul(tr, g): G.mul(tr, m) for g, m in M0.items()}
    return M, (r + dst) % (2 * sysO.q), (r + src) % (2 * sysO.q)


def one_step_checks(sysO, rnd, ntrials, stats):
    q = sysO.q
    for _ in range(ntrials):
        F = [(rnd.randint(-6, 6), rnd.randint(-6, 6), rnd.randint(-40, 40)) for _ in range(rnd.randint(1, 4))]
        B1 = set(F)
        for f in F:
            for s in sysO.S:
                B1.add(G.mul(f, s))
        for r in range(2 * q):
            for up in (True, False):
                M, rdst, rsrc = transported_switch(sysO, r, up, F, stats)
                region = set(M)
                for g in list(M):
                    region.add(sysO.P(rdst, g))
                    region.add(M[g])
                check_matching(sysO, M, rdst, region, stats, 'one-step: not a perfect matching')
                Mf = lambda g: M[g] if g in M else sysO.P(rdst, g)
                stats['one-step: disagrees with start phase on B(F,1)'] = stats.get(
                    'one-step: disagrees with start phase on B(F,1)', 0) + sum(1 for z in B1 if Mf(z) != sysO.P(rsrc, z))
                stats['one-step switches'] = stats.get('one-step switches', 0) + 1


def tl_checks(sysO, rnd, ntrials, stats):
    q = sysO.q
    for _ in range(ntrials):
        k = (rnd.randint(-5, 5), rnd.randint(-5, 5), rnd.randint(-30, 30))
        # L_k P_0 = P_{h(k)}
        for _ in range(20):
            g = (rnd.randint(-9, 9), rnd.randint(-9, 9), rnd.randint(-60, 60))
            kinv = G.inv(k)
            lhs = G.mul(k, sysO.P(0, G.mul(kinv, g)))
            if lhs != sysO.P(k[2] % (2 * q), g):
                stats['L_k P_0 != P_h(k)'] = stats.get('L_k P_0 != P_h(k)', 0) + 1
        x = k[2] % (2 * q)
        steps = [(i, True) for i in range(x)] if x <= q else [((-i - 1) % (2 * q), False) for i in range(2 * q - x)]
        F = [(rnd.randint(-6, 6), rnd.randint(-6, 6), rnd.randint(-40, 40)) for _ in range(rnd.randint(1, 3))]
        B1 = set(F)
        for f in F:
            for s in sysO.S:
                B1.add(G.mul(f, s))
        Mcur, rcur = {}, 0
        Fi = set(B1)
        for (r, up) in steps:
            Mp, rdst, rsrc = transported_switch(sysO, r, up, sorted(Fi), stats)
            assert rsrc == rcur
            Mpf = lambda g: Mp[g] if g in Mp else sysO.P(rdst, g)
            Mcurf = lambda g, Mc=Mcur, rc=rcur: Mc[g] if g in Mc else sysO.P(rc, g)
            new = {}
            for z in Fi:
                new[z] = Mcurf(z)
            for z, m in Mp.items():
                if z not in Fi:
                    new[z] = m
            Fi = Fi | {z for z, m in Mp.items() if m != sysO.P(rdst, z)}
            Mcur, rcur = new, rdst
        assert rcur == x
        region = set(Mcur)
        for g in list(Mcur):
            region.add(sysO.P(rcur, g))
            region.add(Mcur[g])
        check_matching(sysO, Mcur, rcur, region, stats, '(TL): not a perfect matching')
        Mf = lambda g: Mcur[g] if g in Mcur else sysO.P(rcur, g)
        stats['(TL): disagrees with P_0 on B(F,1)'] = stats.get('(TL): disagrees with P_0 on B(F,1)', 0) + sum(
            1 for z in B1 if Mf(z) != sysO.P(0, z))
        stats['(TL) instances'] = stats.get('(TL) instances', 0) + 1
        stats['(TL) steps'] = stats.get('(TL) steps', 0) + len(steps)


def main():
    rnd = random.Random(7)
    cases = [(1, (1, 0), 1, ()), (5, (1, 0), 1, ()), (5, (1, 1), 1, ()), (7, (1, 0), 1, ()), (5, (2, -1), 2, ()),
             (7, (0, 1), 1, ()), (3, (1, 0), 1, ((1, 0, 1),)), (9, (1, -1), 1, ((0, 1, 2),)), (11, (1, 0), 1, ()),
             (15, (1, 2), 1, ((1, 0, 2),)), (5, (1, 0), 5, ((0, 1, 6),))]
    total = 0
    for (q, w, k, extra) in cases:
        sysO = SystemO(q, w, k, extra)
        gen = G.generates(sysO.S)
        stats = {}
        one_step_checks(sysO, rnd, 6 if q <= 7 else 3, stats)
        tl_checks(sysO, rnd, 8 if q <= 7 else 3, stats)
        bad = sum(v for kk, v in stats.items() if kk not in ('one-step switches', '(TL) instances', '(TL) steps'))
        total += bad
        print(f'q={q} w={w} k={k} extra={extra} generates={gen} L={sysO.L} ell={sysO.ell}: '
              + ', '.join(f'{kk}={v}' for kk, v in sorted(stats.items())) + f'  -> bad={bad}')
    print('TOTAL bad =', total, '(mode: %s)' % (MODE or 'normal'))


if __name__ == '__main__':
    main()
