r"""Evidence for Theorem O (hexacosm): the transition system for (P_0, P_1) of my own route
(Section 5 of blind_reconstruction_B.md) and the one-step switch of Lemma S built from it.

a = t^q (q odd), b = (w, 6k), w != 0, k != 0.  Columns kappa(v, eps) = {(v, eps + q j)}.
Phases P_r: g matched upward (to g a) iff (h(g) - r) mod 2q in [0, q-1].
Pairs {kappa(v,0), kappa(v+w,0)}, v in V0 (Z^2 = V0 disjoint-union V0 + w); bridges kappa(v,e), kappa(v+w,e),
e in (gZ/q) \ 0, g = gcd(q, 6k).  Route R+ (s = 0 mod 6, b-steps) and R- (s = 3 mod 6, b^{-1}-steps), with hops of
3 positions on bridges; unused bridges get trivial defects (t, t+1), t even.

Checks: every gadget (edges in S, holes and defects of the right parity, all endpoints distinct, end column is the
partner column, bridges distinct); D and ell computed; then, for random finite F, the switched matching M of Lemma S:
an involution without fixed points made of S-edges on a region containing all modified vertices, M = P near F
(on B(F,1)), M = Q outside B(F, r1) with r1 = D + ell + 1.  Negative control: hole parity flipped.
Run: nice -n 10 python3 theorem_O.py [ntrials]
Evidence only.
"""
import sys
import math
import random
from collections import deque
from gammagrp import Group, generates, sym, egcd

G = Group("hex")


class SystemO:
    def __init__(self, q, w, k, S, break_parity=False):
        assert q % 2 == 1 and q >= 1 and w != (0, 0) and k != 0
        self.q, self.w, self.k = q, w, k
        self.b = (w[0], w[1], 6 * k)
        self.binv = G.inv(self.b)
        self.a = (0, 0, q)
        self.S = S
        self.Sset = set(S)
        for x in (self.a, G.inv(self.a), self.b, self.binv):
            assert x in self.Sset
        g = math.gcd(q, 6 * k)
        self.g, self.L, self.m = g, q // g, 6 * k // g
        m0 = math.gcd(abs(w[0]), abs(w[1]))
        w0 = (w[0] // m0, w[1] // m0)
        x, y, gg = egcd(w0[0], w0[1])
        assert x * w0[0] + y * w0[1] == 1
        self.lam, self.m0 = (x, y), m0
        self.btypes = sorted({(6 * k * i) % q for i in range(1, self.L)})
        assert len(self.btypes) == self.L - 1 and 0 not in self.btypes
        self.break_parity = break_parity

    # ---- columns, pairs ----
    def inV0(self, v):
        lv = self.lam[0] * v[0] + self.lam[1] * v[1]
        return (lv // self.m0) % 2 == 0

    def col(self, z):
        e = z[2] % self.q
        return (z[0], z[1]), e, (z[2] - e) // self.q

    def pt(self, v, e, j):
        return (v[0], v[1], e + self.q * j)

    def pair_of(self, v, e):
        """(base v0 of the pair, role) or None.  role in 'y', 'yp', ('br', side, e)."""
        w = self.w
        if e == 0:
            if self.inV0(v):
                return v, "y"
            v0 = (v[0] - w[0], v[1] - w[1])
            assert self.inV0(v0)
            return v0, "yp"
        if e % self.g != 0:
            return None
        if self.inV0(v):
            return v, ("br", 0, e)
        v0 = (v[0] - w[0], v[1] - w[1])
        assert self.inV0(v0)
        return v0, ("br", 1, e)

    def bridges(self, v0):
        w = self.w
        out = []
        for e in self.btypes:
            out.append((v0, e))
            out.append(((v0[0] + w[0], v0[1] + w[1]), e))
        return out

    # ---- phases ----
    def phase_partner(self, r, z):
        q = self.q
        if (z[2] - r) % (2 * q) < q:
            return G.mul(z, self.a)
        return G.mul(z, G.inv(self.a))

    # ---- gadgets ----
    def route(self, v0, s, sign):
        """sign +1: R+ from y(s), s = 0 mod 6; sign -1: R- from y(s), s = 3 mod 6."""
        step = self.b if sign > 0 else self.binv
        cur = self.pt(v0, 0, s)
        edges, defects = [], {}
        for i in range(1, self.L + 1):
            nxt = G.mul(cur, step)
            edges.append((cur, nxt))
            if i == self.L:
                end = nxt
                break
            v, e, p = self.col(nxt)
            assert e != 0 and e % self.g == 0, "route left the bridge types"
            assert (v, e) not in defects, "bridge used twice"
            sig = 1 if p % 2 == 0 else -1
            hop = self.pt(v, e, p + 3 * sig)
            defects[(v, e)] = (min(p, p + 3 * sig), max(p, p + 3 * sig))
            cur = hop
        v, e, sp = self.col(end)
        assert e == 0 and v == (v0[0] + self.w[0], v0[1] + self.w[1]), ("end column", v0, s, sign, v, e)
        return edges, defects, sp

    def gadget(self, v0, s, sign):
        """Full (H2*) gadget: route + trivial defects on unused bridges placed at the least even t >= lo."""
        edges, defects, sp = self.route(v0, s, sign)
        return edges, defects, sp

    def complete(self, v0, edges, defects, lo):
        edges = list(edges)
        defects = dict(defects)
        for (v, e) in self.bridges(v0):
            if (v, e) not in defects:
                t = lo if lo % 2 == 0 else lo + 1
                defects[(v, e)] = (t, t + 1)
                edges.append((self.pt(v, e, t), self.pt(v, e, t + 1)))
        return edges, defects

    def gadget_positions(self, s, sp, defects):
        ps = [s, sp]
        for (t1, t2) in defects.values():
            ps += [t1, t2]
        return min(ps), max(ps)

    def find_gadget(self, v0, lo, hi, orient):
        """orient (rlo, rhi) in {(0,1),(1,0)}: least gadget with all positions in [lo, hi]."""
        sign, res = (1, 0) if orient == (0, 1) else (-1, 3)
        if self.break_parity:
            res = (res + 1) % 6
        s = lo + ((res - lo) % 6)
        while s <= hi:
            edges, defects, sp = self.route(v0, s, sign)
            mn, mx = self.gadget_positions(s, sp, defects)
            if mn >= lo and mx <= hi and hi - lo >= 2:
                edges, defects = self.complete(v0, edges, defects, lo)
                return edges, defects, s, sp
            s += 6
        return None


def bfs_ball(S, centers, radius):
    dist = {c: 0 for c in centers}
    dq = deque(centers)
    while dq:
        x = dq.popleft()
        d = dist[x]
        if d == radius:
            continue
        for s in S:
            y = G.mul(x, s)
            if y not in dist:
                dist[y] = d + 1
                dq.append(y)
    return dist


def word_lengths(S, targets, rmax=60):
    targets = set(targets)
    dist = {(0, 0, 0): 0}
    dq = deque([(0, 0, 0)])
    found = {}
    while dq and len(found) < len(targets):
        x = dq.popleft()
        d = dist[x]
        if x in targets:
            found[x] = d
        if d == rmax:
            continue
        for s in S:
            y = G.mul(x, s)
            if y not in dist:
                dist[y] = d + 1
                dq.append(y)
    return found


def constants(sysO):
    """D: max pairwise distance among y(j), y'(j), z(j) (all bridges), over j mod 6;
    ell: least length such that every window contains a gadget of each orientation."""
    q, w = sysO.q, sysO.w
    v0 = (0, 0)
    assert sysO.inV0(v0)
    diffs = set()
    for j in range(6):
        pts = [sysO.pt(v0, 0, j), sysO.pt(w, 0, j)] + [sysO.pt(v, e, j) for (v, e) in sysO.bridges(v0)]
        for x in pts:
            for y in pts:
                if x != y:
                    diffs.add(G.mul(G.inv(x), y))
    wl = word_lengths(sysO.S, diffs)
    assert len(wl) == len(diffs), "increase rmax"
    D = max(wl.values()) if wl else 1
    # ell: the gadget geometry depends on v0 only through translation; positions depend on s only
    best = 0
    for orient in ((0, 1), (1, 0)):
        for lo in range(0, 12):
            ell = 3
            while sysO.find_gadget(v0, lo, lo + ell - 1, orient) is None:
                ell += 1
            best = max(best, ell)
    return D, best


def check_all_gadgets(sysO, trials=200):
    """direct check of the (H2*) gadget properties for random v0, s, both orientations."""
    bad = 0
    for _ in range(trials):
        v0 = (random.randint(-20, 20), random.randint(-20, 20))
        if not sysO.inV0(v0):
            v0 = (v0[0] - sysO.w[0], v0[1] - sysO.w[1])
        for orient in ((0, 1), (1, 0)):
            lo = random.randint(-50, 50)
            r = sysO.find_gadget(v0, lo, lo + 400, orient)
            assert r is not None
            edges, defects, s, sp = r
            rlo = orient[0]
            pts = []
            for (x, y) in edges:
                if G.mul(G.inv(x), y) not in sysO.Sset:
                    bad += 1
                pts += [x, y]
            if len(set(pts)) != len(pts):
                bad += 1
            # holes: y(s) and y'(sp), parity of a hole for (P_rlo, P_rhi) on type-0 columns:
            # h(y(s)) = q s = rlo*q mod 2q  <=> s = rlo mod 2
            if s % 2 != rlo or sp % 2 != rlo:
                bad += 1
            # defects: t1 even (pi(P0) = pi(P1) = 0 on passive columns), t2 odd, t1 < t2
            for (v, e), (t1, t2) in defects.items():
                if not (t1 < t2 and t1 % 2 == 0 and t2 % 2 == 1):
                    bad += 1
                if sysO.pair_of(v, e)[0] != v0:
                    bad += 1
            # the gadget's endpoint set is exactly holes + defect endpoints
            want = {sysO.pt(v0, 0, s), sysO.pt((v0[0] + sysO.w[0], v0[1] + sysO.w[1]), 0, sp)}
            for (v, e), (t1, t2) in defects.items():
                want.add(sysO.pt(v, e, t1))
                want.add(sysO.pt(v, e, t2))
            if want != set(pts):
                bad += 1
            # P_rlo and P_rhi: active columns differ, bridges agree
            for (v, e) in defects:
                z = sysO.pt(v, e, 0)
                if sysO.phase_partner(0, z) != sysO.phase_partner(1, z):
                    bad += 1
            z = sysO.pt(v0, 0, 0)
            if sysO.phase_partner(0, z) == sysO.phase_partner(1, z):
                bad += 1
    return bad


def switch(sysO, F, rP, rQ, D, ell):
    """Lemma S: M = P_rP near F, P_rQ far.  Returns (partner function, data)."""
    S = sysO.S
    B1 = set(F)
    for f in F:
        for s in S:
            B1.add(G.mul(f, s))
    H = {}
    for z in B1:
        v, e, j = sysO.col(z)
        po = sysO.pair_of(v, e)
        if po is not None:
            H.setdefault(po[0], set()).add(j)
    D0 = ell
    gp = {}
    defects_by_col = {}
    holes_by_col = {}
    spans = {}
    for v0, Hp in H.items():
        pts = sorted(Hp)
        Js = []
        for n in pts:
            lo, hi = n - D0, n + D0
            if Js and lo <= Js[-1][1] + 1:
                Js[-1][1] = max(Js[-1][1], hi)
            else:
                Js.append([lo, hi])
        spans[v0] = (Js[0][0], Js[-1][1])
        for (al, be) in Js:
            for (lo, hi, orient) in ((al, al + ell - 1, (rQ, rP)), (be - ell + 1, be, (rP, rQ))):
                r = sysO.find_gadget(v0, lo, hi, orient)
                assert r is not None, "no gadget in window"
                edges, defects, s, sp = r
                for (x, y) in edges:
                    assert x not in gp and y not in gp
                    gp[x] = y
                    gp[y] = x
                for key, (t1, t2) in defects.items():
                    defects_by_col.setdefault(key, []).append((t1, t2))
                vy = v0
                vyp = (v0[0] + sysO.w[0], v0[1] + sysO.w[1])
                holes_by_col.setdefault(vy, []).append(s)
                holes_by_col.setdefault(vyp, []).append(sp)

    def partner(z):
        if z in gp:
            return gp[z]
        v, e, j = sysO.col(z)
        po = sysO.pair_of(v, e)
        if po is not None and po[0] in H:
            role = po[1]
            if role in ("y", "yp"):
                hs = holes_by_col.get(v, [])
                below = sum(1 for x in hs if x < j)
                r = rQ if below % 2 == 0 else rP
                return sysO.phase_partner(r, z)
            for (t1, t2) in defects_by_col.get((v, e), []):
                if t1 < j < t2:
                    # the other perfect matching of the bridge: rungs {j, j+1} with j odd
                    return sysO.pt(v, e, j + 1) if j % 2 == 1 else sysO.pt(v, e, j - 1)
            return sysO.phase_partner(rQ, z)
        return sysO.phase_partner(rQ, z)

    return partner, H, spans, B1


def check_switch(sysO, F, rP, rQ, D, ell, ballr1):
    partner, H, spans, B1 = switch(sysO, F, rP, rQ, D, ell)
    region = set(B1)
    for v0, (lo, hi) in spans.items():
        cols = [(v0, 0), ((v0[0] + sysO.w[0], v0[1] + sysO.w[1]), 0)] + sysO.bridges(v0)
        for (v, e) in cols:
            for j in range(lo - 8, hi + 9):
                region.add(sysO.pt(v, e, j))
    bad = 0
    modified = 0
    for z in region:
        p = partner(z)
        if p == z or partner(p) != z or G.mul(G.inv(z), p) not in sysO.Sset:
            bad += 1
        if p != sysO.phase_partner(rQ, z):
            modified += 1
            if z not in ballr1:
                bad += 1
    for z in B1:
        if partner(z) != sysO.phase_partner(rP, z):
            bad += 1
    return bad, modified


def main():
    ntr = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    random.seed(12345)
    cases = [
        # (q, w, k, extra generators to make S generate Gamma)
        (5, (1, 0), 1, []),
        (5, (1, 1), 1, []),
        (3, (1, 0), 1, [(1, 0, 2)]),
        (7, (1, 0), -1, []),
        (9, (2, 1), 1, [(1, 0, 4)]),
        (1, (1, 0), 1, []),
        (15, (1, 0), 1, [(0, 1, 2)]),
        (5, (0, 2), 2, [(1, 0, 4)]),
    ]
    total_bad = 0
    for (q, w, k, extra) in cases:
        gens = [(0, 0, q), (w[0], w[1], 6 * k)] + extra
        S = sym(gens, G)
        gen_ok = generates(G, S)
        sysO = SystemO(q, w, k, S)
        D, ell = constants(sysO)
        r1 = D + ell + 1
        gb = check_all_gadgets(sysO, 100)
        nb = 0
        nmod = 0
        for trial in range(ntr):
            F = []
            c = (random.randint(-3, 3), random.randint(-3, 3), random.randint(-20, 20))
            for _ in range(random.randint(1, 5)):
                F.append((c[0] + random.randint(-3, 3), c[1] + random.randint(-3, 3), c[2] + random.randint(-15, 15)))
            ball = bfs_ball(S, F, r1)
            for (rP, rQ) in ((0, 1), (1, 0)):
                b_, m_ = check_switch(sysO, F, rP, rQ, D, ell, ball)
                nb += b_
                nmod += m_
        print(f"q={q} w={w} k={k} extra={extra} generates={gen_ok} L={sysO.L} bridges/pair={2*(sysO.L-1)} "
              f"D={D} ell={ell} r1={r1}: gadget defects={gb}, switch defects={nb} (modified vertices {nmod})",
              flush=True)
        total_bad += gb + nb
    # negative control: wrong hole residue
    q, w, k = 5, (1, 0), 1
    S = sym([(0, 0, q), (w[0], w[1], 6 * k)], G)
    bad_sys = SystemO(q, w, k, S, break_parity=True)
    try:
        gb = check_all_gadgets(bad_sys, 30)
    except AssertionError as e:
        gb = "assertion: " + str(e)[:60]
    print("negative control (holes at s = 1 or 4 mod 6):", gb)
    print("TOTAL BAD (positive cases):", total_bad)


if __name__ == "__main__":
    main()
