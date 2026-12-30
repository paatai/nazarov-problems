# Curated by Paata Ivanisvili
"""
Adaptive cover of the whole (C,s) domain in covariance position for one dimension (finder + immediate exact verification).
usage:  python3 cover.py n [seconds]      state: ../data/n<n>_state.json , certificates: ../data/n<n>_certs.jsonl  (resumable)
Domain (normalisation h*Funk(rho^m)=1): C in [Clo,Chi], s in [slo,shi]; everything outside is excluded by monotonicity (see check_cover.py).
"""
import sys, os, json, time
from certify import *
import local as LC
DATA = os.environ.get('DATA16') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def root(n):
    """rational root box: H0(Clo)<=1, L0(Chi)>=1, shi*L0(Clo)>=1, slo<=Chi^(-1/n)"""
    lo = fmpq(70, 100)
    while rig.H0_up(n, lo + fmpq(1, 200)) <= 1: lo += fmpq(1, 200)
    hi = fmpq(1)
    while not (rig.L0_low(n, hi) >= 1): hi += fmpq(1, 100)
    if rig.CMAX(n) is not None: hi = min(hi, rig.CMAX(n))            # C >= CMAX is excluded a priori, see rig.CMAX
    shi = fmpq((1 / rig.L0_low(n, lo) * 100).ceil(), 100)
    slo = fmpq((100 * arb(hi) ** fmpq(-1, n)).lower().floor().unique_fmpz(), 100)
    return lo, hi, slo, shi


def grid(a, b, cuts, w):
    """cut points: a, b, cuts, refined to width <= w"""
    pts = sorted(set([a, b] + [c for c in cuts if a < c < b]), key=fl); out = [pts[0]]
    for p in pts[1:]:
        k = max(1, int(np.ceil(fl(p - out[-1]) / w - 1e-9))); q0 = out[-1]
        for i in range(1, k): out.append(fmpq(((q0 + (p - q0) * i / k) * 10000).floor(), 10000))
        out.append(p)
    return out


def ball_box(n, box, th, S, eps_list=None):
    """box containing (1,1): prove V<=V0 (n<=26) or H_f<=H0 (n>=27) and apply the local criterion; if this is not small enough, improve the radii with it and repeat"""
    L, H, u, v = box; il = 1 / (H * v); cmax = rup(arb(1 / il) ** fmpq(n, n - 1)); passes = []; rR = None; ax = None
    gm = n >= 27; eps_list = eps_list or (('0.0002', '0.00004', '0.00001') if gm else ('0.0004', '0.00005', '0.000006'))
    for it in range(8):
        best = None
        for af in eps_list:
            kw = dict(amar=2.0 if n <= 50 else 4.0) if gm else {}      # large n: q fixed (H0=af/q about 1e-4 suffices for the local criterion), margin maximised
            st, c, P = attempt(n, box, th, afix=af, near=('0.01', '0.025') if gm else ('0.01',), N=18, rR=rR, **kw); S['sdp'] += 1
            if st != 'ok': S['log'].append(['ball', it, af, str(c)]); continue
            V0 = -Q(c['a']) / Q(c['q']) / (il if gm else il * il); inf = {}
            S['log'].append(['ball', it, af, ('H0' if gm else 'V0') + '=%.3g' % fl(V0)])
            if ax is not None: c['ax'] = ax
            if gm:
                bx = LC.best_axes_entropy(n, V0)
                ok = bx is not None and LC.local_ok_entropy(n, V0, cmax, *bx, inf)
                if ok: c['lx'] = [str_q(bx[0]), str_q(bx[1]), bx[2], bx[3]]
            else: ok = LC.local_ok(n, V0, cmax, inf)
            if ok: return dict(n=n, type='ball', box=[str_q(z) for z in box], passes=passes + [c], local={k: str(z) for k, z in inf.items()})
            if best is None or V0 < best[0]: best = (V0, c)
        if best is None: return None
        V0, c = best; passes.append(c)
        if gm:
            bx = LC.best_axes_entropy(n, V0)
            if bx is None: return None
            B, Lr = bx[0], bx[1]; ax = [str_q(B), None if Lr is None else str_q(Lr), bx[2], bx[3]]
        else:
            cand = None
            for k in (4, 6, 10, 15, 25, 40, 60, 100, 150, 250):
                e = (arb(V0) * LC.ratio_M(n, k)).sqrt()
                if not (e < 1): continue
                B = rdown((1 - e) * (arb(2 * k - 1) / (n + 2 * k - 2)).sqrt(), 10 ** 3) - fmpq(1, 10 ** 3)
                if B < fmpq(1, 2): continue
                Lr = None
                for q in range(960, 500, -10):
                    if LC.axes(n, V0, k, B, fmpq(q, 1000)): Lr = fmpq(q, 1000); break
                sc = fl(B) * (0.5 if Lr is None else 1 + fl(Lr) * 0.3)
                if cand is None or sc > cand[0]: cand = (sc, k, B, Lr)
            if cand is None: return None
            _, k, B, Lr = cand; ax = [k, str_q(B), None if Lr is None else str_q(Lr)]
        rn, Rn = (Lr if Lr is not None else fmpq(1, 10)), rup(arb(1 / (il * B)), 10 ** 4)
        if rR is not None and not (rn > rR[0] or Rn < rR[1]): return None
        rR = (rn if rR is None else max(rn, rR[0]), Rn if rR is None else min(Rn, rR[1]))
        S['log'].append(['ball', it, 'bound %.3g -> new radii' % fl(V0), '%.4f %.4f' % (fl(rR[0]), fl(rR[1]))])
    return None


def main(n, budget, wball=None, w0=None):
    if n >= 32: return maine(n, budget)
    if n >= 20: return main27(n, budget)
    w0 = w0 or (0.12 if n <= 17 else 0.06)
    t0 = time.time(); one = fmpq(1)
    wball = wball or (Q('0.004') if n <= 26 else Q('0.0005'))
    sf, cf = os.path.join(DATA, 'n%d_state.json' % n), os.path.join(DATA, 'n%d_certs.jsonl' % n)
    if os.path.exists(sf): S = json.load(open(sf))
    else:
        lo, hi, slo, shi = root(n)
        cC = grid(lo, hi, [one - wball, one + wball], w0); cs = grid(slo, shi, [one - wball, one + wball], w0)
        todo = [[str_q(z) for z in (cC[i], cC[i + 1], cs[j], cs[j + 1])] for i in range(len(cC) - 1) for j in range(len(cs) - 1)]
        ws = warm_start(n, lo, hi, slo, shi, wball) if n >= 20 else None
        if ws is not None: todo = [list(z) for z in ws]
        S = dict(n=n, root=[str_q(z) for z in (lo, hi, slo, shi)], wball=str_q(wball), todo=todo[::-1], done=0, empty=0, sdp=0, fail=0, cpu=0.0, pieces=0, amin=1.0)
    S.setdefault('log', [])
    out = open(cf, 'a')
    c0 = time.process_time(); th = fmpq(1)
    while S['todo'] and time.time() - t0 < budget:
        b = S['todo'].pop(); box = [Q(z) for z in b]; L, H, u, v = box
        ball = L <= 1 <= H and u <= 1 <= v and H - L <= 2 * wball and v - u <= 2 * wball
        if ball:
            c = ball_box(n, box, th, S)
            if c is not None: out.write(json.dumps(c, separators=(',', ':')) + '\n'); S['done'] += 1; continue
            S['log'].append(['BALL BOX FAILED', b]); S.setdefault('stuck', []).append(b); continue
        st, c, P = attempt(n, box, th)
        if st == 'empty':
            out.write(json.dumps(dict(n=n, type='empty', box=b), separators=(',', ':')) + '\n'); S['empty'] += 1; continue
        S['sdp'] += 1
        if st == 'fail' and P.x[0] > 3e-3:                         # certificate probably exists: finer radial grid
            st, c, P = attempt(n, box, th, N=20 if n <= 26 else 28); S['sdp'] += 1
        if st == 'ok' and Q(c['a']) > 0:
            c['type'] = 'sdp'; out.write(json.dumps(c, separators=(',', ':')) + '\n'); S['done'] += 1; S['pieces'] += P.stats['pieces']; S['amin'] = min(S['amin'], float(c['a'])); continue
        S['fail'] += 1
        wC, ws = fl(H - L), fl(v - u)
        if max(wC, ws) < 2e-4: S['log'].append(['STUCK', b, str(c)]); S.setdefault('stuck', []).append(b); continue
        md = lambda a, b_: fmpq(((a + b_) / 2 * 10 ** 6).floor(), 10 ** 6)
        if ws * 1.2 >= wC: q = md(u, v); ch = [[L, H, u, q], [L, H, q, v]]
        else: q = md(L, H); ch = [[L, q, u, v], [q, H, u, v]]
        S['todo'] += [[str_q(z) for z in k] for k in ch]
    out.close(); S['cpu'] += time.process_time() - c0
    json.dump(S, open(sf, 'w'))
    print(time.strftime('%H:%M:%S'), 'n', n, 'todo', len(S['todo']), 'done', S['done'], 'empty', S['empty'], 'sdp', S['sdp'], 'fail', S['fail'], 'pieces', S['pieces'], 'amin %.3g' % S['amin'], 'cpu %.0f s' % S['cpu'], 'stuck', len(S.get('stuck', [])), flush=True)
    return len(S['todo'])


def split3(box, wref):
    """bisect the relatively longest side of [L,H,u,v,il,ih]"""
    w = [fl(box[1] - box[0]) / wref[0], fl(box[3] - box[2]) / wref[1], fl(box[5] - box[4]) / wref[2]]; k = int(np.argmax(w)); a, b = box[2 * k], box[2 * k + 1]
    q = fmpq(((a + b) / 2 * 10 ** 6).floor(), 10 ** 6); c1, c2 = list(box), list(box); c1[2 * k + 1] = q; c2[2 * k] = q; return c1, c2


def warm_start(n, lo, hi, slo, shi, wball):
    """start list for dimension n: the leaves (C,s) of dimension n-1, outer boxes extended to the new root; None if not available"""
    S = None
    for k0 in range(n - 1, 15, -1):                                  # nearest finished lower dimension
        f = os.path.join(DATA, 'n%d_state.json' % k0); g = os.path.join(DATA, 'n%d_certs.jsonl' % k0)
        if not os.path.exists(f) or not os.path.exists(g): continue
        S = json.load(open(f))
        if not S['todo'] and not S.get('stuck'): break
        S = None
    if S is None: return None
    Rt = [Q(z) for z in S['root']]; new = [lo, hi, slo, shi]; bx = set()
    for z in open(g):
        c = json.loads(z); b = [Q(t) for t in c['box']]
        for k, side in ((0, min), (1, max), (2, min), (3, max)):
            if b[k] == Rt[k]: b[k] = side(b[k], new[k])
        bx.add(tuple(str_q(t) for t in b))
    return sorted(bx, key=lambda b: (float(b[0]), float(b[2])))


def init27(n, w0, wball, cf, old):
    """start state for main27: grid of width w0, sorted so that the hardest boxes come first (list is popped from its end); boxes covered by leaves which are already certified are omitted"""
    import check_cover
    one = fmpq(1); lo, hi, slo, shi = root(n) if old is None else [Q(z) for z in old['root']]
    cC = grid(lo, hi, [one - wball, one + wball], w0); cs = grid(slo, shi, [one - wball, one + wball], w0); L = []
    if os.path.exists(cf):
        for z in open(cf): c = json.loads(z); L.append(([Q(t) for t in c['box'] + c.get('iota', ['0', '2'])], c['type']))
    todo = []
    for i in range(len(cC) - 1):
        for j in range(len(cs) - 1):
            b = [cC[i], cC[i + 1], cs[j], cs[j + 1]]; near = [z for z, _ in L if z[0] < b[1] and z[1] > b[0] and z[2] < b[3] and z[3] > b[2]]
            if near and check_cover.covered([[max(z[0], b[0]), min(z[1], b[1]), max(z[2], b[2]), min(z[3], b[3]), z[4], z[5]] for z in near], b)[0]: continue
            todo.append([[str_q(z) for z in b] + ['0', '2'], None, []])
    todo.sort(key=lambda t: -abs(float(t[0][0]) + float(t[0][1]) - 2.0) - abs(float(t[0][2]) + float(t[0][3]) - 2.16))
    cnt = {k: sum(1 for _, t in L if t == k) for k in ('empty', 'sdp', 'ball')}
    return dict(n=n, v27=1, root=[str_q(z) for z in (lo, hi, slo, shi)], wball=str_q(wball), todo=todo, done=cnt['sdp'] + cnt['ball'], empty=cnt['empty'], sdp=0, fail=0, pre=0, cpu=old['cpu'] if old else 0.0, pieces=0, amin=1.0, log=[])


CC = ('0.84', '0.89', '0.93', '0.965', '1', '1.035', '1.075', '1.12', '1.18', '1.26')


def tops(n):
    """right end of the s-range (entropy bound s<=S_n^((n-1)/n) C^(-1/n), rounded up) for every column of grid27"""
    lo, hi, slo, shi = root(n); cc = sorted(set([lo] + [Q(z) for z in CC if lo < Q(z) < hi] + [hi]))
    return [(L, H, rup(arb(rig.Sn_up(n)) ** fmpq(n - 1, n) * arb(L) ** fmpq(-1, n), 10 ** 5) + fmpq(1, 10 ** 5)) for L, H in zip(cc, cc[1:])]


def grid27(n, wball):
    """start state for n>=27: columns in C, in every column s-intervals which end exactly at the entropy bound; the row s~1 is cut at C=1+-wball (ball box)"""
    one = fmpq(1); lo, hi, slo, shi = root(n); a, b = one - wball, one + wball; todo = []
    for L, H, top in tops(n):
        cs = [b] + [Q(z) for z in ('1.05', '1.085', '1.11', '1.13')]; cs = [z for z in cs if z < top - fmpq(8, 1000)] + [top, shi]
        for u, v in [(slo, a)] + list(zip(cs, cs[1:])): todo.append([[str_q(z) for z in (L, H, u, v)] + ['0', '2'], None, []])
        for p, q in ([(L, a), (a, b)] if H == 1 else [(b, H)] if L == 1 else [(L, H)]): todo.append([[str_q(z) for z in (p, q, a, b)] + ['0', '2'], None, []])
    todo.sort(key=lambda t: -abs(float(t[0][0]) + float(t[0][1]) - 2.0) - abs(float(t[0][2]) + float(t[0][3]) - 2.24))
    return dict(n=n, v27=1, warm='grid27', root=[str_q(z) for z in (lo, hi, slo, shi)], wball=str_q(wball), todo=todo, done=0, empty=0, sdp=0, fail=0, pre=0, cpu=0.0, pieces=0, amin=1.0, log=[])


def grid_e(n, wball=Q('0.0005')):
    """start state for n>=37: as grid27, but larger cells in the easy region C>=1.08"""
    one = fmpq(1); lo, hi, slo, shi = root(n); a, b = one - wball, one + wball; todo = []; CE = ('0.84', '0.89', '0.93', '0.965', '1', '1.035', '1.08', '1.16', '1.24', '1.32')
    cc = sorted(set([lo] + [Q(z) for z in CE if lo < Q(z) < hi] + [hi]))
    for L, H in zip(cc, cc[1:]):
        top = rup(arb(rig.Sn_up(n)) ** fmpq(n - 1, n) * arb(L) ** fmpq(-1, n), 10 ** 5) + fmpq(1, 10 ** 5); cs = ('1.08',) if L >= Q('1.08') else ('1.05', '1.085', '1.11', '1.13')
        cs = [b] + [Q(z) for z in cs if Q(z) < top - fmpq(8, 1000)] + [top, shi]
        for u, v in [(slo, a)] + list(zip(cs, cs[1:])): todo.append([[str_q(z) for z in (L, H, u, v)] + ['0', '2'], None, []])
        for p, q in ([(L, a), (a, b)] if H == 1 else [(b, H)] if L == 1 else [(L, H)]): todo.append([[str_q(z) for z in (p, q, a, b)] + ['0', '2'], None, []])
    todo.sort(key=lambda t: -abs(float(t[0][0]) + float(t[0][1]) - 2.0) - abs(float(t[0][2]) + float(t[0][3]) - 2.24))
    return dict(n=n, v27=1, warm='grid_e', root=[str_q(z) for z in (lo, hi, slo, shi)], wball=str_q(wball), todo=todo, done=0, empty=0, sdp=0, fail=0, pre=0, cpu=0.0, pieces=0, amin=1.0, log=[])


def finished(k):
    """complete cover of dimension k available?"""
    f = os.path.join(DATA, 'n%d_state.json' % k)
    if not os.path.exists(f) or not os.path.exists(os.path.join(DATA, 'n%d_certs.jsonl' % k)): return False
    try: S = json.load(open(f))
    except ValueError: return False
    return 'v27' in S and not S['todo'] and not S.get('stuck')


def warm_cells(n, k0):
    """start state from the finished dimension k0: the boxes on which V-mode bounds were proved and used ("cells") with the leaves below them, and the leaves proved with the a priori bound.
    Outer sides are moved to the new root, right ends of the s-range (entropy bound) to the new ones, C is cut at the new CMAX."""
    S0 = json.load(open(os.path.join(DATA, 'n%d_state.json' % k0))); Rt = [Q(z) for z in S0['root']]; new = list(root(n)); tp = {t: tops(n)[i][2] for i, (_, _, t) in enumerate(tops(k0))}; prf = os.path.join(DATA, 'n%d_pre.jsonl' % k0); pre = {}
    if os.path.exists(prf):
        for z in open(prf): z = json.loads(z); pre[z['id']] = z
    def conv(c):
        b = [Q(t) for t in c['box']]
        for k, side in ((0, min), (1, max), (2, min), (3, max)):
            if b[k] == Rt[k]: b[k] = side(b[k], new[k])
        for k in (2, 3): b[k] = tp.get(b[k], b[k])
        if b[0] >= new[1] or b[2] >= b[3]: return None
        b[1] = min(b[1], new[1]); return [str_q(t) for t in b] + c.get('iota', ['0', '2'])
    plain = {}; cells = {}
    for z in open(os.path.join(DATA, 'n%d_certs.jsonl' % k0)):
        c = json.loads(z); b = conv(c)
        if b is None: continue
        if not c.get('pre'): plain[tuple(b)] = 1; continue
        i = c['pre'][0]
        while pre[i].get('pre'): i = pre[i]['pre'][0]                 # outermost cell
        cells.setdefault(tuple(conv(pre[i])), {})[tuple(b)] = 1
    key = lambda t: -abs(float(t[0]) + float(t[1]) - 2.0) - abs(float(t[2]) + float(t[3]) - 2.24)
    todo = [[list(b), None, []] for b in plain] + [[list(b), None, [], [list(z) for z in sorted(kids, key=lambda t: float(t[4]))]] for b, kids in cells.items()]; todo.sort(key=lambda t: key(t[0]))
    return dict(n=n, v27=1, warm=k0, root=[str_q(z) for z in new], wball=S0['wball'], todo=todo, done=0, empty=0, sdp=0, fail=0, pre=0, cpu=0.0, pieces=0, amin=1.0, log=[])


def cfg(n):
    """family set and grid of the first attempt (tests of 29 Dec 15:20: a fine radial grid matters most; transport and, for n<45, caps give nothing)"""
    o = dict(N=32, sub=4 if n <= 40 else 5 if n <= 56 else 6, tr=(), xis=['%.2f' % (z / np.sqrt(n)) for z in (1.2, 2.0, 2.9)], mu=1e-3, wsj=2e-5)
    if n <= 44: o['caps'] = False
    return o


def vmode_pass(n, box, th, S, **kw):
    """V-mode: smallest provable bound of <(y-iota)^2>.  If the exact check of the optimal solution fails (rounding): larger margins and other scaling of the gradient blocks, then a mixture with a
    well-centred certificate of a weaker bound (the certificates form a convex cone)"""
    st, c, P = attempt(n, box, th, vmode=True, **kw); S['sdp'] += 1
    if st == 'ok' or not np.isfinite(P.x).all(): return st, c, P
    S['log'].append(['exact', [str_q(z) for z in box], str(c)[:50], str(P.status)])
    kw = dict(kw, mu=1e-2, wsj=2e-4, eps=1e-7, sub=kw.get('sub', 5) + 1); s2, c2, P2 = attempt(n, box, th, vmode=True, gs=0.25, **kw); S['sdp'] += 1
    if s2 == 'ok' or not np.isfinite(P2.x).all(): return s2, c2, P2
    st, c, P = s2, c2, P2; x1 = P.x.copy(); Vf = -x1[P.names.index('a')] / x1[P.names.index('q')] / fl(kw['V1'])
    if not 1e-3 < Vf < 0.5: return st, c, P
    s2, c2, P2 = attempt(n, box, th, vmode=True, vtar=min(0.65, max(2.5 * Vf, 0.3)), gs=0.25, **kw); S['sdp'] += 1
    if s2 != 'ok' or P2.x.shape != x1.shape: return s2, c2, P2
    x2 = P2.x.copy()
    for t in (0.03, 0.1, 0.3):
        P2.x = (1 - t) * x1 + t * x2; c = to_cert(P2)
        try:
            if V.verify(c, th, V1=kw['V1'])[0] == 'ok': return 'ok', c, P2
        except V.Fail: pass
    P2.x = x2; return s2, c2, P2


def main27(n, budget, w0=0.08, wball=None, wref=(0.05, 0.045, 0.035)):
    """cover for n>=20: boxes [L,H,u,v,il,ih] (iota is a third parameter); exclusion pass in margin mode with the a priori bounds; if it fails on a small box: V-mode pass giving a proved
    bound V1 of <(y-iota)^2> (inherited by the sub-boxes, used in the caps and as a constraint).
    state entry: [[L,H,u,v,il,ih],V1 or None,[ids of the certificates proving V1]];  these certificates: ../data/n<n>_pre.jsonl"""
    t0 = time.time(); one = fmpq(1); wball = wball or (Q('0.004') if n <= 26 else Q('0.0005')); th = fmpq(1)
    sf, cf, pf = (os.path.join(DATA, 'n%d_%s' % (n, z)) for z in ('state.json', 'certs.jsonl', 'pre.jsonl'))
    S = json.load(open(sf)) if os.path.exists(sf) else None
    if S is None or 'v27' not in S:
        if S is not None: json.dump(S, open(sf[:-5] + '_old.json', 'w'))
        near = sorted((abs(k - n), k) for k in range(31, 90) if k != n and abs(k - n) <= 5 and finished(k)) if n >= 33 else []
        S = init27(n, w0, wball, cf, S) if S is not None or n < 27 else warm_cells(n, near[0][1]) if near else grid27(n, wball)
    if os.path.exists(pf): S['pre'] = max([S['pre']] + [json.loads(z)['id'] + 1 for z in open(pf) if z.endswith('\n')])       # ids stay unique after an interruption
    area = {}
    if os.path.exists(pf):
        for z in open(pf):
            if z.endswith('\n'): z = json.loads(z); w = [float(t) for t in z['box']]; area[z['id']] = (w[1] - w[0]) * (w[3] - w[2])
    out = open(cf, 'a'); pre = open(pf, 'a'); c0 = time.process_time(); tsave = time.time()
    while S['todo'] and time.time() - t0 < budget:
        if time.time() - tsave > 90:                                # save the state regularly (the certificates first)
            out.flush(); pre.flush(); tsave = time.time(); S['cpu'] += time.process_time() - c0; c0 = time.process_time(); json.dump(S, open(sf + '.tmp', 'w')); os.replace(sf + '.tmp', sf)
        e = S['todo'].pop(); b, V1, ids = e[:3]; kids = e[3] if len(e) > 3 else None; V1 = None if V1 is None else Q(V1); box = [Q(z) for z in b]; L, H, u, v, i1, i2 = box
        if L <= 1 <= H and u <= 1 <= v and H - L <= 2 * wball and v - u <= 2 * wball:
            c = ball_box(n, box[:4], th, S)
            if c is not None: out.write(json.dumps(c, separators=(',', ':')) + '\n'); S['done'] += 1
            else: S['log'].append(['BALL BOX FAILED', b]); S.setdefault('stuck', []).append(b)
            continue
        geo = geometry(n, L, H, u, v, th)
        if not isinstance(geo, str) and max(geo['il'], i1) > min(geo['ih'], i2): geo = 'iota'
        if isinstance(geo, str):
            out.write(json.dumps(dict(n=n, type='empty', box=b[:4], iota=b[4:]), separators=(',', ':')) + '\n'); S['empty'] += 1; continue
        i1, i2 = max(i1, rdown(arb(geo['il']), 10 ** 6)), min(i2, rup(arb(geo['ih']), 10 ** 6)); rng = (Q(b[4]), Q(b[5]))
        done = False; ap = False; Va = rig.V1_apriori(n, L, v, max(geo['il'], rng[0]), min(geo['ih'], rng[1]))        # a priori bound (gradient energy), l.2223-2253
        if Va is not None and (V1 is None or Va < V1): V1 = Va; ap = True; ids = []
        def leaf(c, P, tag):
            if ids: c['pre'] = ids
            c['type'] = 'sdp'; out.write(json.dumps(c, separators=(',', ':')) + '\n'); S['done'] += 1; S['pieces'] += P.stats['pieces']; S['amin'] = min(S['amin'], float(c['a'])); S['log'] = S['log'][-80:] + [['OK', tag, b, 'V1 %.3g' % fl(V1)]]
        for it in range(2):                                         # one V-mode pass: either a>0 (box excluded) or a proved bound V1 of <(y-iota)^2>; second pass only for thin iota slabs
            kw = dict(cfg(n), V1=V1, V1ap=ap, irange=rng); V0 = V1
            st, c, P = vmode_pass(n, box[:4], th, S, **kw); af = float(P.x[P.names.index('a')]) if np.isfinite(P.x).all() else -9.0
            if st == 'ok' and Q(c['a']) > 0: leaf(c, P, 'v%d' % it); done = True; break
            if st != 'ok':
                S['log'] = S['log'][-80:] + [['vmode', it, b, str(c)[:50], 'a %.3g' % af, str(P.status)]]
                if af > 0:                                          # a certificate exists: margin mode, then a finer radial grid
                    for o in (dict(mu=1e-2, wsj=2e-4, sub=5), dict(mu=1e-2, wsj=2e-4, N=28, sub=7, tr=None, xis=None, caps=None)):
                        st, c, P = attempt(n, box[:4], th, amar=0.05, **dict(kw, **o)); S['sdp'] += 1
                        if st == 'ok': leaf(c, P, 'm%d' % it); done = True; break
                break
            V = rup(arb(-Q(c['a']) / Q(c['q'])), 10 ** 9); S['log'] = S['log'][-80:] + [['V', it, b, '%.3g -> %.3g' % (fl(V1), fl(V))]]
            if V > V1 * fmpq(8, 10): break
            if ids: c['pre'] = ids
            pre.write(json.dumps(dict(c, id=S['pre']), separators=(',', ':')) + '\n'); ids = [S['pre']]; area[S['pre']] = fl((H - L) * (v - u)); S['pre'] += 1; V1 = V; ap = False
            if kids is not None or fl(i2 - i1) > 0.03 or V * 2 > V0: break
        if done: continue
        if kids is not None:                                        # warm start: the leaves of the neighbouring dimension below this cell
            S['todo'] += [[k, None if V1 is None or ap else str_q(V1), ids] for k in kids]; continue
        S['fail'] += 1; bb = [L, H, u, v, i1, i2]
        if max(fl(H - L), fl(v - u)) < 2e-4 and fl(i2 - i1) < 1e-3: S['log'].append(['STUCK', b]); S.setdefault('stuck', []).append(b); continue
        for k in split3(bb, wref):
            z = [str_q(t) for t in k]                                 # outer iota ends stay the original ones, so that the pieces cover everything
            if k[4] == i1: z[4] = b[4]
            if k[5] == i2: z[5] = b[5]
            S['todo'].append([z, None if V1 is None or ap else str_q(V1), ids])
    out.close(); pre.close(); S['cpu'] += time.process_time() - c0; json.dump(S, open(sf, 'w'))
    print(time.strftime('%H:%M:%S'), 'n', n, 'todo', len(S['todo']), 'done', S['done'], 'empty', S['empty'], 'sdp', S['sdp'], 'fail', S['fail'], 'pre', S['pre'], 'pieces', S['pieces'], 'amin %.3g' % S['amin'], 'cpu %.0f s' % S['cpu'], 'stuck', len(S.get('stuck', [])), flush=True)
    return len(S['todo'])


FULL = dict(ext=[('D', 3), ('D', 5), 6], caps=True, tr=('T', 'm', 'i'), ulin=True)                             # D_3, D_5, step between the knots exp(-7h), exp(-6h); phi=K_2D gives nothing (test n=40)


HARD = {1: dict(FULL, xis=None), 2: dict(FULL, N=64, sub=4, ext=[('D', 3), ('D', 5), 13], xis=None)}      # hard regions, n>=38: seven latitudes, finer radial grid (step between the same radii x=.8543,.8639)


def zone(b, n=0):
    """0 easy, 1 hard, 2, 3 hardest region; b=[L,H,u,v,..]"""
    C, s_ = 0.5 * fl(b[0] + b[1]), 0.5 * fl(b[2] + b[3])
    return 3 if 0.953 < C < 0.987 and 1.147 < s_ < 1.18 else 2 if 0.93 < C < (1.012 if n >= 40 else 0.995) and (1.122 if n >= 40 else 1.143) < s_ < 1.18 else 1 if 0.92 < C < 1.04 and 1.10 < s_ < 1.18 else 0


WMAX = {1: (0.0360, 0.0355, 0.0360), 2: (0.0180, 0.0195, 0.0180), 3: (0.0092, 0.0110, 0.0110)}
HARD[3] = HARD[2]


def maine(n, budget, wref=(0.0154, 0.0096, 0.018)):
    """cover for n>=32 with the finder find_e: boxes [L,H,u,v,il,ih].  Every box gets ONE SDP, with the a priori bound V1 of <(y-iota)^2> only: excluded or split.  (Tests at n=36: a chain of improved bounds is useless here;
    a box is excluded as soon as it is small enough, and then already from the a priori bound.)   state entry: [box, ...] (further entries are ignored)"""
    t0 = time.time(); one = fmpq(1); wball = Q('0.0005'); th = fmpq(1); sf, cf = (os.path.join(DATA, 'n%d_%s' % (n, z)) for z in ('state.json', 'certs.jsonl'))
    S = json.load(open(sf)) if os.path.exists(sf) else grid_e(n, wball) if n >= 37 else grid27(n, wball); out = open(cf, 'a'); c0 = time.process_time(); tsave = time.time()
    def log(*z): S['log'] = S['log'][-80:] + [list(z)]
    def save(final=False):
        out.flush(); S['cpu'] += time.process_time() - save.c0; save.c0 = time.process_time(); json.dump(S, open(sf + '.tmp', 'w')); os.replace(sf + '.tmp', sf)
    save.c0 = c0
    while S['todo'] and time.time() - t0 < budget and not os.path.exists(os.path.join(DATA, 'STOP')):
        if time.time() - tsave > 45: tsave = time.time(); save()
        b = S['todo'].pop()[0]; box = [Q(z) for z in b]; L, H, u, v, i1, i2 = box
        if L <= 1 <= H and u <= 1 <= v and H - L <= 2 * wball and v - u <= 2 * wball:
            c = ball_box(n, box[:4], th, S)
            if c is not None: out.write(json.dumps(c, separators=(',', ':')) + '\n'); S['done'] += 1
            else: log('BALL BOX FAILED', b); S.setdefault('stuck', []).append([b, None, []])
            continue
        geo = geometry(n, L, H, u, v, th)
        if not isinstance(geo, str) and max(geo['il'], i1) > min(geo['ih'], i2): geo = 'iota'
        if isinstance(geo, str):
            out.write(json.dumps(dict(n=n, type='empty', box=b[:4], iota=b[4:]), separators=(',', ':')) + '\n'); S['empty'] += 1; continue
        i1, i2 = max(i1, rdown(arb(geo['il']), 10 ** 6)), min(i2, rup(arb(geo['ih']), 10 ** 6)); rng = (Q(b[4]), Q(b[5]))
        Va = rig.V1_apriori(n, L, v, max(geo['il'], rng[0]), min(geo['ih'], rng[1])); kw = dict(cfg(n), V1=Va, V1ap=Va is not None, irange=rng, new=True); zn = zone(box, n) if n >= 38 else 0; kw.update(HARD[zn] if zn else FULL)
        if zn and max(fl(H - L) / WMAX[zn][0], fl(v - u) / WMAX[zn][1], fl(i2 - i1) / WMAX[zn][2]) > 1.6:             # certainly too large: split at once
            for k in split3([L, H, u, v, i1, i2], WMAX[zn]):
                z = [str_q(t) for t in k]
                if k[4] == i1: z[4] = b[4]
                if k[5] == i2: z[5] = b[5]
                S['todo'].append([z, None, []])
            continue
        st, c, P = attempt(n, box[:4], th, vmode=True, **kw); S['sdp'] += 1; af = float(P.x[P.names.index('a')]) if np.isfinite(P.x).all() else -9.0
        if st != 'ok' and af > 0:                                   # excluded in floating point, exact check failed: larger margins, other degree
            log('exact', b, str(c)[:50], 'a %.3g' % af, str(P.status))
            if 'tail' in str(c):                                     # nearly dependent radial functions (wide range of x): fewer functions
                for ex_ in ([('D', 3)], [6]):
                    st, c, P = attempt(n, box[:4], th, vmode=True, **dict(kw, ext=ex_)); S['sdp'] += 1
                    if st == 'ok' and Q(c['a']) > 0: break
            elif 'spectral' in str(c): st, c, P = attempt(n, box[:4], th, vmode=True, aup=0.3, **dict(kw, wsj=1e-3)); S['sdp'] += 1         # solver residual about 1e-8 of the largest multipliers: larger margin in the spectral blocks
            else: kw.update(mu=1e-2, wsj=2e-4, sub=kw['sub'] + 1, mvc=1e6); st, c, P = attempt(n, box[:4], th, amar=0.05, **kw); S['sdp'] += 1
        if st == 'ok' and Q(c['a']) > 0:
            c['type'] = 'sdp'; out.write(json.dumps(c, separators=(',', ':')) + '\n'); S['done'] += 1; S['pieces'] += P.stats['pieces']; S['amin'] = min(S['amin'], float(c['a'])); log('OK', b); continue
        S['fail'] += 1; log('split', b, 'a %.3g' % af, str(P.status))
        if max(fl(H - L), fl(v - u)) < 2e-4 and fl(i2 - i1) < 1e-3: log('STUCK', b); S.setdefault('stuck', []).append([b, None, []]); continue
        for k in split3([L, H, u, v, i1, i2], WMAX[zn] if zn else wref):
            z = [str_q(t) for t in k]
            if k[4] == i1: z[4] = b[4]
            if k[5] == i2: z[5] = b[5]
            S['todo'].append([z, None, []])
    save(); out.close()
    print(time.strftime('%H:%M:%S'), 'n', n, 'todo', len(S['todo']), 'done', S['done'], 'empty', S['empty'], 'sdp', S['sdp'], 'fail', S['fail'], 'pieces', S['pieces'], 'amin %.3g' % S['amin'], 'cpu %.0f s' % S['cpu'], 'stuck', len(S.get('stuck', [])), flush=True)
    return len(S['todo'])


def coarsen(todo, wref=(0.0154, 0.0096, 0.018), wmax=False):
    """one round of uniting neighbouring boxes (common face, equal other sides): every box is used at most once, partner preferably along the relatively shortest side; the union is tested by the driver and split again if necessary"""
    B = [tuple(Q(z) for z in t[0]) for t in todo]; S = set(B); idx = [{} for _ in range(3)]; out = []; used = set(); lo, hi = Q('0.9995'), Q('1.0005')
    oth = lambda b, a: tuple(b[k] for k in range(6) if k // 2 != a)
    for b in S:
        for a in range(3): idx[a].setdefault((oth(b, a), b[2 * a]), []).append(b); idx[a].setdefault((oth(b, a), 'e', b[2 * a + 1]), []).append(b)
    for b in B:
        if b in used: continue
        used.add(b); w = [min(fl(b[1] - b[0]) / wref[0], 9), min(fl(b[3] - b[2]) / wref[1], 9), min(fl(min(b[5], 1 / (b[0] * b[2]) + fmpq(1, 10)) - max(b[4], 1 / (b[1] * b[3]))) / wref[2], 9)]; best = None
        for a in sorted(range(3), key=lambda k: w[k]):
            if w[a] > 3: break
            for c in idx[a].get((oth(b, a), b[2 * a + 1]), []) + idx[a].get((oth(b, a), 'e', b[2 * a]), []):
                if c in used: continue
                u = list(b); u[2 * a] = min(b[2 * a], c[2 * a]); u[2 * a + 1] = max(b[2 * a + 1], c[2 * a + 1])
                if u[0] < hi and u[1] > lo and u[2] < hi and u[3] > lo: continue
                if wmax and zone(u) and max(fl(u[1] - u[0]) / WMAX[zone(u)][0], fl(u[3] - u[2]) / WMAX[zone(u)][1], fl(min(u[5], 1 / (u[0] * u[2]) + fmpq(1, 25)) - max(u[4], 1 / (u[1] * u[3]))) / WMAX[zone(u)][2]) > 1.02: continue
                best = (u, c); break
            if best: break
        if best: used.add(best[1]); out.append([[str_q(z) for z in best[0]], None, []])
        else: out.append([[str_q(z) for z in b], None, []])
    return out


def warm_leaves(n, k0, only=None):
    """start state from the finished dimension k0: all its leaves (outer sides moved to the new root, right ends of the s-range (entropy bound) to the new ones, C cut at the new CMAX); hardest region first.
    only: list of boxes; then only leaves which meet the interior of one of these boxes are taken"""
    S0 = json.load(open(os.path.join(DATA, 'n%d_state.json' % k0))); Rt = [Q(z) for z in S0['root']]; new = list(root(n)); tp = {t: tops(n)[i][2] for i, (_, _, t) in enumerate(tops(k0))}; B = {}
    for z in open(os.path.join(DATA, 'n%d_certs.jsonl' % k0)):
        c = json.loads(z); b = [Q(t) for t in c['box']]
        for k, side in ((0, min), (1, max), (2, min), (3, max)):
            if b[k] == Rt[k]: b[k] = side(b[k], new[k])
        for k in (2, 3): b[k] = tp.get(b[k], b[k])
        if b[0] >= new[1] or b[2] >= b[3]: continue
        b[1] = min(b[1], new[1]); b += [Q(t) for t in c.get('iota', ['0', '2'])]
        if only is not None and not any(all(b[k] < o[k + 1] and o[k] < b[k + 1] for k in (0, 2, 4)) for o in only): continue
        B[tuple(str_q(t) for t in b)] = 1
    T_ = [[list(b), None, []] for b in sorted(B, key=lambda b: (float(b[0]), float(b[2]), float(b[4])))]
    for _ in range(4 if n >= 38 and k0 < 38 else 1): T_ = coarsen(T_, wmax=n >= 38)
    todo = sorted(T_, key=lambda t: -abs(float(t[0][0]) + float(t[0][1]) - 1.96) - abs(float(t[0][2]) + float(t[0][3]) - 2.28))
    return dict(n=n, v27=1, warm=k0, root=[str_q(z) for z in new], wball=S0['wball'], todo=todo, done=0, empty=0, sdp=0, fail=0, pre=0, cpu=0.0, pieces=0, amin=1.0, log=[])


MCUT = ('0', '0.004', '0.008', '0.013', '0.02', '0.035', '9')


def gridmu(n, wball):
    """start state for n>=33: the (C,s)-cells of grid27; third coordinate = slab [mu1,mu2] in mubar=<f(rho/s0-1)^2(rho/s0+2)/2> with s0 = middle of the s-interval of the cell (9 = no upper bound)"""
    S = grid27(n, wball); lo, hi, slo, shi = root(n)
    for t in S['todo']: b = t[0]; md = fmpq(((Q(b[2]) + Q(b[3])) / 2 * 1000).floor(), 1000); t[0] = b[:4] + ['0', '9', str_q(md)]
    S['warm'] = 'gridmu'; return S


def warm_mu(n, k0):
    """start state from the finished dimension k0: cells (boxes with a used V-mode bound on all mubar) with the leaves below them, and the other leaves"""
    S0 = json.load(open(os.path.join(DATA, 'n%d_state.json' % k0))); Rt = [Q(z) for z in S0['root']]; new = list(root(n)); tp = {t: tops(n)[i][2] for i, (_, _, t) in enumerate(tops(k0))}; prf = os.path.join(DATA, 'n%d_pre.jsonl' % k0); pre = {}
    if os.path.exists(prf):
        for z in open(prf): z = json.loads(z); pre[z['id']] = z
    def conv(c):
        b = [Q(t) for t in c['box']]
        for k, side in ((0, min), (1, max), (2, min), (3, max)):
            if b[k] == Rt[k]: b[k] = side(b[k], new[k])
        for k in (2, 3): b[k] = tp.get(b[k], b[k])
        if b[0] >= new[1] or b[2] >= b[3]: return None
        b[1] = min(b[1], new[1]); return [str_q(t) for t in b] + (c['mu'] if 'mu' in c else ['0', '9', str_q(fmpq(((b[2] + b[3]) / 2 * 1000).floor(), 1000))])
    plain = {}; cells = {}
    for z in open(os.path.join(DATA, 'n%d_certs.jsonl' % k0)):
        c = json.loads(z); b = conv(c)
        if b is None: continue
        if not c.get('pre'): plain[tuple(b)] = 1; continue
        i = c['pre'][0]
        while pre[i].get('pre'): i = pre[i]['pre'][0]
        cells.setdefault(tuple(conv(pre[i])), {})[tuple(b)] = 1
    key = lambda t: -abs(float(t[0]) + float(t[1]) - 2.0) - abs(float(t[2]) + float(t[3]) - 2.24)
    todo = [[list(b), None, []] for b in plain] + [[list(b), None, [], [list(z) for z in sorted(kids, key=lambda t: float(t[4]))]] for b, kids in cells.items()]; todo.sort(key=lambda t: key(t[0]))
    return dict(n=n, v27=1, muv=1, warm=k0, root=[str_q(z) for z in new], wball=S0['wball'], todo=todo, done=0, empty=0, sdp=0, fail=0, pre=0, cpu=0.0, pieces=0, amin=1.0, log=[])


def mainmu(n, budget, wref=(0.05, 0.03, 0.003)):
    """cover for n>=33: boxes [L,H,u,v,mu1,mu2,s0]; one V-mode pass per box: either a>0 (excluded) or a proved bound V1 of <(y-iota)^2>, inherited by the sub-boxes.
    state entry: [box, V1 or None, [ids of the certificates proving V1] (, sub-boxes known from the neighbouring dimension)]"""
    t0 = time.time(); one = fmpq(1); wball = Q('0.0005'); th = fmpq(1); sf, cf, pf = (os.path.join(DATA, 'n%d_%s' % (n, z)) for z in ('state.json', 'certs.jsonl', 'pre.jsonl'))
    S = json.load(open(sf)) if os.path.exists(sf) else None
    if S is None:
        near = sorted((abs(k - n), k) for k in range(33, 90) if k != n and abs(k - n) <= 6 and finished(k) and json.load(open(os.path.join(DATA, 'n%d_state.json' % k))).get('muv')); S = warm_mu(n, near[0][1]) if near else gridmu(n, wball); S['muv'] = 1
    if os.path.exists(pf): S['pre'] = max([S['pre']] + [json.loads(z)['id'] + 1 for z in open(pf) if z.endswith('\n')])
    out = open(cf, 'a'); pre = open(pf, 'a'); c0 = time.process_time(); tsave = time.time()
    def log(*z): S['log'] = S['log'][-80:] + [list(z)]
    while S['todo'] and time.time() - t0 < budget and not os.path.exists(os.path.join(DATA, 'STOP')):          # file STOP in the data folder: stop cleanly after the current box
        if time.time() - tsave > 90:
            out.flush(); pre.flush(); tsave = time.time(); S['cpu'] += time.process_time() - c0; c0 = time.process_time(); json.dump(S, open(sf + '.tmp', 'w')); os.replace(sf + '.tmp', sf)
        e = S['todo'].pop(); b, V1, ids = e[:3]; kids = e[3] if len(e) > 3 else None; V1 = None if V1 is None else Q(V1); L, H, u, v, m1, m2, s0 = [Q(z) for z in b]; full = m1 == 0 and m2 >= 9
        if L <= 1 <= H and u <= 1 <= v and H - L <= 2 * wball and v - u <= 2 * wball:
            c = ball_box(n, [L, H, u, v], th, S)
            if c is not None: out.write(json.dumps(c, separators=(',', ':')) + '\n'); S['done'] += 1
            else: log('BALL BOX FAILED', b); S.setdefault('stuck', []).append(b)
            continue
        geo = geometry(n, L, H, u, v, th)
        if isinstance(geo, str):
            out.write(json.dumps(dict(n=n, type='empty', box=b[:4]), separators=(',', ':')) + '\n'); S['empty'] += 1; continue
        ap = False; Va = rig.V1_apriori(n, L, v, geo['il'], geo['ih'])
        if Va is not None and (V1 is None or Va < V1): V1 = Va; ap = True; ids = []
        kw = dict(cfg(n), V1=V1, V1ap=ap, irange=(fmpq(0), fmpq(2)), mur=None if full else (m1, m2, s0)); st, c, P = vmode_pass(n, [L, H, u, v], th, S, **kw); af = float(P.x[P.names.index('a')]) if np.isfinite(P.x).all() else -9.0
        if st != 'ok' and af > 0:                                   # excluded in floating point, exact check failed: margin mode, then a finer grid
            log('exact', b, str(c)[:50])
            for o in (dict(mu=1e-2, wsj=2e-4, sub=kw['sub'] + 1), dict(mu=1e-2, wsj=2e-4, N=28, sub=7)):
                st, c, P = attempt(n, [L, H, u, v], th, amar=0.05, **dict(kw, **o)); S['sdp'] += 1
                if st == 'ok': break
        if st == 'ok' and Q(c['a']) > 0:
            if ids: c['pre'] = ids
            c['type'] = 'sdp'; out.write(json.dumps(c, separators=(',', ':')) + '\n'); S['done'] += 1; S['pieces'] += P.stats['pieces']; S['amin'] = min(S['amin'], float(c['a'])); log('OK', b, 'V1 %.3g' % fl(V1)); continue
        if st == 'ok':
            Vn = rup(arb(-Q(c['a']) / Q(c['q'])), 10 ** 9); log('V', b, '%.3g -> %.3g' % (fl(V1), fl(Vn)))
            if Vn < V1 * fmpq(85, 100):
                if ids: c['pre'] = ids
                pre.write(json.dumps(dict(c, id=S['pre']), separators=(',', ':')) + '\n'); ids = [S['pre']]; S['pre'] += 1; V1 = Vn; ap = False
        else: log('vmode', b, str(c)[:50], 'a %.3g' % af, str(P.status))
        S['fail'] += 1; vs = None if ap else str_q(V1)
        if kids is not None: S['todo'] += [[k, vs, ids] for k in kids]; continue
        w = [fl(H - L) / wref[0], fl(v - u) / wref[1], (0.02 if m2 >= 9 else fl(m2 - m1)) / wref[2]]
        if full: ch = [[L, H, u, v, Q(p), Q(q)] for p, q in zip(MCUT, MCUT[1:])]
        elif max(w) < 0.06: log('STUCK', b); S.setdefault('stuck', []).append(b); continue
        else:
            k = int(np.argmax(w)); x0, x1 = [(L, H), (u, v), (m1, m2)][k]; md = m1 + fmpq(3, 100) if k == 2 and m2 >= 9 else fmpq(((x0 + x1) / 2 * 10 ** 6).floor(), 10 ** 6); c1, c2 = [L, H, u, v, m1, m2], [L, H, u, v, m1, m2]; c1[2 * k + 1] = md; c2[2 * k] = md; ch = [c2, c1]
        S['todo'] += [[[str_q(z) for z in k] + [b[6]], vs, ids] for k in ch]
    out.close(); pre.close(); S['cpu'] += time.process_time() - c0; json.dump(S, open(sf, 'w'))
    print(time.strftime('%H:%M:%S'), 'n', n, 'todo', len(S['todo']), 'done', S['done'], 'empty', S['empty'], 'sdp', S['sdp'], 'fail', S['fail'], 'pre', S['pre'], 'pieces', S['pieces'], 'amin %.3g' % S['amin'], 'cpu %.0f s' % S['cpu'], 'stuck', len(S.get('stuck', [])), flush=True)
    return len(S['todo'])


def side_jobs(tmax=200):
    """small pending jobs (one shell command per file ../jobs/*.job) are run inside the same CPU slot turn, one after the other"""
    import glob, subprocess
    t0 = time.time()
    for f in sorted(glob.glob(os.path.join(DATA, '..', 'jobs', '*.job'))):
        if time.time() - t0 > tmax: break
        cmd = open(f).read().strip(); os.rename(f, f[:-4] + '.run')
        with open(f[:-4] + '.out', 'w') as g:
            try: subprocess.run(cmd, shell=True, stdout=g, stderr=subprocess.STDOUT, timeout=300, cwd=os.path.dirname(os.path.abspath(__file__)))
            except subprocess.TimeoutExpired: g.write('TIMEOUT')
        os.rename(f[:-4] + '.run', f[:-4] + '.ran')
    return time.time() - t0


if __name__ == '__main__':
    used = side_jobs()
    if len(sys.argv) > 2: sys.argv[2] = str(max(60.0, float(sys.argv[2]) - used))
    r = main(int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 450.0)
    sys.exit(0 if r == 0 else 3)
