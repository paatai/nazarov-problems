# Curated by Paata Ivanisvili
# Second verification of the certificates (conditions (S), (P), (P') of Section 4 of the paper); no common code and no common arithmetic with verify.cpp.
#   usage: python3 second_verify.py certs_n5.txt [part parts] > second_verify_n5.txt
# Arithmetic: exact rational numbers and ball arithmetic with 113 bits (python-flint).  Format of the input: see verify.cpp.
# (S): for even n the leading minors, after multiplication of row and column 0 by (l+1)(l+3)...(l+n-3), are polynomials in l with rational coefficients; for l >= L0
#      positivity is read off from the coefficients in l-L0, for l < L0 the exact values are computed.  For odd n see the function condS.
# (P): variables rho, D, c;  b = c(1-D)/rho,  theta = 2 b vt,  theta' = Z b^2 ze  with numbers vt, ze >= 0 on each box.  With G = sum zeta_j m_j rho^{d_j} D^{m_j-1}
#        (Phi_2+theta)^2/(4(Z b^2+theta')) = (vt - kappa + G/(2c))^2/(Z(1+ze)),  kappa = tau.gdot,
#      so  V2 = Phi_0 - theta D + theta' B  and  c^2 V1 = c^2 V2 + A (c^2 Phi_1 + (c(vt-kappa)+G/2)^2/(Z(1+ze)))  are polynomials in (D,c) whose coefficients are
#      Laurent polynomials in rho.  Upper bounds: Bernstein coefficients in (D,c), Taylor expansion of order K in rho with remainder.
# (P'): Phi_0 at D = 0 by exact division by (rho-1)^2, (rho-1)(c-1), (c-1)^2 (function near_F); the other two conditions in ball arithmetic with one constant theta.
import sys, math, time
from fractions import Fraction
from flint import arb, fmpq, fmpq_poly, arb_mat, ctx
ctx.prec = 113
K = 5

def q(x):
    f = Fraction(x); return fmpq(f.numerator, f.denominator)

class Cert: pass

# ---------------------------------------------------------------- linear algebra and condition (S) for even n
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

def read3(fn):
    tok = []
    for line in open(fn):
        if not line.startswith('#'): tok += line.split()
    pos = 0; out = []
    def f(m):
        nonlocal pos
        r = [q(float(t)) for t in tok[pos:pos+m]]; assert len(r) == m; pos += m; return r
    while pos < len(tok):
        C = Cert(); C.n, C.k, C.near, C.nom, C.nt, C.nF = map(int, tok[pos:pos+6]); pos += 6; k = C.k
        C.fl = [float(t) for t in tok[pos:pos+4]]; C.c1, C.c2, C.r, C.R = f(4)
        C.a = list(map(int, tok[pos:pos+k])); pos += k
        T0, T1 = f(k*k), f(k*k); C.T0 = [T0[i*k:i*k+k] for i in range(k)]; C.T1 = [T1[i*k:i*k+k] for i in range(k)]
        C.sig, C.tau = f(k), f(k); C.eta, C.Z, C.m1, C.m2, C.m1p, C.m2p = f(6)
        w = f(3*C.nom); C.om = [w[3*j:3*j+3] for j in range(C.nom)]
        w = f(2*C.nt); C.hat = [w[2*j:2*j+2] for j in range(C.nt)]
        w = f(3*C.nF); C.F = [(int(w[3*j].p), int(w[3*j+1].p), w[3*j+2]) for j in range(C.nF)]
        assert all(w[3*j].q == 1 and w[3*j+1].q == 1 for j in range(C.nF)) and all(x[1] >= 1 and x[2] >= 0 for x in C.F)
        assert C.a[0] == C.n-1 and C.a[1] == C.n+2 and C.Z > 0 and 0 < C.r < C.R and 1 <= C.c1 < C.c2
        assert all(o[2] >= 0 for o in C.om) and all(h[1] >= 0 for h in C.hat) and all(C.hat[j][0] < C.hat[j+1][0] for j in range(C.nt-1))
        assert all(C.T0[i][j] == C.T0[j][i] and C.T1[i][j] == C.T1[j][i] for i in range(k) for j in range(k))
        if C.near: assert C.c1 == 1 and C.m1 == 0 and C.m2 == 0 and all(o[1] == 0 for o in C.om)
        out.append(C)
    return out

def condS(C):
    """Condition (S).  n even: exact polynomials in l, all degrees.  n odd: every even l <= L in ball arithmetic; for l > L a concavity argument:
       M(nu,lam) = A(nu)+lam B(nu),  A = T0+nu(e s^T+s e^T)+eta nu^2 e e^T,  B = T1+nu(e t^T+t e^T)-Z nu^2 e e^T.  If eta-Z lam_L <= 0, then B and M(.,lam_L) are concave
       functions of nu (in the order of symmetric matrices), so it is enough that they are positive definite at the two points nu = +-nu_L; and then
       M(nu_l,lam_l) = M(nu_l,lam_L)+(lam_l-lam_L)B(nu_l) > 0 for all l > L, because |nu_l| <= |nu_L| and lam_l >= lam_L."""
    n, k = C.n, C.k
    if n % 2 == 0: return spectral(C)
    if not all(d > 0 for d in minors(C.T0, list(range(1, k)))): return False, "l=0"
    A = lambda M: [[arb(x) for x in r] for r in M]
    T0, T1, s, t = A(C.T0), A(C.T1), [arb(x) for x in C.sig], [arb(x) for x in C.tau]; eta, Z = arb(C.eta), arb(C.Z); Om = arb(sum((o[2] for o in C.om), fmpq(0)))
    def pos(u, v, nu, extra=arb(0), skip=None):       # u*A(nu)+v*B(nu)+extra*e e^T > 0 ?
        M = [[u*T0[i][j]+v*T1[i][j] for j in range(k)] for i in range(k)]
        for j in range(k): e = nu*(u*s[j]+v*t[j]); M[0][j] = M[0][j]+e; M[j][0] = M[j][0]+e
        M[0][0] = M[0][0]+nu*nu*(u*eta-v*Z)+extra; idx = [i for i in range(k-1, -1, -1) if i != skip]
        return ldl([[M[i][j] for j in idx] for i in idx])
    nu = arb(1); one = arb(1); nxt = 64
    for l in range(2, 200001, 2):
        nu = -nu*(l-1)/(n-3+l); lam = arb(l*(l+n-2))
        if not (pos(one, lam, nu, Om, 1) if l == 2 else pos(one, lam, nu)): return False, "l=%d" % l
        if l == nxt:
            nb = abs(nu).upper(); nxt *= 2
            if eta-Z*lam < 0 and all(pos(arb(0), one, x) and pos(one, lam, x) for x in (nb, -nb)): return True, "l<=%d one by one, l>%d by concavity" % (l, l)
    return False, "tail"

# coefficient functions: key (i,j,p,s) = power of D, power of c, power of vt, type;  type 0: 1, 1: ze   (part V2);   2: 1, 3: 1/(1+ze)   (part c^2 E)
def table(C, seg):
    F, kap, Ky, A2 = functions(C, seg); C0, C1, C2 = F[0], F[1], F[2]; T = {}; n = C.n
    def put(key, f): T[key] = add(T.get(key, {}), f)
    e = lambda p, v: {p: v}
    put((0, 0, 0, 0), C0)
    for a, k, w in C.F: put((k, 0, 0, 0), e(a-1, (n-1)*w))
    put((0, 1, 0, 0), add(C1, C2)); put((1, 1, 0, 0), sc(fmpq(-1), C2)); put((1, 1, 1, 0), e(-1, fmpq(-2))); put((2, 1, 1, 0), e(-1, fmpq(2)))
    put((0, 2, 0, 0), {-2: C.eta, -1: -C.m2p}); put((1, 2, 0, 0), {-2: -2*C.eta, -1: C.m2p}); put((2, 2, 0, 0), e(-2, C.eta))
    ZR = C.Z*C.R*C.R; Z = C.Z
    for i, (u, v) in enumerate([(ZR, -Z), (-4*ZR, 2*Z), (6*ZR, -Z), (-4*ZR, fmpq(0)), (ZR, fmpq(0))]): put((i, 2, 0, 1), {-4: u, -2: v})
    put((0, 2, 0, 2), mul(A2, Ky)); G = {}
    for a, k, w in C.F:
        put((k, 2, 0, 2), mul(A2, e(a-1, (a+k)*w))); put((k-1, 2, 0, 2), mul(A2, e(a-1, -k*w))); G[k-1] = add(G.get(k-1, {}), e(a, k*w))
    AZ = sc(1/Z, A2)
    put((0, 2, 0, 3), mul(AZ, mul(kap, kap))); put((0, 2, 1, 3), mul(AZ, sc(fmpq(-2), kap))); put((0, 2, 2, 3), AZ)
    for i, g in G.items():
        put((i, 1, 0, 3), mul(AZ, sc(fmpq(-1), mul(kap, g)))); put((i, 1, 1, 3), mul(AZ, g))
        for j, h in G.items(): put((i+j, 0, 0, 3), mul(AZ, sc(fmpq(1, 4), mul(g, h))))
    return T, kap, Ky, A2, G

def bern(N, a, b):
    """matrix monomials -> Bernstein coefficients of degree N on [a,b] (values of the blossom)"""
    a, b = arb(a), arb(b); pa = [arb(1)]; pb = [arb(1)]
    for _ in range(N): pa.append(pa[-1]*a); pb.append(pb[-1]*b)
    return [[sum((math.comb(i, u)*math.comb(N-i, m-u)*pb[u]*pa[m-u] for u in range(max(0, m-N+i), min(i, m)+1)), arb(0))/math.comb(N, m) for m in range(N+1)] for i in range(N+1)]

class Seg3:
    def __init__(s, C, seg):
        T, kap, Ky, A2, G = table(C, seg); s.C = C; s.keys = sorted(T); s.exps = sorted(set(e for f in T.values() for e in f)); s.ND = max(k[0] for k in s.keys)
        s.B = [arb_mat(len(s.keys), len(s.exps), [arb(T[key].get(e, fmpq(0))*binom(e, k)) for key in s.keys for e in s.exps]) for k in range(K+1)]
        fl = lambda f: [(e, float(arb(v).mid())) for e, v in f.items()]
        s.kap, s.Ky, s.A2 = fl(kap), fl(Ky), fl(A2); s.Gf = [(i, fl(g)) for i, g in G.items()]; s.Ff = [(a, k, float(arb(w).mid())) for a, k, w in C.F]
        s.Zf = float(arb(C.Z).mid()); s.Rf = C.fl[3]; s.r, s.R = arb(C.r), arb(C.R); s.cache = {}; s.cB = {}
    def H(s, x):
        x = arb(x); r2 = s.r*s.r; u = (1-r2/(x*x))*(s.R*s.R-r2); u = arb(0) if u.contains(0) and u.upper() < arb(2)**-60 else u
        u = u.upper(); return ((r2/x).upper()+(u if u > 0 else arb(0)).sqrt()).upper()+arb(2)**-29     # upper bound for H(rho), H is increasing
    def data(s, a, b):
        key = (a, b)
        if key in s.cache: return s.cache[key]
        m = 0.5*(a+b); am = arb(m); d = arb.max((arb(b)-am).upper(), (am-arb(a)).upper()); p = arb_mat(len(s.exps), 1, [am**e for e in s.exps]); im = 1/am; T = []; w = arb(1)
        for k in range(K):
            T.append([x*w for x in (s.B[k]*p).entries()]); w = w*im
        ball = arb(am, d); T.append((s.B[K]*arb_mat(len(s.exps), 1, [ball**(e-K) for e in s.exps])).entries())
        f = lambda F: sum(v*m**e for e, v in F)
        s.cache = {key: (T, [d**k for k in range(K+1)], m, f(s.kap), f(s.Ky), max(f(s.A2), 1e-300), (1-(arb(a)/s.H(b)).lower()).upper(), [(i, f(g)) for i, g in s.Gf], [(k, a*w*m**(a-1), k*w*m**(a-1)) for a, k, w in s.Ff])}
        return s.cache[key]
    hw = 0.                                           # half of the size of the box in the directions rho and D, set in bound()
    def choose(s, dat, D, c):                         # heuristic choice of vt, ze >= 0 (no influence on the rigour)
        m, kap, Ky0, A2, Gs, Fs = dat[2], dat[3], dat[4], dat[5], dat[7], dat[8]
        b = c*(1-D)/m; Ky = Ky0+sum(u*D**k-v*D**(k-1)*(1-D) for k, u, v in Fs); kp = kap-sum(g*D**i for i, g in Gs)/(2*c); Zb = s.Zf*b*b
        B2 = max((s.Rf*(1-D)/m)**2-1, 0.)+2.2*s.hw; best = None; zs = [0.]      # B2: about the largest value of R^2/h^2-1 on the box
        if B2 > 0:
            z = [abs(kp)*math.sqrt(A2/B2)/(s.Zf*b)*f for f in (1., .5, .25, .1)]
            if Ky < 0: z += [kp*kp/(-Ky*s.Zf)*1.0001, -Ky*D*D/B2**2/Zb, -.5*Ky*D*D/B2**2/Zb]
            if D*D > .3*A2*B2: z += [1.3, 2., 4., 11., 41.]
            zs += [x-1 for x in z if 1 < x < 1e12]
        for ze in zs:
            Zz = s.Zf*(1+ze)
            for vt in (kp+Zz*b*D/A2, kp+math.sqrt(max(0., -Ky*Zz)), kp, 0.):
                vt = max(vt, 0.); u = -2*b*vt*D+ze*Zb*B2+max(0., A2*(Ky+(vt-kp)**2/Zz))
                if best is None or u < best[0]: best = (u, vt, ze)
        return best[1], best[2]
    def mats(s, N, a, b):
        key = (N, a, b)
        if key not in s.cB:
            if len(s.cB) > 4000: s.cB = {}
            s.cB[key] = bern(N, a, b)
        return s.cB[key]
    def bound(s, a, b, D1, D2, c1, c2):
        s.hw = .5*(b-a+D2-D1); dat = s.data(a, b); T, dd = dat[0], dat[1]; vt, ze = s.choose(dat, .5*(D1+D2), .5*(c1+c2)); vt, ze = arb(vt), arb(ze); N = s.ND
        mult = [[arb(1), ze, arb(1), 1/(1+ze)][ty]*(vt**p) for (_i, _j, p, ty) in s.keys]; F2 = []; F1 = []
        for k in range(K+1):
            A = [[arb(0)]*3 for _ in range(N+1)]; E = [[arb(0)]*5 for _ in range(N+1)]; t = T[k]
            for z, (i, j, p, ty) in enumerate(s.keys):
                if ty < 2: A[i][j] = A[i][j]+mult[z]*t[z]
                else: E[i][j] = E[i][j]+mult[z]*t[z]
            for i in range(N+1):
                for j in range(3): E[i][j+2] = E[i][j+2]+A[i][j]
            F2.append(A); F1.append(E)
        MD = arb_mat(s.mats(N, D1, D2)); out = []; sp = [0., 0., 0.]
        topD = [arb(D2)**i for i in range(N+1)]; topc = [arb(c2)**j for j in range(5)]
        for F, Nc in ((F2, 2), (F1, 4)):
            MC = arb_mat(s.mats(Nc, c1, c2)).transpose(); rem = arb(0)
            for k in range(2, K+1): rem += dd[k]*sum((abs(F[k][i][j])*topD[i]*topc[j] for i in range(N+1) for j in range(Nc+1)), arb(0))
            rem = rem.upper(); X0, X1 = arb_mat(F[0]), arb_mat(F[1])*dd[1]; M = None; R0 = MD*X0*MC; R1 = MD*X1*MC
            e0, e1 = R0.entries(), R1.entries(); w = Nc+1
            for x, y in zip(e0, e1):
                z = (x+abs(y)).upper(); M = z if M is None else arb.max(M, z)        # linear in xi: maximum over the two signs
            out.append((M+rem).upper()); f = [float(x.mid()) for x in e0]
            sp[1] = max(sp[1], N*max(abs(f[i+w]-f[i]) for i in range(len(f)-w))); sp[2] = max(sp[2], Nc*max(abs(f[i+1]-f[i]) for i in range(len(f)-1) if (i+1) % w)); sp[0] = max(sp[0], 2*max(abs(float(y.mid())) for y in e1)+3*float(rem.mid()))
        return out[0], out[1], tuple(sp)

def condP3(C, skip=None, maxbox=3000000):
    nodes = [C.r]+[h[0] for h in C.hat if C.r < h[0] < C.R]+[C.R]; cuts = []; fl = lambda z: int(z.p)/int(z.q)
    for a, b in zip(nodes[:-1], nodes[1:]):
        seg = sum(1 for h in C.hat if h[0] <= a); pts = [fl(a), fl(b)]
        if skip: pts = sorted(set(pts+[t for t in (1-skip[0], 1+skip[0]) if pts[0] < t < pts[1]]))
        cuts += [(seg, x, y) for x, y in zip(pts[:-1], pts[1:])]
    nb = 0; worst = -1e9; c1, c2 = fl(C.c1), fl(C.c2)
    for seg, a, b in cuts:
        s = Seg3(C, seg); DM = float(s.data(a, b)[6])*(1+1e-15); st = [(a, b, 0., DM, c1, c2)]
        if skip and a >= 1-skip[0] and b <= 1+skip[0]:
            st = [(a, b, skip[1], DM, c1, c2)] if DM > skip[1] else []
            if 1+skip[2] < c2: st.append((a, b, 0., min(skip[1], DM), 1+skip[2], c2))
        while st:
            B = st.pop(); a1, b1, D1, D2, ca, cb = B
            if arb(D1) > s.data(a1, b1)[6]: continue
            nb += 1
            if nb > maxbox: return False, nb, "too many boxes, last %s" % (B,)
            v2, v1, sp = s.bound(*B)
            if v2 < 0 and v1 < 0: worst = max(worst, float(v2), float(v1)); continue
            if b1-a1 < 1e-9 and D2-D1 < 1e-9: return False, nb, "FAIL %s %s %s" % (B, v2, v1)
            i = max(range(3), key=lambda j: sp[j]); lo, hi = [(a1, b1), (D1, D2), (ca, cb)][i]
            if hi-lo < 1e-10: i = 0 if b1-a1 > D2-D1 else 1; lo, hi = [(a1, b1), (D1, D2)][i]
            m = .5*(lo+hi); L, Rr = list(B), list(B); L[2*i+1] = m; Rr[2*i] = m; st += [tuple(L), tuple(Rr)]
    return True, nb, worst

def near_F(C):
    """Phi at D=0: rho^m Phi = A (rho-1)^2 + B (rho-1)(c-1) + G (c-1)^2 by exact division; returns the polynomials A,B,G"""
    F, kap, Ky, A2 = functions(C, C.nt); C0, C1, C2 = F[0], F[1], F[2]; im = {-1: fmpq(1)}; im2 = {-2: fmpq(1)}
    F0 = add(C0, C1, C2, sc(C.eta, im2), sc(-C.m2p, im)); F1 = add(C1, C2, sc(2*C.eta, im2), sc(-2*C.m2p, im)); F2 = add(sc(C.eta, im2), sc(-C.m2p, im))
    m = -min(min(f) for f in (F0, F1, F2)); L = fmpq_poly([0, 1])
    poly = lambda f: fmpq_poly([f.get(e-m, fmpq(0)) for e in range(max(f)+m+1)])
    A, rA = divmod(poly(F0), (L-1)*(L-1)); B, rB = divmod(poly(F1), L-1)
    return (A, B, poly(F2), kap, Ky) if rA == 0 and rB == 0 else None
def ball(lo, hi):                               # ball that contains [lo,hi] (arb end points)
    lo, hi = arb(lo), arb(hi); m = ((lo+hi)/2).mid(); return arb(m, arb.max((hi-m).upper(), (m-lo).upper()))
def near_ball3(C):
    t = near_F(C)
    if t is None: return None
    A, B, G, kap, Ky = t; pe = lambda p, x: sum((arb(v)*x**i for i, v in enumerate(p.coeffs())), arb(0)); ev = lambda f, x: sum((arb(v)*x**e for e, v in f.items()), arb(0))
    S = add(*[sc(C.sig[i], add({C.a[i]: fmpq(1)}, {0: fmpq(-1)})) for i in range(C.k)]); one = arb(1); Z = arb(C.Z)
    w1 = sum((float(arb(w).mid()) for a, k, w in C.F if k == 1), 0.); f1 = lambda f: float(sum((arb(v) for v in f.values()), arb(0)).mid()); Zf = float(Z.mid())
    ks = -2*f1(kap)+w1; ky = f1(Ky)-w1; lo = max((C.n-1)*w1, 0.)
    if ky >= 0: return None
    hi = -ks+2*math.sqrt(-ky*Zf); lo2 = max(lo, -ks-2*math.sqrt(-ky*Zf))
    if hi <= lo2: return None
    for j, c3 in [(6, 1), (7, 1), (8, 1), (9, 1)]+[(j, 0) for j in range(7, 14)]:
        d1 = d2 = 2.0**-j; ctop = C.c2 if c3 else min(C.c2, 1+q(d1))
        if any(not h[0] <= 1-q(d1) for h in C.hat): continue
        for lamb in (.5, .35, .65, .2, .8):
            th = arb(lo2+lamb*(hi-lo2)); ok = True; NN = 8
            for i in range(-NN, NN):
                x = ball(one+arb(i)*d1/NN, one+arb(i+1)*d1/NN); aa, bb, gg = pe(A, x), pe(B, x), pe(G, x)
                if not (aa < 0 and gg < 0 and 4*aa*gg-bb*bb > 0): ok = False; break
                kp, ky0, Sx = ev(kap, x), ev(Ky, x), ev(S, x)
                for u in range(4):
                    D = ball(arb(u)*d2/4, arb(u+1)*d2/4)
                    for v in range(4):
                        dc = (arb(ctop)-1)/4; c = ball(one+v*dc, one+(v+1)*dc); b = c*(1-D)/x
                        KY = ky0+sum((arb(w)*x**(a-1)*(a*D**k-k*D**(k-1)*(1-D)) for a, k, w in C.F), arb(0)); KS = -2*b*kp+sum((arb(w)*k*x**(a-1)*D**(k-1)*(1-D) for a, k, w in C.F), arb(0))
                        dP = (2*Sx+2*arb(C.eta)*(b-1)-arb(C.m2p)*(c-1))*(-c/x)+(C.n-1)*sum((arb(w)*k*x**(a-1)*D**(k-1) for a, k, w in C.F), arb(0))
                        if not (KY+(KS+th)**2/(4*Z*b*b) < 0 and dP-th < 0): ok = False; break
                    if not ok: break
                if not ok: break
            if ok: return d1, d2, (C.fl[1]-1 if c3 else d1)
    return None

def main():
    fn = sys.argv[1]; part, parts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    certs = read3(fn); good = tot = 0; t0 = time.time()
    if part == 0: print("# Curated by Paata Ivanisvili")
    for i, C in enumerate(certs):
        if i % parts != part: continue
        okS, msg = condS(C); skip = None; okN = True
        if C.near: skip = near_ball3(C); okN = skip is not None
        okP, nb, w = condP3(C, skip) if okS and okN else (False, 0, "")
        ok = okS and okN and okP; good += ok; tot += nb
        print("%d n=%d near=%d c=[%r,%r] r=%r R=%r : %s  S: %s; %sP: %d boxes, largest %s" % (i, C.n, C.near, *C.fl, "VERIFIED" if ok else "NOT_VERIFIED", msg, ("ball: d=%s; " % (skip,)) if C.near else "", nb, "%.2e" % w if okP else w)); sys.stdout.flush()
    print("# part %d/%d: %d certificates in the file, %d verified in this part, %d boxes, %.0f s" % (part, parts, len(certs), good, tot, time.time()-t0))
if __name__ == "__main__": main()
