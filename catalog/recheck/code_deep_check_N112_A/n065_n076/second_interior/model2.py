# Curated by Paata Ivanisvili
"""Second program, part 4: all matrix inequalities (SYSTEM.md 8-13) as linear forms in the coordinates.  A linear form is a dictionary {coordinate: ball}, the constant has the key 1.
The blocks stand in the order of the certificates (block numbers)."""
import itertools
from consts import *
from slices2 import B1, rjs, dd, el, ratio_w, slices, weight, DW, wj as _wj
from tails2 import tails
from flint import fmpq
PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
# ---------------------------------------------------------------- exact algebra
@ functools.lru_cache(maxsize=None)
def cname(deg, m):
    """name of a contraction of four tensors = isomorphism class of a multigraph with labelled degrees: smallest (degrees, adjacency) over all permutations"""
    A = {}
    for (a, b), c in zip(PAIRS, m): A[a, b] = A[b, a] = c
    assert min(m) >= 0 and all(sum(A[a, b] for b in range(4) if b != a) == deg[a] for a in range(4)), (deg, m)
    return ('g',)+min((tuple(deg[p[i]] for i in range(4)), tuple(A[p[a], p[b]] for a, b in PAIRS)) for p in itertools.permutations(range(4)))
def g4(deg, m): return {cname(tuple(deg), tuple(m)): fmpq(1)}
def tri3(a, b, c):
    s = sorted((a, b, c))
    if s[0] == 0: return {('e', s[1]): fmpq(1)} if s[1] == s[2] else {}
    return {} if s[0] == 2 or s[2] > s[0]+s[1] else {('t',)+tuple(s): fmpq(1)}
def lin(*tm):
    o = {}
    for c, f in tm:
        for k, v in f.items(): o[k] = o[k]+c*v if k in o else c*v
    return o
def rho(j, n): return fmpq(j*(j+n-2), 2*n)
@ functools.lru_cache(maxsize=None)
def Dform(i, j, k, n):
    """D_ijk(x)=sum_r c_r x^{rho_{u+v-2r}} <T_{u+v-2r},T_i:_{k+r}T_j>/a, u=i-k, v=j-k; c_r=prod_{s<r}(u-s)(v-s)/(rho_{u+v-2s}-rho_{u+v-2r})"""
    u, v = i-k, j-k; o = {}
    for t in range(min(u, v)+1):
        c = fmpq(1); N = u+v
        for s in range(t): c *= fmpq((u-s)*(v-s))/(rho(N-2*s, n)-rho(N-2*t, n))
        f = tri3(i, j, N-2*t)
        if f: o[N-2*t] = lin((c, f))
    return o
def D1(i, j, k, n): return lin(*[(1, f) for f in Dform(i, j, k, n).values()])
def Mean(i, j, k): return {} if i-k in (0, 2) or j-k in (0, 2) else g4((i, i-k, j, j-k), (i-k, k, 0, 0, 0, j-k))
def Proj(i, j, k, n):
    """list of (p,s,form): E T_i[X^{i-k}]X^T=x^{rho_{i-k+1}}T_i:T_{i-k+1}+(i-k)n/(n+2(i-k-1)) x^{rho_{i-k-1}} T_i:T_{i-k-1}, products divided by a"""
    def parts(i):
        N = i-k+1; return [(N, 0, fmpq(1))]+([(N-2, 1, fmpq((i-k)*n, n+2*(i-k-1)))] if N-2 >= 4 else [])
    o = []
    for p, a, ca in parts(i):
        for s, b, cb in parts(j):          # vertices T_i,T_p,T_j,T_s; the slot of X^T is a slot of T_p (a=0) or of T_i (a=1)
            m = {(0, 0): (i-k, k, 0, 0, 1, j-k), (0, 1): (i-k, k, 0, 1, 0, j-k-1), (1, 0): (i-k-1, k, 1, 0, 0, j-k), (1, 1): (i-k-1, k+1, 0, 0, 0, j-k-1)}[a, b]; o.append((p, s, lin((ca*cb, g4((i, p, j, s), m)))))
    return o
def Proj1(i, j, k, n): return D1(i, j, k, n) if i-k == 1 or j-k == 1 else lin(*[(1, f) for _, _, f in Proj(i, j, k, n)])
def signs(m, a, k):
    """subsets A of {0..m-1} with a elements and weight prod_{r<k}(1[2r in A]-1[2r+1 in A])"""
    for ch in itertools.product((0, 1), repeat=k):
        for R in itertools.combinations(range(2*k, m), a-k): yield frozenset([2*i+c for i, c in enumerate(ch)]+list(R)), -1 if sum(ch) % 2 else 1
@ functools.lru_cache(maxsize=None)
def Gram(m, k):
    """block 'contr m= k=': types (i,j,c), i<=j in {4,6,8}, i+j-2c=m"""
    ty = [(i, j, c) for i in (4, 6, 8) for j in (4, 6, 8) if i <= j for c in range(i+1) if i+j-2*c == m and not (i == j == c) and k <= min(i-c, j-c) and not (i == j and k % 2)]
    if not ty: return None
    M = [[None]*(len(ty)+(k == 0 and m >= 4)) for _ in range(len(ty)+(k == 0 and m >= 4))]
    for x, (i, j, c) in enumerate(ty):
        for y, (i2, j2, c2) in enumerate(ty):
            if y < x: M[x][y] = M[y][x]; continue
            cnt = {}
            for A, s in signs(m, i-c, k):
                for B, t in signs(m, i2-c2, k): o = len(A & B); cnt[o] = cnt.get(o, 0)+s*t
            M[x][y] = lin(*[(w, g4((i, j, i2, j2), (c, o, i-c-o, i2-c2-o, m-(i-c)-(i2-c2)+o, c2))) for o, w in cnt.items() if w])
    if k == 0 and m >= 4:
        for x, (i, j, c) in enumerate(ty): M[x][-1] = M[-1][x] = lin((math.comb(m, i-c), tri3(i, j, m)))
        M[-1][-1] = {('e', m): fmpq(1)}
    return ty, M
def pairings(p):
    """multiplicities (m01..m23) with sum over the edges at i equal to p_i, and the number of pairings without internal pairs"""
    a, b, c, d = p
    for x in range(min(a, b)+1):
        for y in range(min(a-x, c)+1):
            z = a-x-y; s = (b-x)+(c-y)+(d-z)
            if z > d or s % 2: continue
            u, v, w = s//2-(d-z), s//2-(c-y), s//2-(b-x)
            if min(u, v, w) < 0: continue
            m = (x, y, z, u, v, w); yield m, fmpq(math.prod(map(math.factorial, p)), math.prod(map(math.factorial, m)))
@ functools.lru_cache(maxsize=None)
def Tr(js, n):
    """<tr D_{j1}...D_{jk}>/a, k=3,4, D_j=c_j(p p^T x^{j-2}-x^j Pi/(j-1)), p=u-x theta, u.u=0; p_a.p_b=u_a.u_b-x_ax_b, p_a.p_a=-x_a^2"""
    k = len(js); R = rjs(n); c0 = math.prod([R[j]*dd(n, j)/(fmpq(n)**(j//2)*math.factorial(j-2)) for j in js], start=fmpq(1)); out = {}
    for S in itertools.product((True, False), repeat=k):
        ch = [i for i in range(k) if S[i]]; c = math.prod([fmpq(-1, js[i]-1) for i in range(k) if not S[i]], start=fmpq(1)); pw = [js[i]-2 if S[i] else js[i] for i in range(k)]+[0]*(4-k)
        if not ch: terms = [(c*(n-1), pw, [])]
        elif len(ch) == 1: a = ch[0]; q_ = pw[:]; q_[a] += 2; terms = [(-c, q_, [])]
        else:
            cyc = [(ch[t], ch[(t+1) % len(ch)]) for t in range(len(ch))]; terms = []
            for E_ in itertools.product((0, 1), repeat=len(cyc)):
                q_ = pw[:]; ed = []; sg = 1
                for e, (a, b) in zip(E_, cyc):
                    if e: ed.append((min(a, b), max(a, b)))
                    else: q_[a] += 1; q_[b] += 1; sg = -sg
                terms.append((c*sg, q_, ed))
        for v, q_, ed in terms:
            base = [ed.count(p) for p in PAIRS]
            for m, cnt in pairings(q_): mm = tuple(x+y for x, y in zip(m, base)); out[mm] = out.get(mm, fmpq(0))+v*cnt/dd(n, sum(q_)//2)
    f = {}
    for m, v in out.items():
        if v != 0: f = lin((1, f), (v*c0, tri3(*js) if k == 3 else g4(js, m)))
    return f
def zc(j, n): return rjs(n)[j]*dd(n, j)/(math.factorial(j)*fmpq(n)**(j//2))
@ functools.lru_cache(maxsize=None)
def Z3(i, j, l, n):
    f = tri3(i, j, l)
    if not f: return {}
    m = ((i+j-l)//2, (i+l-j)//2, (j+l-i)//2); return lin((zc(i, n)*zc(j, n)*zc(l, n)*math.factorial(i)*math.factorial(j)*math.factorial(l)/fmpq(math.prod(map(math.factorial, m)))/dd(n, (i+j+l)//2), f))
@ functools.lru_cache(maxsize=None)
def Z4(js, n): return lin(*[(math.prod([zc(j, n) for j in js], start=fmpq(1))*cnt/dd(n, sum(js)//2), g4(js, m)) for m, cnt in pairings(js)])
# ---------------------------------------------------------------- numbers for (n,Q,P)
def psi_ud2(i):
    if i == 0: return arb(1)/2, arb(1)/6
    x = exp(i)-1; l = arb(i); return ((1+x)*l-x)/x**2, 2*((1+x)*l-x)/x**3-l/x**2          # u=psi(x), d=-psi'(x), psi(x)=((1+x)log(1+x)-x)/x^2
class Num:
    def __init__(s, n, Q, P, flow):
        s.n, s.Q, s.P = n, r(Q), r(P); N = arb(n); s.E = E = entry(n, s.P); sb = slices(n, s.P, E, flow); s.sb = sb; s.A = sb['A']; pos = bool(s.Q > 0); s.pos = pos; s.L = E['L']
        s.eh = dict(sb['e']); s.e = dict(sb['e']); s.T, s.om = tails(n, E); s.rw = {j: ratio_w(n, j) for j in (4, 6, 8, 10, 12, 14, 16)}; s.tail, s.tailh = {}, {}
        for k in (10, 12, 14):
            c = [hi((d*s.T[k]+(u-exp(i)*d)*s.om[k])/u**2) for i in range(34) for u, d in [psi_ud2(i)] if bool(u-exp(i)*d >= 0) and bool(d > 0)]; s.tailh[k] = mn(*c); s.tail[k] = mn(*c, s.T[k]/s.Q) if pos else s.tailh[k]
        if pos: s.e[4] = mn(s.e[4], sb['T4']**2/s.Q)
        s.w = {j: hi(s.e[j]*s.rw[j]) for j in s.e}; s.w[10] = mn(s.w[10], s.tail[10]); s.w[12] = mn(s.w[12], s.tail[12]); s.w[14] = s.tail[14]; s.e[10] = mn(s.e[10], s.w[10]/s.rw[10]); s.e[12] = mn(s.e[12], s.w[12]/s.rw[12])
        s.Z0 = hi(N**2/(2*(N+1))*kap_ratio2(n)); s.Z = hi(s.Z0*exp(3*s.P/(N-1))); s.smin = low(exp(-3*s.P/(N-1))); assert bool(N**2/(2*(N+1))*kap_ratio2(n) > arb(16)/9)
        s.eps = hi(r('.75')**(n-1)/s.L**n); s.op = {4: sb['op4'], 6: sb['op6'], 8: [hi((s.P*sb['e'][8]).sqrt())]*9}; s.q = sb['q']
        # 5.8 (n<=83)
        m1 = hi(r('.67')**(n-1)/s.L**n); assert bool(m1 < r('1e-6')); x = hi(r('6.6')*E['Vt']+2*s.eps); s.cb = hi((1+x*x/(4*(1+x)))*(1+r('1e-4'))); s.sq2 = hi(_sup(2, n, E['tm'])*E['Vt']+s.eps)
def _sup(j, n, tm):
    from slices2 import sup_ratio
    return sup_ratio(j, arb(5)/(n+4), n, tm)
CELLS1 = [75, 79, 82, 84, 86, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111.5, 113, 116, 120, 125, 131, 138, 146, 155, 165, 176, 188, 200, 214, 229, 245, 262, 280, 300, 320]
CELLS2 = sorted(CELLS1+[96.5, 97.5, 105.5, 106.5, 107.5, 108.5, 109.5])
def hull(f, l, h, k=4):
    v = None; st = (h-l)/k
    for i in range(k): x = f(cell(l+st*i, l+st*(i+1))); v = x if v is None else v.union(x)
    return v
class System:
    """coordinates with bounds and the list of blocks"""
    def __init__(s, d, fine=False, planes=None):
        s.d, s.n, s.bd, s.bl = d, d.n, {}, []; s.fine, s.planes = fine, planes; s.build()
    def limit(s, k):
        if k in s.bd: return s.bd[k]
        d = s.d; ej = lambda j: d.e[j] if j in d.e else hi(d.tail[14]/d.rw[j])
        if k[0] == 'e': b = ej(k[1])
        elif k[0] == 't': b = (d.P*ej(k[1])*ej(k[2])*ej(k[3])).sqrt()
        elif k[0] == 'g': b = d.P*(math.prod([ej(j) for j in k[1]], start=arb(1))).sqrt()
        else: raise KeyError(k)
        s.bd[k] = hi(b); return s.bd[k]
    def co(s, k, b): s.bd[k] = hi(b)
    def add(s, lab, M):
        for i, R in enumerate(M):
            for f in R:
                for k in f:
                    if k != 1: s.limit(k)
        s.bl.append((lab, M))
    def ge(s, lab, *tm): s.add(lab, [[lin(*tm)]])          # scalar row: sum of terms >=0
    def build(s):
        d, n = s.d, s.n; N = arb(n); ids = (4, 6, 8); pos = d.pos; one = {1: arb(1)}; z = {'zeta': arb(1)}; e = lambda j: {('e', j): fmpq(1)}; w = lambda j: {('e', j): d.rw[j]} if j <= 12 else {'w14': fmpq(1)}; s.w = w; EE = {(i, j): g4((i, i, j, j), (i, 0, 0, 0, 0, j)) for i in ids for j in ids}
        if pos: s.co('zeta', 1/d.Q); s.ge('zeta<', (1/d.Q, one), (-1, z)); s.ge('zeta>', (-1/d.P, one), (1, z))
        s.co('w14', d.w[14]); Fs = ['F%d' % c for c in range(5)]; s.Fs = Fs; H = {F: arb(1)/2 for F in Fs}
        for F in Fs: s.co(F, 2); s.ge(F, (1, {F: arb(1)}))
        s.ge('entropy', (2, one), (-2, H))
        for j in (4, 6, 8, 10, 12): s.limit(('e', j)); s.ge('e>=', (1, e(j))); s.ge('e<=', (d.e[j], one), (-1, e(j))); s.ge('e<=H', (d.eh[j], H), (-1, e(j)))
        s.ge('w14', (1, w(14)))
        for k in (10, 12, 14):
            S = [(-1, w(j)) for j in (10, 12, 14) if j >= k]; s.ge('T2', (d.tail[k], one), *S); s.ge('T2H', (d.tailh[k], H), *S)
            if pos: s.ge('T1', (d.T[k], z), *S)
        for m in range(2, 13, 2):
            for k in range(m//2+1):
                G = Gram(m, k)
                if not G or not G[0]: continue
                M = [list(R) for R in G[1]]
                if m == 2 and k == 0 and pos:
                    row = [lin((2, e(t[0]))) if t[0] == t[1] else {} for t in G[0]]
                    for x, R in enumerate(M): R.append(row[x])
                    M.append(row+[lin((N, z))])
                s.add('gram %d %d' % (m, k), M)
        if pos: s.add('gram 0', [[z]+[e(j) for j in ids]]+[[e(i)]+[EE[i, j] for j in ids] for i in ids])
        types = [(i, j, c) for i in ids for j in ids if i <= j for c in range(1, i+1) if not c == i == j]
        for i, j, c in types:
            X = g4((i, j, i, j), (c, i-c, 0, 0, j-c, c)); s.ge('flat', (d.op[i][c]**2, e(j)), (-1, X))
            if i != j: s.ge('flat', (d.op[j][c]**2, e(i)), (-1, X))
        for j in ids:
            t3 = tri3(4, j, j); s.ge('T4sq', (d.q-2, t3), (2*d.q, e(j)), (-1, g4((j, 4, 4, j), (2, 0, j-2, 2, 0, 2)))); s.ge('T4+', (d.q, e(j)), (-1, t3)); s.ge('T4-', (2, e(j)), (1, t3))
        for a, b in ((4, 4), (6, 6)): t3 = tri3(a, b, 6); c = N/(N+8); s.ge('T6+', (hi(d.A[4][3]+18*c), e(a)), (-1, t3)); s.ge('T6-', (hi(6+9*c*d.q), e(a)), (1, t3))
        s.slices0(ids, e); s.fisher(ids, e, EE)
        if pos: s.radial(e, w)
        for al in range(5):
            for f in s.traces(fmpq(al, 5)).values():
                for k in f: s.limit(k)
        s.support(w)
        s.co('y', 2); s.obj = {'y': arb(1)}; s.ge('y<=2', (2, one), (-1, s.obj))
    def slices0(s, ids, e):
        d, n = s.d, s.n; N = arb(n); L = d.L; Rm = d.E['Rm']; sb = d.sb; ball = hi((N/(N+2))**(N/2)); used = sb['used']
        qf = lambda j: arb(math.factorial(j-1))*fmpq(n+j-2, n+2*j-2)/math.prod([1+arb(2*t)/N for t in range(j-1)], start=arb(1))
        for k in range(7):
            odd = k % 2 == 1; ix = [i for i in ids if i-k >= (1 if odd else 2)]
            if not ix or 8-k < 2 or (not odd and k > 0 and 8-k < 3): continue
            of = sorted({used[i, i-k] for i in ix if i-k >= 3} | {math.ceil(float(L)*250*math.exp(2/n)) for i in ix if i-k == 2}); of = [of[0], of[len(of)//2], of[-1]] if len(of) > 2 else of
            for o in of:
                l = arb(fmpq(o, 250)); assert bool(l > L); eo = exp(N*(l/L).log())
                for K, th in [(sb['Ko'] if odd else sb['Ke'], None)]+([(sb['He'], r('.3')), (sb['He'], arb(1))] if odd else []):
                    W = weight(n, K, l, Rm, th is not None); be = 1-K*W.B/N; g = K/l**2; M = []
                    if th is not None: Dw = DW(n, W, d.E); bb = B1/sb['Ke']
                    for i in ix:
                        R = []
                        for j in ix:
                            u, v = i-k, j-k; t = [(g*(u*v), D1(i, j, k+1, n)), (-(g*(u*v)/N+be), D1(i, j, k, n))]
                            if not odd: t.append((be, Mean(i, j, k)))
                            if i == j: t.append((g*u*u*ball*2*N*eo/((N-1)*(N-3)*l)*qf(u)+r('1e-5'), e(i)))
                            if th is not None: t += [(bb*(1+th), Proj1(i, j, k, n)), (bb*(1+1/th)*Dw, D1(i, j, k, n))]
                            R.append(lin(*t))
                        M.append(R)
                    s.add('slice %d %d %s' % (k, o, th), M)
        for i in ids:
            for k in range(i-1): s.ge('A', (d.A[i][i-k], e(i)), (-1, D1(i, i, k, n)))
        for k in range(7):
            ix = [i for i in ids if i-k >= (1 if k % 2 else 2)]
            if ix: s.add('bessel %d' % k, [[lin((1, D1(i, j, k, n)), (-1, (Proj1(i, j, k, n) if 8-k >= 3 else {}) if k % 2 else Mean(i, j, k))) for j in ix] for i in ix])
    def fisher(s, ids, e, EE):
        d, n = s.d, s.n; N = arb(n); A2 = d.A[4][2]; flat = 2*N/(N+2)
        def pw(p, x, y):          # int_x^y t^{p-1}dt
            p = arb(p); f = lambda t: exp(p*arb(t).log())
            if x == 0: assert bool(p > 0); return f(y)/p
            return arb(y).log()-arb(x).log() if p == 0 else (f(y)-f(x))/p
        for c in range(5):
            x, y = fmpq(c, 5)**2, fmpq(c+1, 5)**2; be = lambda i: fmpq(i, 2) if c == 0 else fmpq(0) if y <= fmpq(17, 100) else 1-fmpq(i, 2)
            ch = hi(((flat+(A2-flat)*(exp(arb(rho(4, n))*arb(y).log()) if c < 4 else 1))/N).sqrt()); assert bool(ch < 1); ix = [(i, t) for i in ids for t in (0, 1)]; M = [[{} for _ in range(7)] for _ in range(7)]; M[0][0] = {'F%d' % c: arb(1)}
            for a, (i, t) in enumerate(ix):
                M[0][a+1] = M[a+1][0] = lin(((1+fmpq(i-2, n))*pw(rho(i, n)+be(i)+t, x, y), e(i)))
                for b, (j, t2) in enumerate(ix):
                    if b < a: M[a+1][b+1] = M[b+1][a+1]; continue
                    p = be(i)+be(j)+t+t2; T = [(pw(p+rho(m, n), x, y), f) for m, f in Dform(i, j, 1, n).items()]+[(-pw(p+rho(m, n), x, y)/(N*(1+ch)), f) for m, f in Dform(i, j, 0, n).items()]
                    T += [(-pw(p+rho(m, n)+rho(m2, n), x, y)/(1+ch), f) for m, m2, f in Proj(i, j, 1, n)]+[(-pw(p+rho(i, n)+rho(j, n), x, y)/N*(1-2/(1+ch)), EE[i, j])]; M[a+1][b+1] = lin(*T)
            s.add('fisher %d' % c, M)
    # ---- radial cells (10)
    def chord(s, f, f2, sign):
        """linear form >= (sign=1) or <= (sign=-1) int_{t>=.75} f dmu/a; f2 = second derivative"""
        o = {}
        for i, (l, h) in enumerate(s.cells):
            v = hull(f2, l, h); er = (mx(arb(0), -v) if sign > 0 else mx(arb(0), v))*(h-l)**2/8*sign; fl, fh = f(l), f(h); o['y%d' % i] = fl-fh; o['m%d' % i] = fh+er
        return o
    def radial(s, e, w):
        d, n, E = s.d, s.n, s.d.E; N = arb(n); L, tm = d.L, E['tm']; z = {'zeta': arb(1)}; one = {1: arb(1)}
        g = [fmpq(int(round(x*10)), 1000) for x in (CELLS2 if s.fine else CELLS1)]; g = [x for i, x in enumerate(g) if i == 0 or bool(arb(g[i-1]) < tm)]; assert bool(arb(g[-1]) >= tm) and bool(arb(g[-2]) < tm); s.g = g; s.cells = [(arb(a), arb(b)) for a, b in zip(g, g[1:])]; m = len(s.cells); cap = []
        for i, (l, h) in enumerate(s.cells):
            c = mn(arb(1), h**(n-1)/L**n); cap.append(c); s.co('m%d' % i, c/d.Q); s.co('y%d' % i, c/d.Q); s.ge('y', (1, {'y%d' % i: arb(1)})); s.ge('m-y', (1, {'m%d' % i: arb(1), 'y%d' % i: arb(-1)}))
            if bool(c < 1): s.ge('mcap', (c, z), (-1, {'m%d' % i: arb(1)}))
        S = {'m%d' % i: arb(1) for i in range(m)}; s.ge('mass<', (1, z), (-1, S)); s.ge('mass>', (-(1-d.eps), z), (1, S)); s.ge('sigma', (1/L, z), (-1, {'m%d' % i: (L/h)**(n-1) for i, (l, h) in enumerate(s.cells)}))
        c3 = (lambda t: t**3-t, lambda t: 6*t); s.ge('bal>', (1, s.chord(*c3, 1))); s.ge('bal<', (d.eps, z), (-1, s.chord(*c3, -1))); s.ge('V', (E['Vt'], z), (-1, s.chord(lambda t: t*(t*t-1)**2, lambda t: 20*t**3-12*t, -1)))
        s.co('dl', E['dp']/d.Q); s.ge('dl>', (1, {'dl': arb(1)})); s.ge('dl<', (E['dp'], z), (-1, {'dl': arb(1)})); k = hi(E['ka']*d.A[4][2]*E['b']**2); s.ge('dl<T', (k, s.chord(lambda t: (t**3-1)**2, lambda t: 30*t**4-12*t, 1)), (k*d.eps, z), (-1, {'dl': arb(1)}))
        D = lambda t: (N-1)*((t**3-t)/2-t.log())+(t**3-3*t+2)/2; Dp = lambda t: (N-1)*((3*t*t-1)/2-1/t)+(3*t*t-3)/2; ent = [(1, one), (1, {'dl': arb(1)})]
        for i, (l, h) in enumerate(s.cells):
            nm = 'D%d' % i; s.co(nm, mx(D(l), D(h))*cap[i]/d.Q); ent.append((-1, {nm: arb(1)}))
            for t in (g[i], (g[i]+g[i+1])/2, g[i+1]): t = arb(t); a, b = D(t), Dp(t); s.ge('Dtan', (1, {nm: arb(1), 'm%d' % i: -(a+b*(h-t)), 'y%d' % i: b*(h-l)}))
        s.ge('entropy2', *ent, *[(-arb(1)/2, {F: arb(1)}) for F in s.Fs])
        for k in (8, 10, 12, 14):
            for i in range(26):
                et = exp(i); fac = d.T[k]+et*d.om[k]
                if bool(fac > 40*d.T[k]): break
                s.ge('T3 %d %d' % (k, i), (fac, {'m%d' % c: 1/(1+et*L**n/h**(n-1)) for c, (l, h) in enumerate(s.cells)}), (fac*d.eps**2/et, z), *[(-1, w(j)) for j in (8, 10, 12, 14) if j >= k])
        low_ = lambda i, j, eta: lin((1/N**((i+j)//2), D1(i, j, 0, n)), *([(eta*arb(math.factorial(i))/dd(n, i), e(i))] if i == j and eta else []))
        f, p, p1 = _wj(4, arb(3)/(N+2), n); f2 = lambda t: f(t)*(p(t)**2+p1(t)); s.co('u4', 3*(d.A[4][4]*d.e[4]/d.Q).sqrt()/N**2); s.co('u6', 3*(d.A[6][6]*d.e[6]/d.Q).sqrt()/N**3); de = [hi(abs(hull(f2, l, h)))*(h-l)**2/8 for l, h in s.cells]
        for eta in (0, 1, 4):
            a11, a12, a22 = [], [], []
            for i, (l, h) in enumerate(s.cells):
                qh = 1/(1+eta*L**n/h**(n-1)); vl, vh = f(l)-1, f(h)-1; B = mx(abs(vl), abs(vh))+de[i]; t = mx(B, arb('0.05')); a11.append((qh*(1+de[i]/t), {'m%d' % i: arb(1)})); a12.append((qh, {'y%d' % i: vl-vh, 'm%d' % i: vh})); a22.append((qh, {'y%d' % i: vl*vl-vh*vh, 'm%d' % i: vh*vh+de[i]*t+2*B*de[i]}))
            x = (2*d.eps/(1+eta/d.eps), z); a11, a12, a22 = lin(*a11, x), lin(*a12), lin(*a22, x); c1, c2 = [lin((1/N**2, e(4))), lin((1/N**3, e(6)))], [{'u4': arb(1)}, {'u6': arb(1)}]
            s.add('radial %d' % eta, [[a11, a12]+c1, [a12, a22]+c2, [c1[0], c2[0], low_(4, 4, eta), low_(4, 6, eta)], [c1[1], c2[1], low_(6, 4, eta), low_(6, 6, eta)]])
        gg = lin((1, e(4)), (N**2, {'u4': arb(1)})); s.add('c4', [[lin((d.sb['c4']**2, z)), gg], [gg, e(4)]])
        if n > 83: return
        def sq(j):
            f, p, p1 = _wj(j, arb(5)/(n+4), n); f2 = lambda t: f(t)*(p(t)**2+p1(t)); o = [(d.eps, z)]
            for i, (l, h) in enumerate(s.cells): vl, vh = f(l)-1, f(h)-1; dl = hi(abs(hull(f2, l, h)))*(h-l)**2/8; B = mx(abs(vl), abs(vh))+dl; o.append((1, {'y%d' % i: vl*vl-vh*vh, 'm%d' % i: vh*vh+2*B*dl}))
            return lin(*o)
        b4 = N*(N+1)/((N+2)*(N+3)); k4 = hi(b4*d.cb*(K4(n)*N).sqrt()); A2, A3 = d.A[4][2], d.A[4][3]; Lm = lin((hi(A2/r('.999')**2), sq(2))); ep = hi((A2*d.sq2).sqrt()/r('.999')); C3 = hi(6+4*ep+ep*ep); X, Y = {'x4': arb(1)}, {'x6': arb(1)}; st = {'st': arb(1)}
        s.co('x4', 3*(d.A[4][4]*d.e[4]/d.Q).sqrt()/N**2); s.co('x6', 3*(d.A[6][6]*d.e[6]/d.Q).sqrt()/N**3); s.add('radialU4', [[sq(4), X, Y], [X, low_(4, 4, 0), low_(4, 6, 0)], [Y, low_(6, 4, 0), low_(6, 6, 0)]])
        s.co('st', 3*b4*d.cb*d.q*ep**2/d.Q); s.ge('st<', (3*b4*d.cb*d.q, Lm), (-1, st)); s.ge('st>', (6*b4*d.cb, Lm), (1, st)); gg = lin((1, e(4)), (N**2, X), (-1, st)); G = lin((1, g4((4,)*4, (3, 1, 0, 0, 1, 3))), (-1/N, g4((4,)*4, (4, 0, 0, 0, 0, 4))))
        for th in (12, 40, 130): s.add('c4b %d' % th, [[lin((k4**2, z)), gg], [gg, lin((1, e(4)), (2*th+C3*A3, Lm), (arb(2)/th, G))]])
    # ---- support excess (11)
    def support(s, w):
        d, n = s.d, s.n; N = arb(n); J = (4, 6, 8, 10, 12, 14); la = lambda j: el(n, j)/n; s.G, s.V = lin(*[(1/la(j), w(j)) for j in J]), lin(*[(1/la(j)**2, w(j)) for j in J]); S0 = lin(*[((1-1/el(n, j))**2 if j < 14 else fmpq(1), w(j)) for j in J]); wm = d.w; s.d.la = la
        Wm = hi(wm[4]+wm[6]+wm[8]+d.tail[10]); Gm = hi(wm[4]/la(4)+wm[6]/la(6)+wm[8]/la(8)+d.tail[10]/la(10)); s.Vm = hi(wm[4]/la(4)**2+wm[6]/la(6)**2+wm[8]/la(8)**2+d.tail[10]/la(10)**2); Z = d.Z
        s0m = hi((Z-1)*Gm); t0m = hi(Gm+(N*Wm*s0m).sqrt()); s.co('t0', t0m); s.co('s0', s0m); s.co('tv', t0m); t0, s0, tv = {'t0': arb(1)}, {'s0': arb(1)}, {'tv': arb(1)}; s.ge('t0', (1, t0)); s.ge('tv', (1, tv)); s.ge('tv-', (1, tv), (-1, t0), (1, s.G)); X = lin((N, S0))
        s.add('support', [[s0, t0, tv], [t0, {1: N/d.Q}, {}], [tv, {}, X]] if d.pos else [[s0, tv], [tv, X]])
        for i in range(25):
            u = arb(fmpq(i, 50)); q_ = Z-(1+u)**2
            if not bool(q_ > r('.05')): break
            b, b1 = u/q_, 1/q_+2*u*(1+u)/q_**2; s.ge('gap', (1, s.G), (-(b-b1*u), t0), (-b1, s0))
        if d.pos and n < 76: s.gapz()
    def gapz(s):
        """11.3; the planes (A,B,C) are data (found by linear programming); (11.2) is proved here by plane_true"""
        d, n = s.d, s.n; N = arb(n); s.used_planes = {}
        for lq, ep in ((90, 3), (92, 3), (93, 4), (94, 4), (95, 5), (96, 5)):
            lq = fmpq(lq, 100); assert lq in s.g; l3 = arb(lq)**3; ep = arb(fmpq(ep, 100)); S1 = low(l3-ep/2)
            if not bool(S1 > d.smin+r('.02')): continue
            Z1 = hi(d.Z0/S1)
            if not bool(Z1+r('.05') < d.Z): continue
            sg = hi((d.Z-Z1)*(1+d.A[4][2])/(2*ep)/(S1-d.smin)); R = [(d.eps*l3**2, {'zeta': arb(1)})]
            for i, (x, y) in enumerate(zip(s.g, s.g[1:])):
                if y > lq: break
                gx, gy = l3-arb(x)**3, l3-arb(y)**3 if y < lq else arb(0); er = 12*arb(y)*gx*arb(y-x)**2/8; R.append((1, {'y%d' % i: gx*gx-gy*gy, 'm%d' % i: gy*gy+er}))
            for i in range(11):
                pl = s.planes.get('%s|%d' % (lq, i)) if s.planes else None
                if pl is None: continue
                A, B, C = [arb(v) for v in pl]; assert plane_true(Z1, d.Z, A, B, C), 'plane'; s.ge('gapZ %s %d' % (lq, i), (1, s.G), (-A, {'t0': arb(1)}), (-B, {'s0': arb(1)}), *[(hi(C*N*sg)*c, f) for c, f in R])
    # ---- rows for p/a (12)
    def traces(s, al):
        if not hasattr(s, '_t'): s._t = {}
        if al not in s._t:
            n, w = s.n, s.w; mu = lambda j: 1-(n-2)/el(n, j); c = {4: fmpq(1), 6: al}; I = (4, 6) if al != 0 else (4,)
            Q3 = [(c[i]*c[j]*c[k], Tr((i, j, k), n)) for i in I for j in I for k in I]; Q2R = [(c[i]*c[j]*((1-al) if k == 6 else 1), Tr((i, j, k), n)) for i in I for j in I for k in (6, 8, 10, 12) if k <= i+j]; Q4 = [(math.prod([c[i] for i in t], start=fmpq(1)), Tr(t, n)) for t in itertools.product(I, repeat=4)]
            s._t[al] = dict(X=lin((mu(4), w(4)), (al**2*mu(6), w(6))), Y=lin(((1-al)**2*mu(6), w(6)), *[(mu(j), w(j)) for j in (8, 10, 12)], (1, w(14))), B=lin((2*al*(1-al)*mu(6), w(6))), C=lin(*Q4), F=lin(*Q3), J=lin(*Q2R))
        return s._t[al]
    def row(s, eta, al, co):
        """(12.1) with B<=<tr(XQ'^2+YR'^2+2BQ'R'+CQ'^4+FQ'^3+JQ'^2R')>/a"""
        n, d = s.n, s.d; N = arb(n); eta = arb(eta); U = -(1-eta).log()-eta; p0 = fmpq(40, 10)
        while not (bool(p0*U > 1+eta**2/(1-eta)) and bool((p0-2)*U >= eta**2)): p0 += fmpq(1, 10)
        Bs = low(1-arb(p0)*(d.P*s.Vm).sqrt()/(2*N)); assert bool(Bs > 0); xi = 1-eta; cs = low(r('.8')*xi**2/(2*(1+xi*(d.Z.sqrt()-r('.5'))))); T = s.traces(al)
        s.ge('row', *[(arb(c)/Bs, T[k]) for k, c in zip('XYBCFJ', co)], (1/N/Bs+0, s.G), ((p0+2)/N/Bs, s.V), (xi/Bs, {'t0': arb(1)}), (-cs/Bs, {'s0': arb(1)}), ((arb(p0)/(N*Bs))**2+4/N, s.V), (-1, s.obj))
    # ---- transport rows (3.5), (3.7)
    def slice_rows(s, y1, y2, dp, g2):
        n, d = s.n, s.d; N = arb(n); y1 = arb(y1); cst = low(exp(((y1-1)*(d.P if bool(y1 < 1) else d.Q)-dp)/N)); s.co('dd', 2); y, dd_, one = s.obj, {'dd': arb(1)}, {1: arb(1)}; s.ge('dd<=y', (1, y), (-1, dd_)); s.ge('y>=y1', (1, y), (-y1, one)); s.ge('y<=y2', (-1, y), (arb(y2), one))
        def J(R):
            o = []
            for i, (l, h) in enumerate(s.cells):
                if not bool(l < R): continue
                fl, fh = l-l**3/R**2, h-h**3/R**2
                if bool(fh < 0) and bool(fl+fh < 0): continue
                o += [(fl-fh, {'y%d' % i: arb(1)}), (fh, {'m%d' % i: arb(1)})]
            return lin(*o)
        for t in (750, 840, 900, 930, 950, 960, 970, 975, 980, 985, 990, 993, 996): t = arb(fmpq(t, 1000)); s.ge('gain', (1, y), (-1, dd_), (-N/2, J(t*cst)), ((8+1/(1-t*t))/(2*N), s.V))
        if g2:
            Vb = d.P*s.Vm/N**2
            for t in (990, 995, 1000, 1004, 1008, 1012):
                t = arb(fmpq(t, 1000)); j = J(t*cst); e = 1-t*t
                for v in (20, 30, 42): k = arb(round(math.sqrt(float(4*d.P*fmpq(v, 1000)/N**2+e*e)), 5)); s.ge('gain2', (1, y), (-1, dd_), (-N/2, j), ((4+32*abs(k-e)+256*Vb)/(8*k*N), s.V), (N*(k-e)**2/(8*k), {'zeta': arb(1)}))
    def drop(s, k): del s.bl[k:]; s.bd.pop('dd', None); s.bd.pop('up', None)
    # ---- one-sided estimate (13)
    def onesided(s, lam, us, rows):
        n, d = s.n, s.d; N = arb(n); k = r('.038')*d.P; Om = k.sqrt()/N; lam = arb(q(repr(lam))) if not isinstance(lam, str) else r(lam); la = d.la; assert bool(s.Vm+k*lam**2/d.Q < 10); s.co('up', 10); up_ = {'up': arb(1)}; z = {'zeta': arb(1)}; s.ge('up', (1, up_)); m0 = 1-lam*Om; ob = lin((1, s.V), (k*lam**2, z), (-1, up_)); s.ge('y>=u*', (1, s.obj), (-arb(us), {1: arb(1)}))
        for h, tau, al in rows:
            assert tau >= 0; al = q(al); c = {4: fmpq(1), 6: al}; I = (4, 6) if al != 0 else (4,); h, tau = arb(h), arb(tau); v = lambda j: lin((1/la(j)**2, s.w(j)))
            # (.038P/a)<Y'Z'>, <Z'^2>, <Y'Z'^2>, <Z'^3>, <Z'^4>, Y'=(z-1)/Om, Z'=(z_4+al z_6)/Om, .038P=n^2Om^2
            YZ = lin((1, v(4)), (al, v(6))); ZZ = lin((1, v(4)), (al**2, v(6))); YZZ = lin(*[(N**2/Om*c[i]*c[j], Z3(l, i, j, n)) for i in I for j in I for l in (4, 6, 8, 10, 12) if l <= i+j]); ZZZ = lin(*[(N**2/Om*c[i]*c[j]*c[l], Z3(i, j, l, n)) for i in I for j in I for l in I]); ZQ = lin(*[(N**2/Om**2*math.prod([c[i] for i in t], start=fmpq(1)), Z4(t, n)) for t in itertools.product(I, repeat=4)])
            s.ge('one', (1, up_), (-tau*4*h, YZ), (-tau*2, YZZ), (-tau*2*lam*h*h*k, z), (-tau*2*lam, ZZ), (tau**2*h**4*k, z), (tau**2*6*h*h, ZZ), (tau**2*4*h, ZZZ), (tau**2, ZQ))
        return m0, ob
    def suffix(s, radii, bounds):
        for t, b in zip(radii, bounds):
            js = [j for j, x in enumerate(s.g[:-1]) if x >= t]
            if bool(b < 1) and js: s.ge('suffix', (b, {'zeta': arb(1)}), (-1, {'m%d' % j: arb(1) for j in js}))
def plane_true(Z1, Zm, A, B, C):
    """A F+B F^2-C(Z-Z1)<=F^2/(Z-(1+F)^2) for Z1<=Z<=Zm, 0<=F<Z^{1/2}-1.  Own proof: on a cell [x,y] of F the function of Z is convex, so its minimum over Z is bounded below by a tangent at a rational point Z0 near the minimum:
    F^2/(Z-q)>=F^2(2/(Z0-q)-(Z-q)/(Z0-q)^2), linear in Z: ends Z1, Zm.  For the cell at F=0 the inequality is divided by F."""
    if not (bool(A <= 0) and bool(B >= 0) and bool(C >= 0)): return False
    q_ = lambda F: (1+F)**2; sC = float(C)**.5; z1, zm = float(Z1), float(Zm); top = zm**.5-1; st = [(top*i/64, top*(i+1)/64) for i in range(64)]
    while st:
        x, y = st.pop(); F = cell(arb(x), arb(y)); xm = (x+y)/2; ok = True
        if x == 0 and y < .02:      # F small: A<=0 and B F^2<=F^2/(Z-q) if B(Zm-1)<=1; otherwise F^2/(Z-q)+C(Z-Z1)-BF^2-AF>=F(-A-BF)>=0
            if bool(B*(Zm-1) <= 1) or bool(-A-B*F >= 0): continue
        Z0 = max(min(max((1+xm)**2+xm/sC, z1), zm), (1+y)**2+.02)          # any Z0>q(F) is allowed
        Z0 = arb(Z0); p = Z0-q_(F)
        def g(Z): return F*(F*(2/p-(Z-q_(F))/p**2)-A-B*F)+C*(Z-Z1)
        if bool(p > 0) and bool(g(Z1) >= 0) and bool(g(Zm) >= 0): continue
        if y-x < 1e-7: return False
        st += [(x, xm), (xm, y)]
    return True
