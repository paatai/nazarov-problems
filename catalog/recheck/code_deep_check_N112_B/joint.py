# Curated by Paata Ivanisvili
"""Joint comparison (own semidefinite relaxation) for dimensions below 136: upper bound of p/a on a cell (r=a/n, h=H_f/a).
Idea of Section 26 of the text, own choice of constraints:
  variables: E_i=|T_i|^2/(a*ebar_i), i=4..12; triple contractions; Fisher information on 4 or 5 time cells; Gram matrix Omega of the linear
  projections; Gram matrices of means; tail w14; support excess t0,s0; theta = determinant cost.
  constraints: Gram matrices of the slices T_i[X^{i-k}] under f; matrix form of the slice recurrence for every k (common cutoff);
  Fisher Gram matrices; flattening bounds; nested tails; support inequalities; convex family of determinant majorants (rows.json).
Every constraint is a proved inequality (see the report).  Coefficients are balls; the solver only proposes dual matrices, the bound is
recomputed from them in ball arithmetic (weak duality with residual, all variables have proved bounds)."""
from hi_ind import *
import hi_ind
import clarabel, json, os
import scipy.sparse as sps
I_ = [4, 6, 8, 10, 12]
CELLS = [Fraction(1, 25), Fraction(4, 25), Fraction(9, 25), Fraction(16, 25), Fraction(1)]
HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = {int(k): [[Fraction(x) for x in r] for r in v] for k, v in json.loads("".join(l for l in open(os.path.join(HERE, "rows.json")) if not l.startswith("#")))["rows"].items()}
ZERO = arb(0)


def ell(j, n):
    return j * (j + n - 2)


def rq(x, up_=True):
    """rational number slightly above (below) the ball x"""
    f = float(x.upper()) if up_ else float(x.lower())
    return Fraction(f * (1 + 1e-12) if up_ else f * (1 - 1e-12))


class JDim:
    def __init__(s, n):
        s.n = n
        s.D = Dim(n)
        e = entry(s.D, Fraction(0), s.D.rmax, Fraction(0), Fraction(1))
        s.D.rows_build(e['v'] * Q("1.0001"), e['al'] * Q("1.0001"))
        s.rho = {m: Fraction(ell(m, n), 2 * n) for m in range(0, 25, 2)}
        s.cf = {}
        s.pw = {}
        s.pmc = {}
        N = s.D.N
        r4 = Fraction(3, (n - 1) * (n + 1)); d4 = n * (n + 2) * (n + 4) * (n + 6); L4 = r4 * d4 / (2 * n * n)
        r6 = -Fraction(15, (n - 1) * (n + 1) * (n + 3)); L6 = r6 * d4 * (n + 8) * (n + 10) / (24 * n ** 3)
        ph = lambda q: 1 - Fraction(10, q) + Fraction(36, q * (q + 2))
        m2 = Fraction(3 * (n + 4) * (n + 6), 4 * (n + 2) ** 2); m3 = 4 * L4 * m2 / (n + 4); m4 = m2 * L4 ** 2 / (2 * (n + 4) * (n + 6))
        s.geo = (m2, m3, m4, m3 * ph(n + 6), 12 * L6 * m2 / ((n + 4) * (n + 6)) * ph(n + 8))

    def coef(s, u, v, l):
        k = (u, v, l)
        if k not in s.cf:
            c = Fraction(comb(u, l) * comb(v, l) * factorial(l))
            for h in range(l):
                c /= 1 + Fraction(2 * (u + v - 2 * l + h), s.n)
            s.cf[k] = Q(c)
        return s.cf[k]

    def pint(s, c, p):
        """int x^{p-1} dx over time cell c"""
        k = (c, p)
        if k not in s.pw:
            a, b = Q(CELLS[c]), Q(CELLS[c + 1])
            s.pw[k] = (b / a).log() if p == 0 else (b ** Q(p) - a ** Q(p)) / Q(p)
        return s.pw[k]

    def pm(s, c, p, *ms):
        """int x^{p-1+sum rho_m} dx over time cell c, p integer (cached)"""
        k = (c, p) + ms
        if k not in s.pmc:
            s.pmc[k] = s.pint(c, p + sum(s.rho[m] for m in ms))
        return s.pmc[k]


class Prob:
    def __init__(s):
        s.names, s.bnd = {}, []
        s.lmi = []

    def var(s, name, b):
        if name not in s.names:
            s.names[name] = len(s.bnd); s.bnd.append(b)
        return s.names[name]

    def add(s, M):
        """M: dict (i,j)->expr for i<=j ; expr = dict var->arb with -1 the constant; d = size"""
        s.lmi.append(M)


def lin(*terms):
    e = {}
    for c, ex in terms:
        if isinstance(ex, dict):
            for k, v in ex.items():
                e[k] = e.get(k, ZERO) + c * v
        else:
            e[ex] = e.get(ex, ZERO) + c
    return e


def build(J, rm, rp, hm, hp, eps100, offs=(2, 4, 6, 8, 10, 13, 16), dat=None):
    n, N = J.n, J.D.N
    D = J.D
    if dat is None:
        dat = {}
        bound(D, rm, rp, hm, hp, data=dat)
    A = [Fraction(1), Fraction(1)] + [rq(x) for x in dat['A'][2:]]
    A.append(A[11] * n)
    Af = {4: rq(dat['A4f']), 6: rq(dat['A6f']), 8: A[8], 10: A[10], 12: A[12]}      # E_mu Pi[X^i]^2 for a unit tensor Pi of order i (A[4], A[6]: only orders >=6, >=8)
    M = {k: rq(v) for k, v in dat['M'].items()}
    ebar = {i: rq(dat['ebar'][i]) for i in I_}
    q4, Pa = rq(dat['q4']), Fraction(rp) * n
    m_mean = {4: rq(dat['m4']), 6: rq(dat['m6'])}
    P = Prob()
    E = {i: P.var(("E", i), 1.0) for i in I_}
    sq = lambda x: Fraction(float(x) ** .5)
    flat4 = {1: rq(dat['N4'][1].sqrt()), 2: q4}
    flat6 = {1: rq(dat['N6'][1].sqrt()), 2: rq(dat['N6'][2].sqrt()), 3: rq(dat['N6'][3].sqrt())}

    def flat(i, a):
        a = min(a, i - a)
        if a <= 0:
            return None
        return flat4[a] if i == 4 else flat6[a] if i == 6 else None

    sc = {}

    def scale(key):
        """proved bound of |tau_key| (rational); tau = <T_i,T_j,T_m>/a"""
        if key in sc:
            return sc[key]
        i, j, m = key
        if m <= 12:
            c = [float(Pa * ebar[i] * ebar[j] * ebar[m]) ** .5]
            for (p, q, r) in ((i, j, m), (j, i, m), (m, i, j)):
                f = flat(p, (p + q - r) // 2)
                if f is not None:
                    c.append(float(f) * float(ebar[q] * ebar[r]) ** .5)
            sc[key] = Fraction(min(c) * (1 + 1e-9))
        else:
            k = (i + j - m) // 2; u, v = i - k, j - k
            b = float((Af[i] if k == 0 else A[u]) * (Af[j] if k == 0 else A[v]) * ebar[i] * ebar[j]) ** .5
            for l in range(1, min(u, v) + 1):
                m2 = m - 2 * l
                if m2 >= 4:
                    b += float(J.coef(u, v, l).upper()) * float(scale(tuple(sorted((i, j, m2)))))
                elif m2 == 0 and i == j:
                    b += float(J.coef(u, v, l).upper()) * float(ebar[i])
            sc[key] = Fraction(b * (1 + 1e-9))
        return sc[key]

    def tau(i, j, m):
        """variable, its unit (rational); the proved bound of the variable is scale/unit"""
        key = tuple(sorted((i, j, m)))
        b = scale(key)
        if m <= 12:
            return P.var(("t",) + key, 1.0), b, key
        a, c, d = key
        k = (a + c - d) // 2
        unit = Fraction(float(A[a - k] * A[c - k] * ebar[a] * ebar[c]) ** .5)
        return P.var(("t",) + key, float(b / unit) * (1 + 1e-9)), unit, key

    nrm_, inv_, dk_ = {}, {}, {}

    def nrm(i, k):
        if (i, k) not in nrm_:
            nrm_[i, k] = sq(ebar[i] * A[i - k]); inv_[i, k] = 1 / Q(nrm_[i, k])
        return nrm_[i, k]

    def inv(i, k):
        nrm(i, k)
        return inv_[i, k]

    def Dk(i, j, k, w=None):
        """expression of D_ijk; w=(c,p): each harmonic part of degree m is multiplied by int_c x^{p-1+rho_m} dx"""
        L = dk_.get((i, j, k))
        if L is None:
            u, v = i - k, j - k
            L = []
            for l in range(0, min(u, v) + 1):
                m = u + v - 2 * l
                if m == 2:
                    continue
                c = J.coef(u, v, l)
                if m == 0:
                    if i == j:
                        L.append((E[i], 0, c * Q(ebar[i])))
                    continue
                t, s_, _ = tau(i, j, m)
                L.append((t, m, c * Q(s_)))
            dk_[i, j, k] = L
        e = {}
        for v, m, c in L:
            e[v] = e.get(v, ZERO) + (c if w is None else c * J.pm(w[0], w[1], m))
        return e

    G = {}
    for k in range(1, 11):
        idx = [i for i in I_ if i >= k]
        G[k] = {(i, j): Dk(i, j, k) for i in idx for j in idx if i <= j}
        P.add({(a, b): lin((inv(i, k) * inv(j, k), G[k][(i, j)])) for a, i in enumerate(idx) for b, j in enumerate(idx) if a <= b})
        for i in idx:
            if i - k >= 2:
                P.add({(0, 0): lin((ONE, E[i]), (-1 / Q(A[i - k] * ebar[i]), G[k][(i, i)]))})
    for i in I_:
        P.add({(0, 0): {-1: ONE, E[i]: -ONE}})
    # flattening bounds for triples
    done = set()
    for name in list(P.names):
        if name[0] != "t" or name[3] > 12:
            continue
        key = name[1:]
        i, j, m = key; t = P.names[name]; s_ = scale(key)
        for (p, q, r) in ((i, j, m), (j, i, m), (m, i, j)):
            l = (p + q - r) // 2
            f = flat(p, l)
            if f is None or (key, p, q, r) in done:
                continue
            done.add((key, p, q, r))
            z = Fraction(float(f) * float(ebar[q] * ebar[r]) ** .5 * (1 + 1e-9)) / s_
            if z > 3:
                continue
            if q == r:
                P.add({(0, 0): {E[q]: Q(z), t: -ONE}})
                zz = min(Fraction(2), f) * ebar[q] / s_ if (p == 4 and l == 2) else z
                P.add({(0, 0): {E[q]: Q(zz), t: ONE}})
            else:
                P.add({(0, 0): {E[q]: ONE}, (0, 1): {t: 1 / Q(z)}, (1, 1): {E[r]: ONE}})
    # linear projections
    lab = [("A", 4), ("A", 6), ("B", 6), ("A", 8), ("B", 8), ("A", 10), ("B", 10), ("A", 12), ("B", 12)]
    on = {}
    for a, (t1, i) in enumerate(lab):      # |A_i|<=flat*|T_i|, |B_i|<=(i-1)|T_{i-2}| |T_i|
        f = flat(i, 1) if t1 == "A" else (i - 1) * sq(M[i - 2]) * Fraction(1001, 1000)
        if f is None:
            f = sq(M[i]) * Fraction(1001, 1000) if i in M else sq(ebar[i] * Pa) * Fraction(1001, 1000)
        on[(t1, i)] = f * sq(ebar[i]) * Fraction(1001, 1000)
    Om = {}
    for a, x in enumerate(lab):
        for b, y in enumerate(lab):
            if a <= b:
                Om[(x, y)] = Om[(y, x)] = (P.var(("O", x, y), 1.0), Q(on[x] * on[y]))
    P.add({(a, b): {Om[(x, y)][0]: ONE} for a, x in enumerate(lab) for b, y in enumerate(lab) if a <= b})
    # scale of the projections as the solver sees them: small entries are fine

    def OmX(i, j, w=None):
        e = {}
        for t1, d1 in (("A", i), ("B", i - 2)):
            if (t1, i) not in on:
                continue
            for t2, d2 in (("A", j), ("B", j - 2)):
                if (t2, j) not in on:
                    continue
                v, c = Om[((t1, i), (t2, j))]
                if w is not None:
                    c = c * J.pm(w[0], w[1], d1, d2)
                e[v] = e.get(v, ZERO) + c
        return e
    b1, Ke, Ko, H, L, DW = B1, D.Ke, D.Ko, D.H, dat['L'], dat['DW']
    # slices in matrix form
    for k in range(1, 10):
        idx = [i for i in I_ if i > k]
        if not idx:
            continue
        even = (idx[0] - k) % 2 == 0
        big = [i for i in idx if even and i - k >= 4]
        MV = {}
        if big:
            for i in big:
                for j in big:
                    if i <= j:
                        MV[(i, j)] = MV[(j, i)] = P.var(("M", k, i, j), 1.0)
            P.add({(a, b): {MV[(i, j)]: ONE} for a, i in enumerate(big) for b, j in enumerate(big) if a <= b})
            mb = {}
            for i in big:
                u = i - k
                mb[i] = min(m_mean.get(u, M.get(u, A[u])), A[u])
                P.add({(0, 0): {E[i]: ONE, MV[(i, i)]: -ONE}})
        for o in offs:
            c = L * (Q(o) / N).exp(); Am = c if c > 1 else (ONE if c < 1 else c.max(ONE))
            B = D.Brad(Am)
            if B is None:
                continue
            for KK, om in ([(Ke, False)] if even else [(Ko, False)] + ([(H, True)] if k == 1 else [])):
                be = 1 - KK * B / N; g = KK / c ** 2
                R = {}
                # rows whose whole-ball error is large with this cutoff are dropped (principal submatrix)
                use = []
                for i in idx:
                    u = i - k
                    er = float(g) * u * u * .8 * factorial(u - 1) * 2.718281828 ** o / (n - 4) / float(A[u])
                    if er < .5:
                        use.append(i)
                if not use:
                    continue
                for a, i in enumerate(use):
                    for b, j in enumerate(use):
                        if a > b:
                            continue
                        s_ = inv(i, k) * inv(j, k)
                        uv = (i - k) * (j - k)
                        e = lin((-(be + g * uv / N) * s_, G[k][(i, j)]), (g * uv * s_, G[k + 1][(i, j)]))
                        if i in big and j in big:
                            e = lin((ONE, e), (be * s_ * Q(sq(mb[i] * ebar[i] * mb[j] * ebar[j]) * Fraction(10 ** 9 + 1, 10 ** 9)), MV[(i, j)]))
                        if a == b:
                            u = i - k
                            ee = Q("0.8") * N * factorial(u - 1) * Q(o).exp() / ((N - 1) * (N - 3) * c)
                            e = lin((ONE, e), ((g * u * u * ee + Q("0.000001")) * s_ * Q(ebar[i]), E[i]))
                        if om:
                            dl = Q("0.2")
                            e = lin((ONE, e), (b1 / Ke * (1 + dl) * s_, OmX(i, j)), (b1 / Ke * (1 + 1 / dl) * DW * s_, G[1][(i, j)]))
                        R[(a, b)] = e
                P.add(R)
    # Fisher matrices
    nc = len(CELLS) - 1
    F = [P.var(("F", c), 1.0) for c in range(nc)]
    tot = {-1: 2 * Q(hp)}
    for v in F:
        tot[v] = -Q(2)
    P.add({(0, 0): tot})
    for c in range(nc):
        fields = [(i, r) for i in I_ for r in (0, 1)]
        be = (lambda i: Fraction(0)) if c == 0 else (lambda i: 1 - Fraction(i, 2))
        # normalisation of the fields (floats)
        x_ = np.linspace(float(CELLS[c]), float(CELLS[c + 1]), 9)
        size = {}
        for (i, r) in fields:
            h = i - 1; tab = D.tab[i]
            ix = np.minimum((x_ * MESH).astype(int), MESH - 2)
            dens = sum(tab[q, ix - 1] * float(A[q]) for q in range(h + 1)) * x_ ** (h + i * (i - 2) / n)
            p = 2 * float(be(i) + r) - 1
            size[(i, r)] = Fraction(float((np.trapezoid(x_ ** p * dens, x_) * float(ebar[i])) ** .5))
        T = {(0, 0): {F[c]: Q(2)}}
        for a, (i, r) in enumerate(fields):
            T[(0, a + 1)] = {E[i]: Q(1 + Fraction(i - 2, n)) * J.pint(c, J.rho[i] + be(i) + r) * Q(ebar[i] / size[(i, r)])}
            for b, (j, s1) in enumerate(fields):
                if b < a:
                    continue
                p = be(i) + be(j) + r + s1
                assert p == int(p)
                w = (c, int(p))
                ii, jj = (i, j) if i <= j else (j, i)
                s_ = 1 / Q(size[(i, r)] * size[(j, s1)])
                T[(a + 1, b + 1)] = lin((s_, Dk(ii, jj, 1, w)), (-s_, OmX(i, j, w)))
        P.add(T)
    # energies, tails, support excess
    tl = {k: rq(dat['tl'][k]) for k in dat['tl']}
    w14 = P.var("w14", 1.0)
    w = {i: Q(ebar[i]) * D.ck[i] for i in I_}
    P.add({(0, 0): {-1: ONE, w14: -ONE}})
    P.add({(0, 0): {w14: ONE}})
    P.add({(0, 0): {-1: Q(tl[12]), E[12]: -w[12], w14: -Q(tl[14])}})
    P.add({(0, 0): {-1: Q(tl[10]), E[10]: -w[10], E[12]: -w[12], w14: -Q(tl[14])}})
    lam = lambda j: Q(Fraction(ell(j, n), n))
    G0 = {E[i]: w[i] / lam(i) for i in I_}; G0[w14] = Q(tl[14]) / lam(14)
    V0 = {E[i]: w[i] / lam(i) ** 2 for i in I_}; V0[w14] = Q(tl[14]) / lam(14) ** 2
    S0 = {E[i]: w[i] * Q(1 - Fraction(1, ell(i, n))) ** 2 for i in I_}; S0[w14] = Q(tl[14])
    DD = {E[i]: w[i] * Q(1 - Fraction(n - 2, ell(i, n))) for i in I_}; DD[w14] = Q(tl[14])
    Gmax = sum(G0.values(), ZERO); Vmax = sum(V0.values(), ZERO); Smax = sum(S0.values(), ZERO)
    k2 = Q(Fraction(n + 1, 2)).lgamma() - Q(Fraction(n, 2) + 1).lgamma()
    Z = Q(Fraction(n * n, 2 * (n + 1))) * arb.pi() * (2 * k2).exp() * (3 * Q(rp) * N / (N - 1)).exp()
    Zq = rq(Z)
    s0max = rq((Q(Zq) - 1) * Gmax); t0max = rq(Gmax + (N * Smax * Q(s0max)).sqrt())
    t0 = P.var("t0", 1.0); s0 = P.var("s0", 1.0)
    P.add({(0, 0): {t0: ONE}}); P.add({(0, 0): {s0: ONE}}); P.add({(0, 0): {-1: ONE, t0: -ONE}}); P.add({(0, 0): {-1: ONE, s0: -ONE}})
    k_ = Q(Fraction(1, 20)); rk = k_.sqrt()
    qa = Q(rm) * N
    T = {(0, 0): {s0: N * Q(s0max) * k_}, (0, 1): lin((-rk, G0), (rk * Q(t0max), t0)), (1, 1): S0, (0, 2): {t0: qa.sqrt() * rk * Q(t0max)}, (2, 2): {-1: ONE}}
    P.add(T)
    for i in range(0, 25):
        u = Fraction(i, 50)
        den = Q(Zq - (1 + u) ** 2)
        bu = Q(u) / den; db = 1 / den + 2 * Q(u * (1 + u)) / den ** 2
        P.add({(0, 0): lin((ONE, G0), (-(bu - db * Q(u)) * Q(t0max), t0), (-db * Q(s0max), s0))})
    # objective
    eps = Fraction(eps100, 100); eta = Q(1 / (1 + eps)); Gam = -(1 - eta).log() - eta; xi = 1 - eta
    c1, c2 = (1 + eta ** 2 / (1 - eta)) / Gam, 2 + eta ** 2 / Gam
    p0 = rq(amax(arb(4), c1 * Q("1.000001"), c2)); p0 = Q(p0)
    assert p0 * Gam > 1 + eta ** 2 / (1 - eta) and (p0 - 2) * Gam > eta ** 2 and p0 >= 4
    Bs = 1 - p0 * (Q(Pa) * Vmax).sqrt() / (2 * N)
    assert Bs > 0
    cs = Q("0.8") * xi ** 2 / (2 * (1 + xi * (Q(Zq).sqrt() - Q(HF))))
    m2, m3, m4, j1, j2 = J.geo
    ck4 = D.ck[4]
    t444, s444, _ = tau(4, 4, 4); t446, s446, _ = tau(4, 4, 6)
    oaa, coa = Om[(("A", 4), ("A", 4))]
    # any theta below all rows' costs is enough: theta <= cost_row
    rows = ROWS[eps100]
    plain = lin((Gam, DD))
    costs = [plain]
    for (Y, B, X, Jc, Pc, C) in rows:
        e = lin((Q(Y), DD))
        e = lin((ONE, e), ((Q(B) * Q(Fraction(3, 4)) + Q(X * m2)) * w[4], E[4]))
        e = lin((ONE, e), (ck4 * Q(Jc * j1 + Pc * m3) * Q(s444), t444), (ck4 * Q(Jc * j2) * Q(s446), t446))
        # quartic: m4 (8 omega + 52 tr T4^4), tr T4^4 <= (q-2) tr T4^3 + 2 q |T4|^2
        e = lin((ONE, e), (ck4 * Q(C * m4 * 8) * coa, oaa), (ck4 * Q(C * m4 * 52 * (q4 - 2)) * Q(s444), t444), (ck4 * Q(C * m4 * 104 * q4) * Q(ebar[4]), E[4]))
        costs.append(e)
    Tmax = rq(Gam * sum(DD.values(), ZERO))
    th = P.var("theta", 1.0)
    P.add({(0, 0): {-1: ONE, th: -ONE}})
    for e in costs:
        P.add({(0, 0): lin((1 / Q(Tmax), e), (-ONE, th))})
    obj = {}
    obj = lin((Q(Tmax) / Bs, th), (1 / (N * Bs), G0), ((p0 + 2) / (N * Bs) + (p0 / (N * Bs)) ** 2 + 4 / N, V0), (xi / Bs * Q(t0max), t0), (-cs / Bs * Q(s0max), s0))
    P.h = dict(E=E, A=A, Af=Af, M=M, ebar=ebar, Pa=Pa, q4=q4, tau=tau, Dk=Dk, OmX=OmX, nrm=nrm, F=F, G=G, Om=Om, inv=inv)     # used by joint2.py
    return P, obj, dat


def solve(P, obj, verbose=False):
    nv = len(P.bnd)
    rI, cI, val, b = [], [], [], []
    cones = []
    row = 0
    lin_rows = [M for M in P.lmi if len(M) == 1]
    psd = [M for M in P.lmi if len(M) > 1]
    for M in lin_rows:
        ex = M[(0, 0)]
        b.append(float(ex.get(-1, ZERO).mid()))
        for v, c in ex.items():
            if v >= 0:
                rI.append(row); cI.append(v); val.append(-float(c.mid()))
        row += 1
    cones.append(clarabel.NonnegativeConeT(row))
    r2 = 2 ** .5
    sizes = []
    for M in psd:
        d = max(k[1] for k in M) + 1
        sizes.append(d)
        for j in range(d):
            for i in range(j + 1):
                ex = M.get((i, j), {})
                f = 1. if i == j else r2
                b.append(f * float(ex.get(-1, ZERO).mid()))
                for v, c in ex.items():
                    if v >= 0:
                        rI.append(row); cI.append(v); val.append(-f * float(c.mid()))
                row += 1
        cones.append(clarabel.PSDTriangleConeT(d))
    A = sps.csc_matrix((val, (rI, cI)), shape=(row, nv))
    q = np.zeros(nv)
    for v, c in obj.items():
        if v >= 0:
            q[v] = -float(c.mid())
    st = clarabel.DefaultSettings(); st.verbose = verbose; st.max_iter = 100; st.max_threads = 1
    st.tol_gap_abs = st.tol_gap_rel = 1e-6; st.tol_feas = 1e-7
    sol = clarabel.DefaultSolver(sps.csc_matrix((nv, nv)), q, A, np.array(b), cones, st).solve()
    return sol, lin_rows, psd, sizes


def certify(P, obj, z, lin_rows, psd, sizes):
    """rigorous upper bound of the objective from the proposed dual vector z"""
    coef = {k: v for k, v in obj.items()}
    beta = coef.pop(-1, ZERO)
    acc = {}
    pos = 0

    def put(ex, y):
        for v, c in ex.items():
            acc[v] = acc.get(v, ZERO) + c * y
    for M in lin_rows:
        y = max(float(z[pos]), 0.); pos += 1
        if y > 1e-12:
            put(M[(0, 0)], arb(y))
    r2 = 2 ** .5
    for M, d in zip(psd, sizes):
        Y = np.zeros((d, d))
        for j in range(d):
            for i in range(j + 1):
                v = float(z[pos]); pos += 1
                Y[i, j] = Y[j, i] = v if i == j else v / r2
        w, V = np.linalg.eigh(Y)
        Y = (V * np.maximum(w, 0)) @ V.T
        Y = (Y + Y.T) / 2
        tr = max(np.trace(Y), 1e-14)
        Y[np.arange(d), np.arange(d)] += tr * 1e-11 + 1e-16
        # proof of positive definiteness: ball LDL'
        W = [[arb(Y[i, j]) for j in range(d)] for i in range(d)]
        for i in range(d):
            assert W[i][i] > 0
            for k in range(i + 1, d):
                f = W[k][i] / W[i][i]
                for l in range(i + 1, d):
                    W[k][l] = W[k][l] - f * W[i][l]
        for (i, j), ex in M.items():
            y = arb(Y[i, j]) * (1 if i == j else 2)
            put(ex, y)
    beta += acc.pop(-1, ZERO)
    res = ZERO
    for v in range(len(P.bnd)):
        c = coef.get(v, ZERO) + acc.get(v, ZERO)
        res += arb(abs(c).upper()) * arb(P.bnd[v])
    return beta + res, res


def score(best, rm):
    if rm > 0:
        r = Q(rm)
        return best + (1 + Q("0.965") * r * best).log() / (2 * r)
    return Q(Fraction(593, 400)) * best


if __name__ == "__main__":
    n = int(sys.argv[1]); t = time.time()
    J = JDim(n); print("tables %.1fs" % (time.time() - t))
    for c in eval(sys.argv[2]):
        c = [Fraction(str(x)) for x in c]
        for e in eval(sys.argv[3]):
            t = time.time(); P, obj, dat = build(J, *c, e); t1 = time.time()
            sol, lr, psd, sizes = solve(P, obj); t2 = time.time()
            ub, res = certify(P, obj, sol.z, lr, psd, sizes); t3 = time.time()
            print(n, [float(x) for x in c], "eps", e, sol.status, "sdp %.5f" % (-sol.obj_val), "certified p/a <= %.5f (residual %.1e) score %.5f" % (up(ub), up(res), up(score(ub, c[0]))), "E", [round(sol.x[P.names[("E", i)]], 3) for i in I_], "vars", len(P.bnd), "lmi", len(psd), "times %.1f %.1f %.1f" % (t1 - t, t2 - t1, t3 - t2), flush=True)
