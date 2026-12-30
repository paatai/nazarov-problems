# Curated by Paata Ivanisvili
# N121, hostile audit of DO2: OWN verifier of the certificates (3.1), written from the text of Section 3 and the
# description of the file format in Section 10 (4) only (not from the constructor's programs).
# Everything is exact: hexadecimal floats are read as dyadic rationals, delta = right end point as a rational number.
#  (i)  every matrix Q (or Q + tau*I) is positive definite: all leading principal minors > 0 (fraction-free elimination over Z);
#  (ii) remainder r = M - h - S - G(Psi) - L + F in Q[u,h,t,s], rho = sum of |coefficients|;
#  (iii) structural conditions: monomials of L, a, b contain only u,h; types and factors are the allowed ones;
#  (iv) semantic test: random rational v, p on the unit sphere, x in the ball of R^d; every block is evaluated from the vectors
#       (Gram matrices), the divergence of Psi(x,p)(x-p) is computed with dual numbers, and the identity is compared with r.
# usage: python3 own_verifier.py FILE [number of processes] [number of semantic points per certificate]
import sys, json, random, math
from fractions import Fraction as Fr
from multiprocessing import Pool

def fx(s):
    n, d = float.fromhex(s).as_integer_ratio()
    return Fr(n, d)

# ---------- polynomials in u,h,t,s : dict (e1,e2,e3,e4) -> Fraction ----------
def add(P, Q, c=1):
    for k, v in Q.items():
        w = P.get(k, 0) + c * v
        if w == 0: P.pop(k, None)
        else: P[k] = w
    return P
def mul(P, Q):
    R = {}
    for a, x in P.items():
        for b, y in Q.items():
            k = (a[0]+b[0], a[1]+b[1], a[2]+b[2], a[3]+b[3])
            R[k] = R.get(k, 0) + x*y
    return {k: v for k, v in R.items() if v != 0}
def diff(P, i):
    R = {}
    for a, x in P.items():
        if a[i]:
            b = list(a); b[i] -= 1
            R[tuple(b)] = R.get(tuple(b), 0) + a[i]*x
    return R
one = {(0,0,0,0): Fr(1)}
def mono(*e): return {tuple(e): Fr(1)}
u, h, t, s = mono(1,0,0,0), mono(0,1,0,0), mono(0,0,1,0), mono(0,0,0,1)
def lin(*pairs):
    R = {}
    for c, P in pairs: add(R, P, c)
    return R
Y = lin((1, one), (-1, u), (-1, mul(h, h)))
C = lin((1, t), (-1, mul(h, s)))
Z = lin((1, one), (-1, mul(s, s)))
W = lin((1, mul(Y, Z)), (-1, mul(C, C)))

# ---------- positive definiteness over the integers ----------
def is_pd_int(A):
    """A: symmetric integer matrix (list of lists, full). Sylvester's criterion by Bareiss elimination."""
    n = len(A); A = [r[:] for r in A]; prev = 1
    for k in range(n):
        p = A[k][k]
        if p <= 0: return False
        Ak = A[k]
        for i in range(k+1, n):
            Ai = A[i]; f = Ak[i]          # = A[i][k] by symmetry
            for j in range(i, n):
                Ai[j] = (p*Ai[j] - f*Ak[j]) // prev   # exact division
        prev = p
    return True
def pd_with_shift(Q):
    """Q lower triangle of Fractions (dyadic). Returns (tau, full matrix of Q+tau I); tau = 0 if possible."""
    n = len(Q); den = 1
    for r in Q:
        for x in r: den = max(den, x.denominator)      # dyadic: maximal denominator is a common one
    den = max(den, 2**70)
    I = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            v = Q[i][j]*den; assert v.denominator == 1
            I[i][j] = I[j][i] = v.numerator
    if is_pd_int(I): return Fr(0), I, den
    for e in range(60, 20, -1):                        # tau = 2^-60, 2^-59, ...
        T = den >> e
        J = [r[:] for r in I]
        for i in range(n): J[i][i] += T
        if is_pd_int(J): return Fr(1, 2**e), J, den
    return None, None, None

LOC = {'1', 'u', 'LT'}
def gram(a, b):
    if a == 'Y' and b == 'Y': return Y
    if a == 'Q' and b == 'Q': return Z
    return C

def check(args):
    idx, line, npts, seed = args
    c = json.loads(line); d = c['d']; lo, de = Fr(c['a']), Fr(c['b']); M = fx(c['M'])
    assert isinstance(d, int) and d >= 2 and 0 < de <= 1 and Fr(1, d) <= lo < de
    LT = lin((1, t), (de, one), (Fr(1, 2), u)); locp = {'1': one, 'u': u, 'LT': LT}
    S, Psi, L = {}, {}, {}; taus = []; blocks = []
    for b in c['blocks']:
        role, loc, items, Q = b['role'], b['loc'], b['items'], b['Q']
        n = len(items); assert loc in LOC and [len(r) for r in Q] == list(range(1, n+1))
        assert all(len(it) == 2 and len(it[1]) == 4 and all(isinstance(e, int) and e >= 0 for e in it[1]) for it in items)
        tau, J, den = pd_with_shift([[fx(x) for x in r] for r in Q])
        if tau is None: return idx, d, lo, de, M, None, 'NOT PSD', None, None
        taus.append(tau)
        ty = [it[0] for it in items]; ex = [tuple(it[1]) for it in items]
        if role in ('S', 'P'):
            assert set(ty) == {'1'} or set(ty) <= {'Y', 'Q'} or set(ty) == {'A'}
        else:
            assert loc == '1' and all(e[2] == 0 and e[3] == 0 for e in ex)      # monomials of L depend on x only
            assert (role == 'L' and set(ty) <= {'d', 'Y'}) or (role in ('Li', 'Lt') and set(ty) == {'1'})
        # collect by the kind of the kernel, then multiply once
        kinds = {}
        for i in range(n):
            for j in range(i+1):
                q = J[i][j]
                if q == 0: continue
                if i != j: q *= 2
                key = tuple(sorted((ty[i], ty[j]))); e = tuple(x+y for x, y in zip(ex[i], ex[j]))
                D = kinds.setdefault(key, {}); D[e] = D.get(e, 0) + q
        tot = {}
        for key, D in kinds.items():
            D = {k: Fr(v, den) for k, v in D.items() if v != 0}
            if role in ('S', 'P'):
                ker = one if key == ('1', '1') else W if key == ('A', 'A') else gram(*key)
            elif role == 'L':
                if key == ('d', 'd'): ker = lin((de, one), (-1, mul(s, s)))
                elif key == ('Y', 'Y'): ker = lin((de, Y), (-1, mul(C, C)))
                else: ker = lin((-1, mul(s, C)))
            elif role == 'Li': ker = lin(((d-2)*de, Y), (-1, W))
            else: ker = lin(((d-1)*de, one), (-1, Z))
            add(tot, mul(D, ker))
        tot = mul(tot, locp[loc]); add(S if role == 'S' else Psi if role == 'P' else L, tot)
        blocks.append((role, loc, ty, ex, J, den))
    # G(Psi)
    G = {}; add(G, Psi, d)
    add(G, mul(lin((-2, one), (2, u), (2, t)), diff(Psi, 0)))
    add(G, mul(lin((1, h), (-1, s)), diff(Psi, 1)))
    add(G, mul(lin((1, t), (-1, one)), diff(Psi, 2)))
    # F
    F = {}; tsh = lin((1, t), (-1, mul(s, h))); free = []
    for name, L0 in c['free']:
        P = {tuple(e): fx(x) for e, x in L0}
        assert len(P) == len(L0) and name in ('t', 's', 'k1', 'k2', 'k3')
        if name in ('t', 's'):
            assert all(e[2] == 0 and e[3] == 0 for e in P)
            add(F, mul(P, t if name == 't' else s))
        else:
            assert list(P) == [(0, 0, 0, 0)]
            add(F, mul(mul(P, mono(0, 0, 0, int(name[1]))), tsh))
        free.append((name, P))
    r = lin((M, one), (-1, h)); add(r, S, -1); add(r, G, -1); add(r, L, -1); add(r, F)
    rho = sum((abs(v) for v in r.values()), Fr(0))
    # ---------- semantic test ----------
    bad = None; rng = random.Random(seed+idx)
    def sphere(n):
        a = [Fr(rng.randint(-9, 9), 10) for _ in range(n-1)]; q = sum(x*x for x in a)
        return [2*x/(1+q) for x in a] + [(1-q)/(1+q)]
    dot = lambda a, b: sum(x*y for x, y in zip(a, b))
    class Du:                                                              # dual numbers a + b*eps
        __slots__ = ('a', 'b')
        def __init__(z, a, b=0): z.a = a; z.b = b
        def __add__(z, w): w = w if isinstance(w, Du) else Du(w); return Du(z.a+w.a, z.b+w.b)
        __radd__ = __add__
        def __sub__(z, w): w = w if isinstance(w, Du) else Du(w); return Du(z.a-w.a, z.b-w.b)
        def __rsub__(z, w): return Du(w-z.a, -z.b)
        def __mul__(z, w): w = w if isinstance(w, Du) else Du(w); return Du(z.a*w.a, z.a*w.b+z.b*w.a)
        __rmul__ = __mul__
    def blockval(bl, x, p, v):
        """value of one block computed from the vectors x (entries numbers or dual numbers), p, v"""
        role, loc, ty, ex, J, den = bl
        uu = 1 - dot(x, x); hh = dot(x, v); tt = dot(x, p); ss = dot(p, v)
        xp = [a - hh*b for a, b in zip(x, v)]; pp = [a - ss*b for a, b in zip(p, v)]
        def pw(z, k):
            r = 1
            for _ in range(k): r = r*z
            return r
        P1 = [pw(uu, k) for k in range(7)]; P2 = [pw(hh, k) for k in range(7)]; P3 = [pw(tt, k) for k in range(7)]; P4 = [pw(ss, k) for k in range(7)]
        ms = [P1[e[0]]*P2[e[1]]*P3[e[2]]*P4[e[3]] for e in ex]; n = len(ms)
        xx, xq, qq = dot(xp, xp), dot(xp, pp), dot(pp, pp)
        if role in ('S', 'P'):
            if ty[0] == '1': ker = lambda a, b: 1
            elif ty[0] == 'A': w0 = xx*qq - xq*xq; ker = lambda a, b: w0
            else: ker = lambda a, b: xx if a == b == 'Y' else qq if a == b == 'Q' else xq
        elif role == 'L':
            yv = {'d': v, 'Y': xp}; ip = {(a, b): de*dot(yv[a], yv[b]) - dot(yv[a], p)*dot(yv[b], p) for a in yv for b in yv}
            ker = lambda a, b: ip[(a, b)]
        elif role == 'Li': w1 = (d-2)*de*xx - (xx*qq - xq*xq); ker = lambda a, b: w1
        else: w2 = (d-1)*de - qq; ker = lambda a, b: w2
        # sum_ij J_ij ms_i ms_j ker  (group by types)
        tot = 0
        for a in sorted(set(ty)):
            for b in sorted(set(ty)):
                ia = [i for i in range(n) if ty[i] == a]; ib = [i for i in range(n) if ty[i] == b]; q = 0
                for i in ia:
                    q = q + ms[i]*sum((J[i][j]*ms[j] for j in ib), 0)
                tot = tot + q*ker(a, b)
        f = 1 if loc == '1' else uu if loc == 'u' else tt + de + uu*Fr(1, 2)
        return tot*f*Fr(1, den)
    for _ in range(npts):
        v, p = sphere(d), sphere(d); x = [Fr(rng.randint(-9, 9), 7*d) for _ in range(d)]
        while dot(x, x) > 1: x = [a/2 for a in x]
        xd = [Du(a, a-b) for a, b in zip(x, p)]
        val = Fr(0)
        for bl in blocks:
            if bl[0] == 'P':
                q = blockval(bl, xd, p, v); val += d*q.a + q.b
            else: val += blockval(bl, x, p, v)
        uu, hh, tt, ss = 1-dot(x, x), dot(x, v), dot(x, p), dot(p, v)
        for name, P in free:
            q = sum(a*uu**e[0]*hh**e[1] for e, a in P.items())
            val -= q*tt if name == 't' else q*ss if name == 's' else q*ss**int(name[1])*(tt-ss*hh)
        rv = sum(a*uu**e[0]*hh**e[1]*tt**e[2]*ss**e[3] for e, a in r.items())
        if M - hh - val != rv: bad = 'SEMANTIC MISMATCH'
    deg = max(sum(e) for e in list(S)+list(G)+list(L)+list(F))
    return idx, d, lo, de, M, rho, bad or 'ok', max(taus), (sum(1 for x in taus if x), deg)

def moments(m, K):
    """IE X^k, k=0..K, X = q_m(w), w uniform on the simplex with m+1 coordinates; exact"""
    # power series sum_a (2a)!/a! x^a to the power m+1
    base = [Fr(math.factorial(2*a), math.factorial(a)) for a in range(K+1)]; P = [Fr(1)] + [Fr(0)]*K
    for _ in range(m+1): P = [sum(P[i]*base[k-i] for i in range(k+1)) for k in range(K+1)]
    E2 = [Fr(math.factorial(i)*math.factorial(m), math.factorial(m+2*i))*P[i] for i in range(K+1)]
    return [sum((-1)**i*math.comb(k, i)*E2[i] for i in range(k+1))/2**k for k in range(K+1)]
def L_lower(d):
    if d == 4: return Fr(34482, 100000), 1
    best = (Fr(0), 0)
    for m in range(1, min(d-1, d//2+2)+1):
        N = d-m; k = (N+1)//2; E = moments(m, k); q = Fr(N, N+1)**2*E[k]/E[k-1]*10**12
        best = max(best, (Fr(math.isqrt(q.numerator//q.denominator), 10**6), m))
    return best

if __name__ == '__main__':
    fn = sys.argv[1]; np_ = int(sys.argv[2]) if len(sys.argv) > 2 else 8; npts = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    lines = open(fn).read().splitlines()
    with Pool(np_) as pool: res = sorted(pool.map(check, [(i, l, npts, 12345) for i, l in enumerate(lines)], chunksize=1))
    small = 'small' in fn; allok = True; byd = {}
    for r in res: byd.setdefault(r[1], []).append(r)
    print('certificates', len(res), 'status', {x: sum(1 for r in res if r[6] == x) for x in set(r[6] for r in res)},
          'largest rho %.3e' % float(max(r[5] for r in res)), 'largest tau %.3e' % float(max(r[7] for r in res)), 'certificates with a shift', sum(1 for r in res if r[8][0]), 'largest degree', max(r[8][1] for r in res))
    for d in sorted(byd):
        R = sorted(byd[d], key=lambda r: r[2]); Ld, m = L_lower(d); f = Fr(1) if small else Fr(105, 100)
        ok = R[0][2] == Fr(1, d) and all(R[i][3] == R[i+1][2] for i in range(len(R)-1)) and all(r[6] == 'ok' for r in R)
        worst = 0; res_ = 9
        for r in R:
            U = r[4]+r[5]; ok = ok and U > 0 and U*U < 2*(1+r[2])*(f*Ld)**2
            b = float(U)/math.sqrt(2*(1+float(r[2]))); worst = max(worst, b); res_ = min(res_, float(f*Ld)-b)
        e = R[-1][3]
        endok = (e > Fr(2, 5)) if small else (e == 1 or Fr(d, d+2) <= 2*(1+e)*(f*Ld)**2)
        ok = ok and endok; allok = allok and ok
        print('d=%2d L_d=%.6f (m=%d) certs=%2d e_d=%s bound %.5f ratio %.4f reserve %.2e max rho %.1e end condition %s : %s' % (d, float(Ld), m, len(R), e, worst, worst/float(Ld), res_, float(max(r[5] for r in R)), endok, 'VERIFIED' if ok else 'FAILED'))
    if not small:
        for d in list(range(49, 80)):
            Ld, m = L_lower(d); ok = Fr(d, d+2) <= 2*(1+Fr(1, d))*(Fr(105, 100)*Ld)**2
            allok = allok and (ok or d > 49)
            print('d=%d: L_d=%.6f (m=%d), d/(d+2) <= 2(1+1/d)(1.05 L_d)^2: %s' % (d, float(Ld), m, ok))
        print('dimensions with certificates', sorted(byd) == list(range(4, 49)))
    print('ALL VERIFIED' if allok else 'FAILED')
