"""Blind reconstruction A (fiid-o2): local check of the transition gadgets on <c>-columns.

Evidence only.  Elements of Gamma = Z^2 x|_rho Z are tuples (x, y, n).
For c = (w, 2m) with rho^{2m} != I ("helical"), columns are the cosets g<c>; the column
of g is indexed by its unique point of t-exponent in [0, 2m) (its "base"), and g = base c^q.
Phases R^{(r)}, r in Z/4m: g is matched to gc if (h(g) - r) mod 4m < 2m, else to gc^{-1}.
A gadget for the ordered pair (R^{(r_lo)}, R^{(r_hi)}), |r_hi - r_lo| = 1, starts at a hole
on an active column, follows a word of cross edges g_1 ... g_n through passive bridge columns
(one defect per bridge, of odd length |d| in {1,3,5} with forced sign and free residue mod 3)
and ends at a hole on another active column of the same type.
The script builds the resulting matching on the involved columns and checks that it is a
perfect matching made of S-edges, equal to R^{(r_lo)} far below and R^{(r_hi)} far above,
and that the partner column does not depend on the orientation or on the base column.
"""
import itertools
import random
import sys

RHO = {'tri': ((0, -1), (1, -1)), 'hex': ((1, -1), (1, 0))}
ORD = {'tri': 3, 'hex': 6}


def mat_vec(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def mat_mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


_POW = {}


def rho_pow(G, n):
    n %= ORD[G]
    key = (G, n)
    if key not in _POW:
        M = ((1, 0), (0, 1))
        for _ in range(n):
            M = mat_mul(RHO[G], M)
        _POW[key] = M
    return _POW[key]


def mul(G, g, h):
    w = mat_vec(rho_pow(G, g[2]), (h[0], h[1]))
    return (g[0] + w[0], g[1] + w[1], g[2] + h[2])


def inv(G, g):
    w = mat_vec(rho_pow(G, -g[2]), (g[0], g[1]))
    return (-w[0], -w[1], -g[2])


def power(G, g, k):
    r = (0, 0, 0)
    b = g if k >= 0 else inv(G, g)
    for _ in range(abs(k)):
        r = mul(G, r, b)
    return r


class Columns:
    def __init__(self, G, c):
        assert c[2] > 0 and c[2] % 2 == 0
        self.G, self.c, self.m2 = G, c, c[2]
        self.cache = {}

    def cpow(self, j):
        if j not in self.cache:
            self.cache[j] = power(self.G, self.c, j)
        return self.cache[j]

    def col(self, g):
        q = g[2] // self.m2
        return mul(self.G, g, self.cpow(-q)), q

    def point(self, base, j):
        return mul(self.G, base, self.cpow(j))

    def phase_partner(self, r, g):
        if (g[2] - r) % (2 * self.m2) < self.m2:
            return mul(self.G, g, self.c)
        return mul(self.G, g, inv(self.G, self.c))

    def pi(self, tau, r):
        return 0 if (tau - r) % (2 * self.m2) < self.m2 else 1


def pick_d(sign, res):
    for a in (1, 3, 5):
        d = sign * a
        if d % 3 == res % 3:
            return d
    raise AssertionError


def build_gadget(C, pattern, s0, eres, r_lo, r_hi, X, sigma):
    G = C.G
    tau0 = X[2]
    assert C.pi(tau0, r_lo) != C.pi(tau0, r_hi), 'start column not active'
    s = next(j for j in range(sigma, sigma + 6) if j % 3 == s0 % 3 and j % 2 == C.pi(tau0, r_lo))
    P = C.point(X, s)
    edges, bridges = [], []
    for i, g in enumerate(pattern):
        Q = mul(G, P, g)
        B, t1 = C.col(Q)
        edges.append((P, Q))
        if i < len(pattern) - 1:
            tb = B[2]
            if C.pi(tb, r_lo) != C.pi(tb, r_hi):
                return None, 'bridge active'
            pb = C.pi(tb, r_lo)
            sign = 1 if t1 % 2 == pb else -1
            d = pick_d(sign, eres[i])
            t2 = t1 + d
            bridges.append((B, min(t1, t2), max(t1, t2), pb))
            P = C.point(B, t2)
        else:
            Xp, sp = B, t1
    info = dict(s=s, Xp=Xp, sp=sp, bridges=bridges, edges=edges)
    if Xp[2] != tau0:
        return None, 'end type differs'
    if sp % 2 != C.pi(tau0, r_lo):
        return None, 'end hole parity wrong'
    cols = [X, Xp] + [b[0] for b in bridges]
    if len(set(cols)) != len(cols):
        return None, 'columns not distinct'
    return info, 'ok'


def check_matching(C, S, info, X, r_lo, r_hi, L=None):
    G = C.G
    if L is None:
        used = [info['s'], info['sp']] + [b[1] for b in info['bridges']] + [b[2] for b in info['bridges']]
        L = 30 + max(abs(u) for u in used)
    gad = {}
    for P, Q in info['edges']:
        gad[P] = Q
        gad[Q] = P
    holes = {(X, info['s']), (info['Xp'], info['sp'])}
    defect = {}
    for B, lo, hi, pb in info['bridges']:
        defect[B] = (lo, hi, pb)
    cols = [X, info['Xp']] + list(defect)

    def partner(base, j):
        g = C.point(base, j)
        if g in gad:
            return gad[g]
        if base in defect:
            lo, hi, pb = defect[base]
            if lo < j < hi:
                if (j - (pb + 1)) % 2 == 0:
                    return C.point(base, j + 1)
                return C.point(base, j - 1)
            return C.phase_partner(r_lo, g)
        hole = info['s'] if base == X else info['sp']
        assert j != hole
        return C.phase_partner(r_lo if j < hole else r_hi, g)

    Sset = set(S) | {inv(G, x) for x in S}
    bad = 0
    pts = {}
    for base in cols:
        for j in range(-L, L + 1):
            pts[C.point(base, j)] = (base, j)
    for base in cols:
        for j in range(-L + 8, L - 7):
            g = C.point(base, j)
            p = partner(base, j)
            if mul(G, inv(G, g), p) not in Sset:
                bad += 1
                continue
            if p not in pts:
                bad += 1
                continue
            b2, j2 = pts[p]
            if partner(b2, j2) != g:
                bad += 1
    for base in (X, info['Xp']):
        for j in list(range(-L + 8, -L + 14)):
            if partner(base, j) != C.phase_partner(r_lo, C.point(base, j)):
                bad += 1
        for j in list(range(L - 14, L - 7)):
            if partner(base, j) != C.phase_partner(r_hi, C.point(base, j)):
                bad += 1
    return bad


def search(G, c, S, pattern, r, rng, nbase=4, verbose=False):
    """Find residues giving a valid fixed pairing for the elementary transition {r, r+1}."""
    C = Columns(G, c)
    m2 = c[2]
    tau0 = r % m2
    nb = len(pattern) - 1
    combos = list(itertools.product(range(3), repeat=1 + nb))
    rng.shuffle(combos)
    for combo in combos:
        s0, eres = combo[0], list(combo[1:])
        disp, ok = None, True
        for t in range(nbase):
            x = (rng.randint(-9, 9), rng.randint(-9, 9), tau0)
            res = []
            for (rl, rh) in ((r, r + 1), (r + 1, r)):
                sigma = rng.randint(-12, 12)
                info, msg = build_gadget(C, pattern, s0, eres, rl, rh, x, sigma)
                if info is None:
                    ok = False
                    break
                if check_matching(C, S, info, x, rl, rh):
                    return ('BAD', combo, msg)
                res.append(info)
            if not ok:
                break
            d = [(i['Xp'][0] - x[0], i['Xp'][1] - x[1]) for i in res]
            if d[0] != d[1] or d[0] == (0, 0):
                ok = False
                break
            if disp is None:
                disp = d[0]
            elif disp != d[0]:
                ok = False
                break
            # same-type bridge slots must differ by +-Delta (no collision across pairs)
            br = res[0]['bridges']
            for i1 in range(len(br)):
                for i2 in range(i1 + 1, len(br)):
                    if br[i1][0][2] == br[i2][0][2]:
                        dv = (br[i2][0][0] - br[i1][0][0], br[i2][0][1] - br[i1][0][1])
                        if dv not in (disp, (-disp[0], -disp[1])):
                            ok = False
        if ok and disp is not None:
            return ('OK', combo, disp)
    return ('NONE', None, None)


def in_IplusRho(G, w):
    if G == 'tri':
        return True
    return (w[0] + w[1]) % 3 == 0


def commutes(G, a, b):
    return mul(G, a, b) == mul(G, b, a)


def run_case(name, G, c, S, pattern, rng, log):
    m2 = c[2]
    tot = 0
    for r in range(2 * m2):
        st, combo, disp = search(G, c, S, pattern, r, rng)
        tot += st != 'OK'
        log.append(f'{name} r={r}: {st} residues={combo} Delta={disp}')
    return tot


def check_opposite(G, c, S, s, rng, L=30):
    """m = 1 (h(c) = 2): opposite transitions r <-> r+2, direct pairing of type eps with type 1-eps by one s-edge."""
    C = Columns(G, c)
    assert c[2] == 2
    k = s[2]
    eta0 = (k - 1) // 2
    Sset = set(S) | {inv(G, x) for x in S}
    bad = 0
    for r in range(4):
        eps = 0 if (r - eta0) % 2 == 0 else 1
        for j0 in range(3):
            ends = set()
            for t in range(3):
                x = (rng.randint(-9, 9), rng.randint(-9, 9), eps)
                for (rl, rh) in ((r, r + 2), (r + 2, r)):
                    sigma = rng.randint(-8, 8)
                    s0 = next(j for j in range(sigma, sigma + 6) if j % 3 == j0 and j % 2 == C.pi(eps, rl))
                    P = C.point(x, s0)
                    Q = mul(G, P, s)
                    Xp, sp = C.col(Q)
                    if Xp[2] != 1 - eps or sp % 2 != C.pi(1 - eps, rl):
                        bad += 1
                        continue
                    ends.add((Xp[0] - x[0], Xp[1] - x[1]))

                    def partner(base, j, hole):
                        g = C.point(base, j)
                        if j == hole:
                            return Q if g == P else P
                        return C.phase_partner(rl if j < hole else rh, g)
                    for base, hole in ((x, s0), (Xp, sp)):
                        for j in range(-L + 4, L - 3):
                            g = C.point(base, j)
                            p = partner(base, j, hole)
                            if mul(G, inv(G, g), p) not in Sset:
                                bad += 1
                                continue
                            b2, j2 = C.col(p)
                            h2 = s0 if b2 == x else (sp if b2 == Xp else None)
                            if h2 is None or partner(b2, j2, h2) != g:
                                bad += 1
            if len(ends) != 1:
                bad += 1
    return bad


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    log, fails = [], 0
    for G_, c_, s_ in [('hex', (1, 0, 2), (1, 0, 3)), ('hex', (1, 1, 2), (0, 1, 1)), ('hex', (2, 0, 2), (-1, 2, -3)),
                       ('hex', (0, 1, 2), (1, -1, 5))]:
        b_ = check_opposite(G_, c_, [c_, s_], s_, rng)
        fails += b_ > 0
        log.append(f'Q1-opposite {G_} c={c_} s={s_}: defects={b_}')
    e1 = (1, 0, 0)
    # Q2: hexacosm S = {e1 t^3, e1 t^2}; c = e1 t^2, s = e1 t^3, pattern (s, s)
    c, s = (1, 0, 2), (1, 0, 3)
    fails += run_case('Q2 hex c=e1t2 s=e1t3', 'hex', c, [c, s], [s, s], rng, log)
    # Q1: random hexacosm c=(w,2), w not in (I+rho)Z^2, random odd s
    for _ in range(6):
        while True:
            w = (rng.randint(-3, 3), rng.randint(-3, 3))
            if not in_IplusRho('hex', w):
                break
        k = rng.choice([1, 3, 5, -1, -3, 7])
        s = (rng.randint(-2, 2), rng.randint(-2, 2), k)
        c = (w[0], w[1], 2)
        fails += run_case(f'Q1 hex c={c} s={s}', 'hex', c, [c, s], [s, s], rng, log)
    # Q3: tricosm S = {e1 t^3, t^4}; c = t^4, s = e1 t^3, pattern s^4
    c, s = (0, 0, 4), (1, 0, 3)
    fails += run_case('Q3 tri c=t4 s=e1t3', 'tri', c, [c, s], [s] * 4, rng, log)
    # Q4 case 1: random c=(w,4), odd s not commuting with c, both groups
    for G in ('tri', 'hex'):
        cnt = 0
        while cnt < 4:
            w = (rng.randint(-2, 2), rng.randint(-2, 2))
            k = rng.choice([1, 3, 5, -3, -1])
            s = (rng.randint(-2, 2), rng.randint(-2, 2), k)
            c = (w[0], w[1], 4)
            if commutes(G, s, c):
                continue
            cnt += 1
            fails += run_case(f'Q4.1 {G} c={c} s={s}', G, c, [c, s], [s] * 4, rng, log)
    # Q4 case 2, tricosm: c = t^4, s = t^3 (central), b = e1 t^4 (h_b = 4 mod 8): pattern s s b s s
    c, s, b = (0, 0, 4), (0, 0, 3), (1, 0, 4)
    fails += run_case('Q4.2 tri c=t4 s=t3 b=e1t4', 'tri', c, [c, s, b], [s, s, b, s, s], rng, log)
    # Q4 case 2, tricosm: c = t^4, s = t^3, b = e1 t^2 (h_b = 2 mod 4): pattern s b^e s
    c, s, b = (0, 0, 4), (0, 0, 3), (1, 0, 2)
    eps = 1 if ((2 * 3 + 2) // 4) % 2 == 0 else -1
    bb = b if eps == 1 else inv('tri', b)
    fails += run_case('Q4.2 tri c=t4 s=t3 b=e1t2', 'tri', c, [c, s, b], [s, bb, s], rng, log)
    # Q4 case 2, tricosm with non-central s: c=(e2,4)=r^4, r=(e2,1), s = r^{-1}... (odd power), b not in C(c)
    r_ = (0, 1, 1)
    c = power('tri', r_, 4)
    s = power('tri', r_, -3)
    for b in [(1, 0, 4), (1, 1, 2), (2, -1, -2), (1, 0, 12)]:
        if commutes('tri', b, c):
            continue
        hb = b[2]
        if hb % 8 == 0:
            continue
        if hb % 4 == 2:
            k = s[2]
            eps = 1 if ((2 * k + hb) // 4) % 2 == 0 else -1
            pat = [s, b if eps == 1 else inv('tri', b), s]
        else:
            pat = [s, s, b, s, s]
        fails += run_case(f'Q4.2 tri c={c} s={s} b={b}', 'tri', c, [c, s, b], pat, rng, log)
    # Q4 case 2, hexacosm: c = r^4 with r = (u,1) (so c=(w,4), w in (I+rho)Z^2), s = r^q, b not in C(c)
    for u in [(1, 0), (0, 1), (1, 1)]:
        r_ = (u[0], u[1], 1)
        c = power('hex', r_, 4)
        s = power('hex', r_, rng.choice([1, -1, 3, -3]))
        for b in [(1, 0, 4), (1, 0, 2), (0, 1, -2), (2, 1, 12)]:
            if commutes('hex', b, c):
                continue
            hb = b[2]
            if hb % 8 == 0:
                continue
            if hb % 4 == 2:
                k = s[2]
                eps = 1 if ((2 * k + hb) // 4) % 2 == 0 else -1
                pat = [s, b if eps == 1 else inv('hex', b), s]
            else:
                pat = [s, s, b, s, s]
            fails += run_case(f'Q4.2 hex c={c} s={s} b={b}', 'hex', c, [c, s, b], pat, rng, log)
    # general helical exponents 2m with 3 not dividing m: m = 4, 5 (single-s gadgets s^{2m})
    for G in ('tri', 'hex'):
        for m in (4, 5):
            while True:
                w = (rng.randint(-2, 2), rng.randint(-2, 2))
                s = (rng.randint(-2, 2), rng.randint(-2, 2), rng.choice([1, 3, -7]))
                c = (w[0], w[1], 2 * m)
                if not commutes(G, s, c):
                    break
            fails += run_case(f'M1 {G} c={c} s={s}', G, c, [c, s], [s] * (2 * m), rng, log)
    # negative controls (Lemma N): s in C(c) must give Delta = 0 for every residue choice, so no gadget is found
    neg = 0
    controls = [('hex', power('hex', (1, 0, 1), 2), (1, 0, 1), 1), ('tri', (0, 0, 4), (0, 0, 1), 2),
                ('hex', power('hex', (0, 1, 1), 4), (0, 1, 1), 2), ('tri', power('tri', (1, 0, 1), 4), power('tri', (1, 0, 1), -3), 2)]
    for G_, c_, s_, m_ in controls:
        assert commutes(G_, s_, c_)
        for r in range(4 * m_):
            st, _, _ = search(G_, c_, [c_, s_], [s_] * (2 * m_), r, rng, nbase=2)
            neg += st == 'OK'
            log.append(f'NEGATIVE CONTROL {G_} c={c_} s={s_} r={r}: {st}')
    print('\n'.join(log))
    print('TOTAL elementary transitions without a valid fixed-pairing gadget:', fails)
    print('NEGATIVE CONTROLS that wrongly found a gadget:', neg)


if __name__ == '__main__':
    main()
