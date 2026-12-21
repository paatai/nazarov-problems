"""Hostile audit D, items 1 and 9: an independent finite-torus implementation of the construction of Lemma T (§4.3),
written from the text (not from code_D), with adversarial sets A.

Model. Gamma_fin = (Z/L)^2 x| Z/H (o | H, L and H even). Points are group elements in Cayley coordinates (edges {g, gs});
a structure transported from the base point k is its left translate L_k (phi_{phi_x(k)} = phi_x o L_k), so the phases
are p_K = R_{chi(o_K)}, q_L = R_{chi(o_L)}, and the pairing of C is L_{b_C}(P).
Column systems: a = t, b = (u, m') with pairs {kappa_v, kappa_{v+u}}, lambda(v) even, bases x = (v,0), x' = x b.
  b = e1           : Theorem A (S = {t, e1}^{+-1}), switches at s = s'.
  b = t^2 e1       : Theorem B'' example (S = {t, t^2 e1}^{+-1}); in the hexacosm half of the switches are skew.
Rules (A), (Bfar), (Buf), labels N/F/M, M-runs, least switch (s, s') of the right type with s, s' in [alpha+1, beta-1],
exactly as in §4.3; positions are cyclic (columns are cycles of length H); every column meets A (a slab), so no M-run
wraps around.
Checks: the partner map is a fixed-point-free involution along Cayley edges (a perfect matching of the torus graph).
Negative control ('break'): take the least switch edge of the wrong type; the check must fail.
Run: python3 torus_lemma_T.py [break]
"""
import random
import sys
from collections import deque

from gamma_group import RHO, ORDER, mmul, mvec, I2

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'


class Torus:
    def __init__(self, name, L, H):
        self.L, self.H, self.o = L, H, ORDER[name]
        assert H % self.o == 0 and L % 2 == 0 and H % 2 == 0
        self.pw = [I2]
        for _ in range(self.o - 1):
            self.pw.append(mmul(RHO[name], self.pw[-1]))

    def mul(self, g, h):
        w = mvec(self.pw[g[2] % self.o], (h[0], h[1]))
        return ((g[0] + w[0]) % self.L, (g[1] + w[1]) % self.L, (g[2] + h[2]) % self.H)

    def inv(self, g):
        w = mvec(self.pw[(-g[2]) % self.o], (g[0], g[1]))
        return ((-w[0]) % self.L, (-w[1]) % self.L, (-g[2]) % self.H)


def run(name, bvec, lam, L, H, D, ell, seed, shape):
    rnd = random.Random(seed)
    T = Torus(name, L, H)
    t, ti = (0, 0, 1), (0, 0, H - 1)
    b = (bvec[0] % L, bvec[1] % L, bvec[2] % H)
    S = [t, ti, b, T.inv(b)]
    c, R = D, 4 * D + ell + 2
    pts = [(x, y, n) for x in range(L) for y in range(L) for n in range(H)]
    nb = {g: [T.mul(g, s) for s in S] for g in pts}
    chi = lambda g: g[2] % 2
    # adversarial A: a slab (every column meets A) with pits of random depth, a rough zone just above it (islands and
    # isolated points), and islands at separated heights; thick A-free layers in between contain B_far, so columns
    # cross buffer components in both orientations (N below F and F below N)
    A = set()
    slab = rnd.randint(6, 10)
    hd = lambda z, cz: min(abs(z - cz), L - abs(z - cz))
    for g in pts:
        if g[2] < slab:
            A.add(g)
    for _ in range(shape['pits']):
        cx, cy, r, depth = rnd.randrange(L), rnd.randrange(L), rnd.randint(0, 3), rnd.randint(1, slab - 1)
        for g in pts:
            if slab - depth <= g[2] < slab and hd(g[0], cx) <= r and hd(g[1], cy) <= r:
                A.discard(g)
    rough = slab + 2 * R
    for _ in range(shape['rough']):
        cx, cy, cn, r, rv = rnd.randrange(L), rnd.randrange(L), rnd.randrange(slab, rough), rnd.randint(0, 3), rnd.randint(0, 3)
        for g in pts:
            if hd(g[0], cx) <= r and hd(g[1], cy) <= r and abs(g[2] - cn) <= rv:
                A.add(g)
    levels = [rough + 3 * R + i * 4 * R for i in range(shape['levels']) if rough + 3 * R + i * 4 * R < H - 3 * R]
    for cn in levels:
        for _ in range(shape['islands']):
            cx, cy, r, rv = rnd.randrange(L), rnd.randrange(L), rnd.randint(0, 4), rnd.randint(0, 5)
            dn = rnd.randint(-R // 2, R // 2)
            for g in pts:
                if hd(g[0], cx) <= r and hd(g[1], cy) <= r and abs(g[2] - cn - dn) <= rv:
                    A.add(g)
    # delta
    delta = {g: None for g in pts}
    dq = deque()
    for g in A:
        delta[g] = 0
        dq.append(g)
    while dq:
        g = dq.popleft()
        for h in nb[g]:
            if delta[h] is None:
                delta[h] = delta[g] + 1
                dq.append(h)
    order = {g: i for i, g in enumerate(rnd.sample(pts, len(pts)))}

    def components(members):
        comp, out = {}, []
        for g in members:
            if g in comp:
                continue
            cid = len(out)
            comp[g] = cid
            lst, dq2 = [g], deque([g])
            while dq2:
                x = dq2.popleft()
                for h in nb[x]:
                    if h in members and h not in comp:
                        comp[h] = cid
                        lst.append(h)
                        dq2.append(h)
            out.append(lst)
        return comp, out

    Kset = {g for g in pts if delta[g] <= R}
    Bset = {g for g in pts if delta[g] >= 1}
    Buf = {g for g in pts if 1 <= delta[g] <= R}
    Kc, Kl = components(Kset)
    Lc, Ll = components(Bset)
    Cc, Cl = components(Buf)
    oK = [min(k, key=order.get) for k in Kl]
    oL = [min(l, key=order.get) for l in Ll]
    partner = {}
    rung = lambda g, pi: T.mul(g, t) if chi(g) == pi else T.mul(g, ti)
    for g in pts:
        if delta[g] == 0:
            partner[g] = rung(g, chi(oK[Kc[g]]))
        elif delta[g] > R:
            partner[g] = rung(g, chi(oL[Lc[g]]))
    u = (bvec[0], bvec[1])
    stats = {'C': len(Cl), 'C_switching': 0, 'switches': 0, 'N_below': 0, 'F_below': 0, 'skew': 0}
    for C in Cl:
        Cset = set(C)
        p = chi(oK[Kc[C[0]]])
        q = chi(oL[Lc[C[0]]])
        if p == q:
            for g in C:
                partner[g] = rung(g, p)
            continue
        stats['C_switching'] += 1
        k = min(C, key=order.get)
        kinv = T.inv(k)
        pairs = {}
        for g in C:
            g0 = T.mul(kinv, g)
            v0 = (g0[0], g0[1])
            if (lam[0] * v0[0] + lam[1] * v0[1]) % 2 == 0:
                v = v0
            else:
                v = ((v0[0] - u[0]) % L, (v0[1] - u[1]) % L)
            x = (v[0], v[1], 0)
            pairs[v] = (T.mul(k, x), T.mul(k, T.mul(x, b)))
        for v, (x, xp) in pairs.items():
            y = [x]
            yp = [xp]
            for j in range(1, H):
                y.append(T.mul(y[-1], t))
                yp.append(T.mul(yp[-1], t))
            inC = [y[j] in Cset or yp[j] in Cset for j in range(H)]
            lab = [None] * H
            for j in range(H):
                if inC[j]:
                    lo, hi = min(delta[y[j]], delta[yp[j]]), max(delta[y[j]], delta[yp[j]])
                    lab[j] = 'N' if lo <= c else ('F' if hi >= R + 1 - c else 'M')
            assert 'M' not in lab or any(l in ('N', 'F') for l in lab)
            phase_y = [None] * H
            phase_yp = [None] * H
            holes = {}
            for j in range(H):
                if lab[j] == 'N':
                    phase_y[j] = phase_yp[j] = p
                elif lab[j] == 'F':
                    phase_y[j] = phase_yp[j] = q
            j0 = next(j for j in range(H) if lab[j] in ('N', 'F'))
            j = 0
            while j < H:
                jj = (j0 + j) % H
                if lab[jj] != 'M':
                    j += 1
                    continue
                run_len = 0
                while lab[(jj + run_len) % H] == 'M':
                    run_len += 1
                alpha = jj
                xlo, xhi = lab[(alpha - 1) % H], lab[(alpha + run_len) % H]
                assert xlo in ('N', 'F') and xhi in ('N', 'F')
                ph_lo = p if xlo == 'N' else q
                ph_hi = p if xhi == 'N' else q
                idx = [(alpha + i) % H for i in range(run_len)]
                if ph_lo == ph_hi:
                    for i in idx:
                        phase_y[i] = phase_yp[i] = ph_lo
                else:
                    assert run_len >= ell + 2, 'Claim 4 violated'
                    want = ph_lo if not BREAK else 1 - ph_lo
                    best = None
                    for i in range(1, run_len - 1):
                        for i2 in range(max(1, i - 8), min(run_len - 1, i + 9)):
                            s, s2 = idx[i], idx[i2]
                            if T.mul(T.inv(y[s]), yp[s2]) in S and chi(y[s]) == want and chi(yp[s2]) == want:
                                best = (i, i2)
                                break
                        if best is not None:
                            break
                    assert best is not None, 'no switch found'
                    i, i2 = best
                    s, s2 = idx[i], idx[i2]
                    for r in range(run_len):
                        phase_y[idx[r]] = ph_lo if r < i else ph_hi
                        phase_yp[idx[r]] = ph_lo if r < i2 else ph_hi
                    holes[y[s]] = yp[s2]
                    holes[yp[s2]] = y[s]
                    stats['switches'] += 1
                    stats['N_below' if xlo == 'N' else 'F_below'] += 1
                    stats['skew'] += (s != s2)
                j += run_len
            for jj in range(H):
                for pt, ph in ((y[jj], phase_y[jj]), (yp[jj], phase_yp[jj])):
                    if pt in Cset:
                        partner[pt] = holes[pt] if pt in holes else rung(pt, ph)
    bad = 0
    for g in pts:
        h = partner.get(g)
        if h is None or h == g or partner.get(h) != g or T.mul(T.inv(g), h) not in S:
            bad += 1
    return bad, stats, len(A)


if __name__ == '__main__':
    tot = 0
    cases = [('tri', (1, 0, 0), (1, 0), 3, 6), ('hex', (1, 0, 0), (1, 0), 3, 6),
             ('tri', (-1, -1, 2), (-1, 0), 3, 6), ('hex', (0, 1, 2), (0, 1), 5, 10)]
    shapes = [{'pits': 8, 'rough': 12, 'levels': 2, 'islands': 1},
              {'pits': 20, 'rough': 30, 'levels': 2, 'islands': 3},
              {'pits': 3, 'rough': 0, 'levels': 1, 'islands': 6}]
    seeds = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    agg = {}
    for ci, (name, bvec, lam, D, ell) in enumerate(cases):
        R = 4 * D + ell + 2
        H = 14 * R
        H += (-H) % 6
        for si, shape in enumerate(shapes):
            for sd in range(seeds):
                seed = 1000 * ci + 10 * si + sd
                bad, st, na = run(name, bvec, lam, 24, H, D, ell, seed, shape)
                tot += bad
                key = (name, bvec)
                a = agg.setdefault(key, [0, 0, 0, 0, 0, 0])
                for i, kk in enumerate(('C_switching', 'switches', 'N_below', 'F_below', 'skew')):
                    a[i] += st[kk]
                a[5] += 1
                print(f'{name} b={bvec} L=24 H={H} R={R} |A|={na} shape={si} seed={seed}: buffer comps={st["C"]} '
                      f'(switching {st["C_switching"]}), switches={st["switches"]} (N below {st["N_below"]}, '
                      f'F below {st["F_below"]}, skew {st["skew"]}), bad={bad}', flush=True)
    for key, a in agg.items():
        print(f'{key}: {a[5]} instances, switching components {a[0]}, switches {a[1]} '
              f'(N below {a[2]}, F below {a[3]}, skew {a[4]})')
    print('TOTAL bad =', tot)
