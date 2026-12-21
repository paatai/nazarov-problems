"""Hostile audit D, items 7 and 9: an independent finite-torus implementation of the construction of Lemma T* (§4.5,
items (i)-(v)) with the transition systems of Theorems D, D' and D'' (§6.5), written from the text (not from code_D).
The gadgets come from check_gadgets.build (itself written from the text and checked there).

Cayley coordinates as in torus_lemma_T.py: phases p_K = R^(r_0 + h(o_K) mod 4) (P_0 = R^(r_0), L_k R^(r) = R^(r + h(k)),
r_0 = seed mod 4, so that all four cases occur even when o_K or o_L is b_C); the
transition system of C is the base system for (R^(r_p - h(b_C)), R^(r_q - h(b_C))) translated by b_C. Labels use the
min / max of delta over y(j), y'(j) and the bridge points z^i(j). In an M-run with different phases at its ends, the
least gadget with all positions in [alpha+1, beta-1] is used; bridge points strictly inside a defect take the other
matching of their column, all other passive points take p|beta = q|beta.
Checks: fixed-point-free involution along Cayley edges. Negative control ('break'): holes shifted by one (as in
check_gadgets.py); the check must fail.
Run: python3 torus_lemma_Tstar.py [ok|break] [seeds] [extra]   ('extra': D' with h = -5, 5 and D'' with h = -5)
"""
import random
import sys
from collections import deque

from gamma_group import Group
from check_gadgets import build, cases_D, cases_Dp, V0_factory, add, neg
from torus_lemma_T import Torus

MODE = sys.argv[1] if len(sys.argv) > 1 else 'ok'


def pair_lookup(theory, case, pars, rho, v1, eps):
    """Base column kappa(v1, eps) -> (key v, role) for the transition system of the given case; None if passive and not
    a bridge. Roles: 'y', 'yp' (active), 'z', 'z1', 'z2' (bridges)."""
    mv = lambda m, x: (m[0][0] * x[0] + m[0][1] * x[1], m[1][0] * x[0] + m[1][1] * x[1])
    sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
    if theory == 'D':
        d0, d1 = (1, 0), mv(rho, (1, 0))
        if case == 1:
            return (v1, 'y') if eps == 0 else (sub(v1, d0), 'yp')
        if case == 2:
            return (v1, 'y') if eps == 1 else (sub(v1, d0), 'yp')
        act = 0 if case == 3 else 1
        if eps == act:
            return (v1, 'y') if v1[0] % 2 == 0 else (sub(v1, add(d0, d1)), 'yp')
        v = sub(v1, d0)
        return (v, 'z') if v[0] % 2 == 0 else None
    if theory == 'Dp':
        w = pars['w']
        rw = mv(rho, w)
        Delta = add(w, rw)
        inV0 = V0_factory(Delta)
        if case == 1:
            return (v1, 'y') if eps == 0 else (sub(v1, w), 'yp')
        if case == 2:
            return (v1, 'y') if eps == 1 else (sub(v1, rw), 'yp')
        act = 0 if case == 3 else 1
        if eps == act:
            return (v1, 'y') if inV0(v1) else (sub(v1, Delta), 'yp')
        v = sub(v1, w if case == 3 else rw)
        return (v, 'z') if inV0(v) else None
    if theory == 'Dpp':
        wb = pars['wb']
        if case == 1:
            return (v1, 'y') if eps == 0 else (v1, 'yp')
        if case == 2:
            return (v1, 'y') if eps == 1 else (v1, 'yp')
        Delta = mv(rho, wb) if case == 3 else wb
        inV0 = V0_factory(Delta)
        act = 0 if case == 3 else 1
        if eps == act:
            return (v1, 'y') if inV0(v1) else (sub(v1, Delta), 'yp')
        return (v1, 'z1') if inV0(v1) else (sub(v1, Delta), 'z2')


def run(theory, name, pars, S_inf, cases_of, L, H, D, ell, seed, shape, vs, r0=0):
    rnd = random.Random(seed)
    G = Group(name)
    T = Torus(name, L, H)
    assert H % 12 == 0
    red = lambda g: (g[0] % L, g[1] % L, g[2] % H)
    S = [red(s) for s in S_inf]
    c, R = D, 4 * D + ell + 2
    HP = H // 2
    pts = [(x, y, n) for x in range(L) for y in range(L) for n in range(H)]
    nb = {g: [T.mul(g, s) for s in S] for g in pts}
    hd = lambda z, cz: min(abs(z - cz), L - abs(z - cz))
    A = set()
    slab = rnd.randint(6, 10)
    for g in pts:
        if g[2] < slab:
            A.add(g)
    for _ in range(shape['pits']):
        cx, cy, r, depth = rnd.randrange(L), rnd.randrange(L), rnd.randint(0, 2), rnd.randint(1, slab - 1)
        for g in pts:
            if slab - depth <= g[2] < slab and hd(g[0], cx) <= r and hd(g[1], cy) <= r:
                A.discard(g)
    rough = slab + 2 * R * vs
    for _ in range(shape['rough']):
        cx, cy, cn, r, rv = rnd.randrange(L), rnd.randrange(L), rnd.randrange(slab, rough), rnd.randint(0, 2), rnd.randint(0, 3)
        for g in pts:
            if hd(g[0], cx) <= r and hd(g[1], cy) <= r and abs(g[2] - cn) <= rv:
                A.add(g)
    levels = [rough + (3 * R + i * 4 * R) * vs for i in range(shape['levels'])
              if rough + (3 * R + i * 4 * R) * vs < H - 3 * R * vs]
    for cn in levels:
        for _ in range(shape['islands']):
            cx, cy, r, rv = rnd.randrange(L), rnd.randrange(L), rnd.randint(0, 3), rnd.randint(0, 5)
            dn = rnd.randint(-R * vs // 2, R * vs // 2)
            for g in pts:
                if hd(g[0], cx) <= r and hd(g[1], cy) <= r and abs(g[2] - cn - dn) <= rv:
                    A.add(g)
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

    Kc, Kl = components({g for g in pts if delta[g] <= R})
    Lc, Ll = components({g for g in pts if delta[g] >= 1})
    Cc, Cl = components({g for g in pts if 1 <= delta[g] <= R})
    oK = [min(k, key=order.get) for k in Kl]
    oL = [min(l, key=order.get) for l in Ll]
    up = lambda g: (g[0], g[1], (g[2] + 2) % H)
    dn = lambda g: (g[0], g[1], (g[2] - 2) % H)
    rung = lambda g, r: up(g) if (g[2] - r) % 4 in (0, 1) else dn(g)
    partner = {}
    for g in pts:
        if delta[g] == 0:
            partner[g] = rung(g, (r0 + oK[Kc[g]][2]) % 4)
        elif delta[g] > R:
            partner[g] = rung(g, (r0 + oL[Lc[g]][2]) % 4)
    stats = {'C': len(Cl), 'switching': 0, 'gadgets': 0, 'cases': {1: 0, 2: 0, 3: 0, 4: 0}, 'N_below': 0, 'F_below': 0}
    for C in Cl:
        Cset = set(C)
        rp = (r0 + oK[Kc[C[0]]][2]) % 4
        rq = (r0 + oL[Lc[C[0]]][2]) % 4
        if rp == rq:
            for g in C:
                partner[g] = rung(g, rp)
            continue
        stats['switching'] += 1
        k = min(C, key=order.get)
        kinv = T.inv(k)
        hk = k[2]
        br, brp = (rp - hk) % 4, (rq - hk) % 4
        case = cases_of(br, brp)
        pairs = {}
        passive_plain = []
        for g in C:
            g0 = T.mul(kinv, g)
            res = pair_lookup(theory, case, pars, G.rho, (g0[0], g0[1]), g0[2] % 2)
            if res is None:
                passive_plain.append(g)
                continue
            key = (res[0][0] % L, res[0][1] % L)
            pairs.setdefault(key, set()).add(res[1])
        for g in passive_plain:
            partner[g] = rung(g, rp)
        special = {}
        inside = set()
        for key, roles in pairs.items():
            gd0 = None
            for s0 in range(0, 12):
                gd0 = build(theory, G, case, br if case in (1, 2) else br, brp, pars, key, s0)
                if gd0 is not None:
                    break
            names = sorted(gd0.cols)
            colpts = {nm: [red(T.mul(k, red(gd0.cols[nm](j)))) for j in range(HP)] for nm in names}
            act = [nm for nm in names if nm in ('y', 'yp')]
            brg = [nm for nm in names if nm not in ('y', 'yp')]
            inC = [any(colpts[nm][j] in Cset for nm in act) for j in range(HP)]
            lab = [None] * HP
            for j in range(HP):
                if inC[j]:
                    ds = [delta[colpts[nm][j]] for nm in names]
                    lab[j] = 'N' if min(ds) <= c else ('F' if max(ds) >= R + 1 - c else 'M')
            phase = {nm: [None] * HP for nm in act}
            for j in range(HP):
                if lab[j] in ('N', 'F'):
                    for nm in act:
                        phase[nm][j] = rp if lab[j] == 'N' else rq
            assert any(l in ('N', 'F') for l in lab if l is not None) or 'M' not in lab
            if 'M' in lab:
                j0 = next(j for j in range(HP) if lab[j] in ('N', 'F'))
                jj = 0
                while jj < HP:
                    a0 = (j0 + jj) % HP
                    if lab[a0] != 'M':
                        jj += 1
                        continue
                    run_len = 0
                    while lab[(a0 + run_len) % HP] == 'M':
                        run_len += 1
                    xlo, xhi = lab[(a0 - 1) % HP], lab[(a0 + run_len) % HP]
                    assert xlo in ('N', 'F') and xhi in ('N', 'F')
                    plo = rp if xlo == 'N' else rq
                    phi = rp if xhi == 'N' else rq
                    if plo == phi:
                        for i in range(run_len):
                            for nm in act:
                                phase[nm][(a0 + i) % HP] = plo
                    else:
                        assert run_len >= ell + 2, 'Claim 4 violated'
                        rlo, rhi = (plo - hk) % 4, (phi - hk) % 4
                        best = None
                        lim = ell + (1 if MODE == 'break' else 0)
                        for i in range(1, lim + 1):
                            gd = build(theory, G, case, rlo, rhi, pars, key, a0 + i)
                            if gd is None:
                                continue
                            pos = list(gd.holes.values()) + [t for d in gd.defects.values() for t in d] + \
                                [j for e in gd.edges for (_, j) in e]
                            if min(pos) >= a0 + 1 and max(pos) <= a0 + lim:
                                best = gd
                                break
                        assert best is not None, 'no gadget in [alpha+1, alpha+ell]'
                        gd = best
                        for i in range(run_len):
                            jpos = a0 + i
                            for nm in act:
                                phase[nm][jpos % HP] = plo if jpos < gd.holes[nm] else phi
                        for (n1, j1), (n2, j2) in gd.edges:
                            p1, p2 = colpts[n1][j1 % HP], colpts[n2][j2 % HP]
                            assert p1 not in special and p2 not in special
                            special[p1], special[p2] = p2, p1
                        for nm, (t1, t2) in gd.defects.items():
                            for j in range(t1 + 1, t2):
                                inside.add(colpts[nm][j % HP])
                        stats['gadgets'] += 1
                        stats['cases'][case] += 1
                        stats['N_below' if xlo == 'N' else 'F_below'] += 1
                    jj += run_len
            for nm in act:
                for j in range(HP):
                    g = colpts[nm][j]
                    if g in Cset:
                        partner[g] = ('HOLE', nm, j) if phase[nm][j] is None else rung(g, phase[nm][j])
            for nm in brg:
                for j in range(HP):
                    g = colpts[nm][j]
                    if g in Cset:
                        partner[g] = rung(g, rp)
        for g, h in special.items():
            partner[g] = h
        for g in inside:
            partner[g] = rung(g, (rp + 2) % 4)
    bad = 0
    Sset = set(S)
    for g in pts:
        h = partner.get(g)
        if not isinstance(h, tuple) or len(h) != 3 or isinstance(h[0], str) or h == g or partner.get(h) != g \
                or T.mul(T.inv(g), h) not in Sset:
            bad += 1
    return bad, stats, len(A)


if __name__ == '__main__':
    seeds = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    shapes = [{'pits': 6, 'rough': 8, 'levels': 2, 'islands': 1}, {'pits': 12, 'rough': 16, 'levels': 2, 'islands': 3}]
    runs = [('D', 'tri', {}, None, cases_D, 5, 14),
            ('Dp', 'tri', {'w': (1, 0), 'h': 3}, None, cases_Dp(3), 5, 14),
            ('Dp', 'hex', {'w': (1, 0), 'h': 3}, None, cases_Dp(3), 5, 14),
            ('Dpp', 'tri', {'h': 3, 'wb': (1, 0), 'hb': 2}, None, cases_Dp(3), 4, 12),
            ('Dpp', 'hex', {'h': 3, 'wb': (1, 0), 'hb': 2}, None, cases_Dp(3), 4, 12)]
    if len(sys.argv) > 3 and sys.argv[3] == 'extra':
        runs = [('Dp', 'tri', {'w': (2, -1), 'h': -5}, None, cases_Dp(-5), 7, 14),
                ('Dp', 'hex', {'w': (0, 1), 'h': 5}, None, cases_Dp(5), 4, 14),
                ('Dpp', 'hex', {'h': -5, 'wb': (0, 1), 'hb': 4}, None, cases_Dp(-5), 3, 12)]
    tot = 0
    agg = {}
    for ri, (theory, name, pars, S_inf, cases_of, D, ell) in enumerate(runs):
        G = Group(name)
        if S_inf is None:
            if theory == 'D':
                a = (1, 0, 3)
                S_inf = [a, G.inv(a), (0, 0, 2), (0, 0, -2)]
            elif theory == 'Dp':
                a = (pars['w'][0], pars['w'][1], pars['h'])
                S_inf = [a, G.inv(a), (0, 0, 2), (0, 0, -2)]
            else:
                a, b = (0, 0, pars['h']), (pars['wb'][0], pars['wb'][1], pars['hb'])
                S_inf = [a, G.inv(a), b, G.inv(b), (0, 0, 2), (0, 0, -2)]
        R = 4 * D + ell + 2
        vs = max(abs(g[2]) for g in S_inf)
        H = 14 * R * vs
        H += (-H) % 12
        for si, shape in enumerate(shapes):
            for sd in range(seeds):
                seed = 100 * ri + 10 * si + sd
                bad, st, na = run(theory, name, pars, S_inf, cases_of, 12, H, D, ell, seed, shape, vs, sd % 4)
                tot += bad
                a_ = agg.setdefault((theory, name), [0, 0, {1: 0, 2: 0, 3: 0, 4: 0}, 0, 0, 0])
                a_[0] += st['switching']
                a_[1] += st['gadgets']
                for kk in st['cases']:
                    a_[2][kk] += st['cases'][kk]
                a_[3] += st['N_below']
                a_[4] += st['F_below']
                a_[5] += 1
                print(f'{theory} {name} L=12 H={H} R={R} |A|={na} shape={si} seed={seed} P0=R^({sd % 4}): buffer comps={st["C"]} '
                      f'(switching {st["switching"]}), gadgets={st["gadgets"]} by case {st["cases"]} '
                      f'(N below {st["N_below"]}, F below {st["F_below"]}), bad={bad}', flush=True)
    for key, a_ in agg.items():
        print(f'{key}: {a_[5]} instances, switching components {a_[0]}, gadgets {a_[1]} by case {a_[2]} '
              f'(N below {a_[3]}, F below {a_[4]})')
    print('TOTAL bad =', tot)
