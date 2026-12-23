# Curated by Paata Ivanisvili
# Independent verification of the conditions (S), (P), (P') for the certificates of code_A2 (own derivation, own arithmetic).
#   usage: python3 verify_certs.py ../code_A2/certs_n6.txt [part parts]  > verify_certs_n6.txt
# Arithmetic: exact rational numbers and Arb ball arithmetic (no use of the floating-point rounding mode).
# Differences to verify.cpp:
#  (S) for even n: after multiplication of row and column 0 by P(l) = (l+1)(l+3)...(l+n-3) the leading minors are polynomials in l with
#      rational coefficients; for l >= L0 positivity is read off from the coefficients in l-L0, for l < L0 the exact values are computed.
#      For odd n: ball arithmetic for l <= L and a box argument for l > L.
#  (P) variables rho, x = 1-D, c;  b = c x/rho;  theta = 2 b vt with a number vt >= 0 on each box.  Then
#         V2 = Phi - theta D  is a polynomial in (x,c) of degree (2,2) with coefficients that are Laurent polynomials in rho,
#         V1 = V2 + A^2 (K_y + (vt-kappa)^2/Z),  kappa = tau.gdot  (this correction does not depend on x and c).
#      Upper bound on a box: Bernstein coefficients in (x,c), Taylor expansion of order K in rho with a rigorous remainder.
#  (P') exact division of Phi|_{D=0} by (rho-1)^2, (rho-1)(c-1), (c-1)^2 instead of an interval Hessian.
import sys, math, time
from fractions import Fraction
from flint import arb, fmpq, fmpq_poly, arb_mat, ctx
ctx.prec = 113
K = 5

def q(x):
    f = Fraction(x); return fmpq(f.numerator, f.denominator)

class Cert: pass
def read(fn):
    tok = []
    for line in open(fn):
        if not line.startswith('#'): tok += line.split()
    pos = 0; out = []
    def f(m):
        nonlocal pos
        r = [q(float(t)) for t in tok[pos:pos+m]]; assert len(r) == m; pos += m; return r
    while pos < len(tok):
        C = Cert(); C.n, C.k, C.near, C.nom, C.nt = map(int, tok[pos:pos+5]); pos += 5; k = C.k
        C.fl = [float(t) for t in tok[pos:pos+4]]; C.c1, C.c2, C.r, C.R = f(4)
        C.a = list(map(int, tok[pos:pos+k])); pos += k
        T0, T1 = f(k*k), f(k*k); C.T0 = [T0[i*k:i*k+k] for i in range(k)]; C.T1 = [T1[i*k:i*k+k] for i in range(k)]
        C.sig, C.tau = f(k), f(k); C.eta, ze, C.m1, C.m2, C.m1p, C.m2p = f(6); C.Z = -ze
        w = f(3*C.nom); C.om = [w[3*j:3*j+3] for j in range(C.nom)]
        w = f(2*C.nt); C.hat = [w[2*j:2*j+2] for j in range(C.nt)]
        assert C.a[0] == C.n-1 and C.a[1] == C.n+2 and C.Z > 0 and 0 < C.r < C.R and 1 <= C.c1 < C.c2
        assert all(o[2] >= 0 for o in C.om) and all(h[1] >= 0 for h in C.hat) and all(C.hat[j][0] < C.hat[j+1][0] for j in range(C.nt-1))
        assert all(C.T0[i][j] == C.T0[j][i] and C.T1[i][j] == C.T1[j][i] for i in range(k) for j in range(k))
        if C.near: assert C.c1 == 1 and C.m1 == 0 and C.m2 == 0 and all(o[1] == 0 for o in C.om) and all(x == 0 for r in C.T1 for x in r)
        out.append(C)
    return out

# ---------------------------------------------------------------- (S)
def pdet(M):
    if len(M) == 1: return M[0][0]
    s = 0
    for j in range(len(M)):
        t = M[0][j]*pdet([r[:j]+r[j+1:] for r in M[1:]]); s = s+t if j % 2 == 0 else s-t
    return s
def minors(M, order):
    return [pdet([[M[i][j] for j in order[:m]] for i in order[:m]]) for m in range(1, len(order)+1)]
def ldl(M):
    M = [r[:] for r in M]; k = len(M)
    for i in range(k):
        if not M[i][i] > 0: return False
        for j in range(i+1, k):
            f = M[j][i]/M[i][i]
            for m in range(i+1, k): M[j][m] = M[j][m]-f*M[i][m]
    return True
def spectral(C):
    n, k = C.n, C.k; T0, T1, s, t = C.T0, C.T1, C.sig, C.tau
    if not all(d > 0 for d in minors(T0, list(range(1, k)))): return False, "l=0"
    Om = sum((o[2] for o in C.om), fmpq(0))
    if n % 2 == 0:
        L = fmpq_poly([0, 1]); lam = L*(L+n-2); P = fmpq_poly([1]); N = 1
        for i in range(1, n-2, 2): P *= L+i; N *= i
        L0max = 0
        for sg in (1, -1):
            M = [[T0[i][j]+lam*T1[i][j] for j in range(k)] for i in range(k)]
            for j in range(1, k): M[0][j] = P*M[0][j]+sg*N*(s[j]+lam*t[j]); M[j][0] = M[0][j]
            M[0][0] = P*P*M[0][0]+2*sg*N*P*(s[0]+lam*t[0])+N*N*(C.eta-C.Z*lam)
            if sg == -1:                                      # l = 2: index 1 removed, Om added
                M2 = [r[:] for r in M]; M2[0][0] = M[0][0]+P*P*Om
                if not all(d(fmpq(2)) > 0 for d in minors(M2, [i for i in range(k-1, 1, -1)]+[0])): return False, "l=2"
            D = [fmpq_poly([d]) if not isinstance(d, fmpq_poly) else d for d in minors(M, [i for i in range(k-1, -1, -1)])]
            first = 4 if sg == 1 else 6
            for L0 in [first, 10, 20, 50, 100, 200, 400, 1000, 3000, 10000, 100000, 10**6]:
                if L0 < first: continue
                if all(min(d(L+L0).coeffs()) >= 0 and d(L+L0).coeffs()[0] > 0 for d in D): break
            else: return False, "tail"
            for l in range(first, L0, 4):
                if not all(d(fmpq(l)) > 0 for d in D): return False, "l=%d" % l
            L0max = max(L0max, L0)
        return True, "all l>=%d by polynomials" % L0max
    A = lambda M: [[arb(x) for x in r] for r in M]
    T0, T1, s, t = A(T0), A(T1), [arb(x) for x in s], [arb(x) for x in t]; eta, Z = arb(C.eta), arb(C.Z)
    Lm = 600 if C.near else 4000; nu = arb(1)
    def mk(nu, lam, add):
        M = [[T0[i][j]+lam*T1[i][j] for j in range(k)] for i in range(k)]
        for j in range(k):
            e = nu*(s[j]+lam*t[j]); M[0][j] = M[0][j]+e; M[j][0] = M[j][0]+e
        M[0][0] = M[0][0]+nu*nu*(eta-Z*lam)+add; return M
    for l in range(2, Lm+1, 2):
        nu = -nu*(l-1)/(n-3+l); lam = arb(l*(l+n-2)); M = mk(nu, lam, arb(Om) if l == 2 else arb(0))
        idx = [i for i in range(k-1, -1, -1) if not (l == 2 and i == 1)]
        if not ldl([[M[i][j] for j in idx] for i in idx]): return False, "l=%d" % l
    nb = abs(nu).upper(); NU = arb(0, nb); NU2 = arb(nb*nb/2, nb*nb/2); xb = (1/lam).upper(); X = arb(xb/2, xb/2); rev = list(range(k-1, -1, -1))
    if not C.near:
        M = [[T1[i][j]+X*T0[i][j] for j in range(k)] for i in range(k)]
        for j in range(k):
            e = NU*(X*s[j]+t[j]); M[0][j] = M[0][j]+e; M[j][0] = M[j][0]+e
        M[0][0] = M[0][0]+NU2*(eta*X-Z)
        return ldl([[M[i][j] for j in rev] for i in rev]), "l<=%d, box for l>%d" % (Lm, Lm)
    La = (lam*nb).upper(); LN2 = arb(La*nb/2, La*nb/2)       # lambda_l |nu_l| decreases for n >= 7
    assert n >= 7 and all((l+2)*(l+n)*(l+1) < l*(l+n-2)*(l+n-1) for l in range(2, 1000)) and (n+1 >= 8)
    for sg in (1, -1):
        M = [r[:] for r in T0]
        for j in range(k):
            e = NU*s[j]+sg*La*t[j]; M[0][j] = M[0][j]+e; M[j][0] = M[j][0]+e
        M[0][0] = M[0][0]+eta*NU2-Z*LN2
        if not ldl([[M[i][j] for j in rev] for i in rev]): return False, "tail"
    return True, "l<=%d, box for l>%d" % (Lm, Lm)

# ---------------------------------------------------------------- Laurent polynomials in rho: dict exponent -> fmpq
def add(*F):
    r = {}
    for f in F:
        for e, v in f.items(): r[e] = r.get(e, fmpq(0))+v
    return r
def mul(f, g):
    r = {}
    for e, v in f.items():
        for d, w in g.items(): r[e+d] = r.get(e+d, fmpq(0))+v*w
    return r
def sc(a, f): return {e: a*v for e, v in f.items()}
def functions(C, seg):
    """Laurent polynomials C0,C1,C2,1/rho,1/rho^2,E0,E1,E2 for rho in the segment where the hats j >= seg are active"""
    k = C.k; one = {0: fmpq(1)}
    g = [add({a: fmpq(1)}, {0: fmpq(-1)}) for a in C.a]; gd = [{a: fmpq(a)} for a in C.a]
    S = add(*[sc(C.sig[i], g[i]) for i in range(k)]); kap = add(*[sc(C.tau[i], gd[i]) for i in range(k)])
    G0 = add(*[sc(C.T0[i][j], mul(g[i], g[j])) for i in range(k) for j in range(k)])
    for al, ka, om in C.om:
        u = add(g[0], sc(-al, g[1]), {0: ka}); G0 = add(G0, sc(om, mul(u, u)))
    for j in range(seg, C.nt): t, w = C.hat[j]; G0 = add(G0, {-1: (C.n-1)*w*t, 0: -(C.n-1)*w})
    Ky = add(*[sc(C.T1[i][j], mul(gd[i], gd[j])) for i in range(k) for j in range(k)], {0: -sum((C.hat[j][1] for j in range(seg, C.nt)), fmpq(0))})
    A2 = {2: 1/(C.r*C.r), 0: fmpq(-1)}
    C0 = add(G0, sc(fmpq(-2), S), {0: C.eta+C.m2-C.m2p}, sc(-(C.m1-C.m1p), g[0]))
    C1 = add(sc(-C.m1p, g[0]), {0: C.m2p})
    C2 = mul(add(sc(fmpq(2), S), {0: -2*C.eta-(C.m2-C.m2p)}), {-1: fmpq(1)})
    E0 = mul(A2, add(Ky, sc(1/C.Z, mul(kap, kap)))); E1 = mul(A2, sc(-2/C.Z, kap)); E2 = sc(1/C.Z, A2)
    return [C0, C1, C2, {-1: fmpq(1)}, {-2: fmpq(1)}, E0, E1, E2], kap, Ky, A2
def binom(e, k):
    r = fmpq(1)
    for i in range(k): r = r*(e-i)/(i+1)
    return r
class Seg:
    def __init__(s, C, seg):
        F, kap, Ky, A2 = functions(C, seg); s.exps = sorted(set(e for f in F for e in f)); s.C = C
        s.B = [arb_mat(8, len(s.exps), [arb(f.get(e, fmpq(0))*binom(e, k)) for f in F for e in s.exps]) for k in range(K+1)]
        fl = lambda f: [(e, float(arb(v).mid())) for e, v in f.items()]
        s.kap, s.Ky, s.A2 = fl(kap), fl(Ky), fl(A2); s.cache = {}
        s.eta, s.m2p, s.Z = arb(C.eta), arb(C.m2p), float(arb(C.Z).mid()); s.r, s.R = arb(C.r), arb(C.R)
    def H(s, x):
        x = arb(x); r2 = s.r*s.r; u = (1-r2/(x*x))*(s.R*s.R-r2); u = arb(0) if u.contains(0) and u.upper() < arb(2)**-60 else u
        u = u.upper(); return ((r2/x).upper()+(u if u > 0 else arb(0)).sqrt()).upper()+arb(2)**-29     # upper bound for H(rho), H is increasing
    def data(s, a, b):
        key = (a, b)
        if key in s.cache: return s.cache[key]
        m = 0.5*(a+b); am = arb(m); d = arb.max((arb(b)-am).upper(), (am-arb(a)).upper())
        p = arb_mat(len(s.exps), 1, [am**e for e in s.exps]); im = 1/am; T = []; w = arb(1)
        for k in range(K):
            v = (s.B[k]*p).entries(); T.append([x*w for x in v]); w = w*im
        ball = arb(am, d); pb = arb_mat(len(s.exps), 1, [ball**(e-K) for e in s.exps]); T.append((s.B[K]*pb).entries())
        dd = [d**k for k in range(K+1)]; f = lambda F: sum(v*m**e for e, v in F)
        xmin = (arb(a)/s.H(b)).lower()
        s.cache = {key: (T, dd, m, f(s.kap), f(s.Ky), max(f(s.A2), 1e-300), xmin)}; return s.cache[key]
    def bound(s, a, b, x1, x2, c1, c2):
        """upper bounds of V2, V1 on the box, and information for the splitting"""
        T, dd, m, kap, Ky, A2, xmin = s.data(a, b)
        x0, c0 = .5*(x1+x2), .5*(c1+c2); b0 = c0*x0/m; D = 1-x0; best = None
        for v in (kap+s.Z*b0*D/A2, kap+math.sqrt(max(0., -Ky*s.Z)), kap, 0.):
            v = max(v, 0.); u = -2*b0*v*D+max(0., A2*(Ky+(v-kap)**2/s.Z))
            if best is None or u < best[0]: best = (u, v)
        vt = arb(best[1]); Q = []
        for k in range(K+1):
            t = T[k]; w = vt*t[3]*2; Q.append([t[0], t[1], t[2]-w, s.eta*t[4], -s.m2p*t[3], w])
        E = [T[k][5]+vt*(T[k][6]+vt*T[k][7]) for k in range(K+1)]
        X1, X2, Ca, Cb = arb(x1), arb(x2), arb(c1), arb(c2)
        xs = [(X1, X1*X1), ((X1+X2)/2, X1*X2), (X2, X2*X2)]; cs = [(Ca, Ca*Ca), ((Ca+Cb)/2, Ca*Cb), (Cb, Cb*Cb)]
        top = [1, Cb, Cb*X2, Cb*Cb*X2*X2, Cb*Cb*X2, Cb*X2*X2]
        rem = sum((dd[k]*sum((abs(Q[k][i])*top[i] for i in range(6)), arb(0)) for k in range(2, K+1)), arb(0)).upper(); remE = sum((dd[k]*abs(E[k]) for k in range(2, K+1)), arb(0)).upper()
        u2 = u1 = None; sp = None
        for sg in (1, -1):
            h = sg*dd[1]; q0, q1, q2, q3, q4, q5 = [Q[0][i]+h*Q[1][i] for i in range(6)]; tab = []
            for (y1, y2) in xs:
                for (z1, z2) in cs: tab.append((q0+z1*(q1+y1*q2+y2*q5)+z2*(y2*q3+y1*q4)).upper())
            M = tab[0]
            for z in tab[1:]: M = arb.max(M, z)
            e = (E[0]+h*E[1]).upper(); u2 = M if u2 is None else arb.max(u2, M); u1 = M+e if u1 is None else arb.max(u1, M+e)
            f = [float(z) for z in tab]; sx = max(abs(f[i+3]-f[i]) for i in range(6)); scc = max(abs(f[i+1]-f[i]) for i in (0, 1, 3, 4, 6, 7))
            sp = [2*sx, 2*scc] if sp is None else [max(sp[0], 2*sx), max(sp[1], 2*scc)]
        sr = 2*max(abs(float((dd[1]*(Q[1][0]+c0*Q[1][1]+c0*x0*Q[1][2]+c0*c0*x0*x0*Q[1][3]+c0*c0*x0*Q[1][4]+c0*x0*x0*Q[1][5])).mid())), abs(float((dd[1]*E[1]).mid())))+3*float((rem+remE).mid())
        return (u2+rem).upper(), (u1+rem+remE).upper(), (sr, sp[0], sp[1])

def condP(C, skip=None, maxbox=400000):
    """(P) on the whole domain; skip = (d1,d2,d3): the part |rho-1| <= d1, D <= d2, c-1 <= d3 is left out (treated in near_ball)"""
    nodes = [C.r]+[h[0] for h in C.hat if C.r < h[0] < C.R]+[C.R]; cuts = []
    fl = lambda z: float(Fraction(int(z.p), int(z.q)))
    for a, b in zip(nodes[:-1], nodes[1:]):
        seg = sum(1 for h in C.hat if h[0] <= a); pts = [fl(a), fl(b)]
        if skip: pts = sorted(set(pts+[t for t in (1-skip[0], 1+skip[0]) if pts[0] < t < pts[1]]))
        cuts += [(seg, x, y) for x, y in zip(pts[:-1], pts[1:])]
    nb = 0; worst = -1e9; c1, c2 = fl(C.c1), fl(C.c2)
    for seg, a, b in cuts:
        s = Seg(C, seg); xm = float(s.data(a, b)[6])*(1-1e-15); st = [(a, b, xm, 1.0, c1, c2)]
        if skip and a >= 1-skip[0] and b <= 1+skip[0]:
            st = [(a, b, xm, 1-skip[1], c1, c2)]
            if 1+skip[2] < c2: st.append((a, b, 1-skip[1], 1.0, 1+skip[2], c2))
        while st:
            B = st.pop(); a1, b1, x1, x2_, ca, cb = B; xmin = s.data(a1, b1)[6]
            if arb(x2_) < xmin: continue
            nb += 1
            if nb > maxbox: return False, nb, "too many boxes, last %s" % (B,)
            v2, v1, sp = s.bound(*B)
            if v2 < 0 and v1 < 0: worst = max(worst, float(v2), float(v1)); continue
            if b1-a1 < 1e-9 and x2_-x1 < 1e-9: return False, nb, "FAIL %s %s %s" % (B, v2, v1)
            i = max(range(3), key=lambda j: sp[j]); lo, hi = [(a1, b1), (x1, x2_), (ca, cb)][i]
            if hi-lo < 1e-10: i = 0 if b1-a1 > x2_-x1 else 1; lo, hi = [(a1, b1), (x1, x2_)][i]
            m = .5*(lo+hi); L, Rr = list(B), list(B); L[2*i+1] = m; Rr[2*i] = m; st += [tuple(L), tuple(Rr)]
    return True, nb, worst

def near_ball(C):
    """neighbourhood |rho-1| <= d1, 0 <= D <= d2, 1 <= c <= 1+d3: V2 = V1 = F(rho,c)+D*L+D^2*Q for vt = kappa(rho); F by exact division"""
    F, kap, Ky, A2 = functions(C, C.nt); C0, C1, C2 = F[0], F[1], F[2]
    if any(v != 0 for v in Ky.values()): return None
    im = {-1: fmpq(1)}; im2 = {-2: fmpq(1)}
    F0 = add(C0, C1, C2, sc(C.eta, im2), sc(-C.m2p, im)); F1 = add(C1, C2, sc(2*C.eta, im2), sc(-2*C.m2p, im)); F2 = add(sc(C.eta, im2), sc(-C.m2p, im))
    m = -min(min(f) for f in (F0, F1, F2)); L = fmpq_poly([0, 1])
    def poly(f): d = max(f)+m; return fmpq_poly([f.get(e-m, fmpq(0)) for e in range(d+1)])
    A, rA = divmod(poly(F0), (L-1)*(L-1)); B, rB = divmod(poly(F1), L-1); G = poly(F2)
    if rA != 0 or rB != 0: return None
    ev = lambda f, x: sum((arb(v)*x**e for e, v in f.items()), arb(0)); pe = lambda p, x: sum((arb(v)*x**i for i, v in enumerate(p.coeffs())), arb(0))
    S = add(*[sc(C.sig[i], add({C.a[i]: fmpq(1)}, {0: fmpq(-1)})) for i in range(C.k)])
    for j, c3 in [(7, 1), (8, 1), (9, 1)]+[(j, 0) for j in range(7, 15)]:
        d1 = d2 = 2.0**-j; ctop = C.c2 if c3 else min(C.c2, 1+q(d1))
        if any(not h[0] <= 1-q(d1) for h in C.hat): continue
        ok = True; NN = 16
        for i in range(-NN, NN):
            x = arb(1+arb(2*i+1)*d1/(2*NN), d1/(2*NN)); a, b, g = pe(A, x), pe(B, x), pe(G, x); kp = ev(kap, x)
            if not (a < 0 and g < 0 and 4*a*g-b*b > 0 and kp > 0): ok = False; break
            for jj in range(4):
                h = (arb(ctop)-1)/8; c = arb((1+h*(2*jj+1)).mid(), (h*(1+arb(2)**-60)).upper()); b0 = c/x
                Pb = 2*ev(S, x)+2*arb(C.eta)*(b0-1)-arb(C.m2p)*(c-1); Lin = -b0*Pb-2*b0*kp; Qd = arb(C.eta)*b0*b0+2*b0*kp
                if not (Lin+d2*(abs(Qd))).upper() < 0: ok = False; break
            if not ok: break
        if ok: return d1, d2, (C.fl[1]-1 if c3 else d1)
    return None

def main():
    fn = sys.argv[1]; part, parts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    certs = read(fn); good = 0; tot = 0; t0 = time.time()
    if part == 0: print("# Curated by Paata Ivanisvili")
    for i, C in enumerate(certs):
        if i % parts != part: continue
        okS, msg = spectral(C); skip = None; okN = True
        if C.near: skip = near_ball(C); okN = skip is not None
        okP, nb, w = condP(C, skip) if okS and okN else (False, 0, "")
        ok = okS and okN and okP; good += ok; tot += nb
        print("%d n=%d near=%d c=[%r,%r] r=%r R=%r : %s  S: %s; %sP: %d boxes, largest %s" % (i, C.n, C.near, *C.fl, "VERIFIED" if ok else "NOT_VERIFIED", msg, ("ball: d=%s; " % (skip,)) if C.near else "", nb, "%.2e" % w if okP else w)); sys.stdout.flush()
    print("# part %d/%d: %d certificates in the file, %d verified in this part, %d boxes, %.0f s" % (part, parts, len(certs), good, tot, time.time()-t0))
if __name__ == "__main__": main()
