# Curated by Paata Ivanisvili
"""RIGOROUS proof (interval arithmetic, python-flint arb) that a solution which is not an ellipsoid does not exist in ANY dimension N >= n0.
usage: python3 prove_unbounded.py n0 [number of strips of [0,.19]]        n0=200 needs 76 strips, n0=248 works with 38
The statements (1.1)-(1.6), (U1)-(U8) are proved in PROOFS.md.  N=s n0, s>=1.  Every constant computed below is a bound in the base dimension n=n0; PROOFS.md shows how it scales with s.
Parameters (offsets o_j, cut-offs p_j, theta_j, xi, p_0, d, i) are selected in floating point; only the arb evaluation counts."""
import sys, math, json, time
from flint import arb, ctx, fmpq
ctx.prec = 200
A = arb
def q(a, b=1): return A(fmpq(a, b))
def dec(x): return A(str(x))            # decimal string -> tight enclosure
def up(x):  x = A(x); return x.upper()  # exact upper end point
def lo(x):  x = A(x); return x.lower()
def f(x): return float(A(x).mid())
def amin(x, y): return x if f(up(x)) < f(up(y)) else y     # both are upper bounds: any choice is valid
def fact(k): return A(math.factorial(k))
PI = A.pi()

# ---------------------------------------------------------------- P.3: interior maximizing position, for every N >= n
def interior(n, h, l="0.45", rounds=9):
    """returns (ok, bound of delta, bound alpha of s/F_ee, lower bound of L^{3n/(n-1)}), valid for all N >= n"""
    n = A(n); h = dec(h); l = dec(l)
    D = -((1-l)*h.log() + (h-1)*l.log())/(2*(h-l)); d = (h-1)*(1-l); D0 = lo(D)
    # constant .38 >= (1+2/N)^(-N/2) for N>=n   (decreasing in N)
    assert ((-(n/2)*(1+2/n).log()).exp()) < dec("0.38")
    assert (h-1-h.log()) > dec("0.32")*(h-1)**2           # (x-1-log x)/(x-1)^2 is decreasing
    for _ in range(rounds):
        L = lo((-dec("0.19") - D).exp()); u = lo(L*(-4/n).exp()); v = up((4+8*d)/n)
        c = (2+u)/(2*u*(1+u)**2)
        b = up(1 + c*v + dec("0.38")*A(-4).exp()/((n-1)*u))
        D = amin(D, up(b-1)); d = amin(d, up(dec("6.25")*D))
        alpha = up(b*(1+(2*v).sqrt()+(4*h-dec("1.9"))/n)**q(3,2))
        Lp = lo((L.log()*3*n/(n-1)).exp())
    # N xi >= 3.8 for N >= n (N xi = 4-(2N+8)/((N+1)(N+2)) increasing)
    assert 4-(2*n+8)/((n+1)*(n+2)) > dec("3.8")
    assert D < D0                      # so D=b-1 for some round and delta<=N(b_*-1)<=n(b-1)=nD for every N>=n
    return bool(alpha < h and Lp > l), up(n*D), alpha, Lp

# ---------------------------------------------------------------- position constants in a strip r <= rp
def nv_const(n, d0):
    """constant v with Var Q <= v*n/N for all N>=n:  smallest c (rounded up) such that the cubic
       c N (N+3)(N+4) - [(N^2+8N+8 d0)(N+1)(N+2) - N^2 (N+3)(N+4)] has nonnegative coefficients in m=N-n; v=c/n."""
    d0 = up(d0)
    def poly(c):   # coefficients in N (degree 3..0): N^4 cancels
        # (N^2+8N+8d0)(N^2+3N+2) = N^4 + 11 N^3 + (2+24+8d0) N^2 + (16+24 d0) N + 16 d0 ; N^2(N^2+7N+12)=N^4+7N^3+12N^2
        p3 = c - 4; p2 = 7*c - (14+8*d0); p1 = 12*c - (16+24*d0); p0 = -16*d0
        return [p0, p1, p2, p3]
    def shifted_ok(c):
        p = poly(c); N = A(n); res = []
        for i in range(4):
            res.append(sum((p[j]*math.comb(j, i)*N**(j-i) for j in range(i, 4)), A(0)))
        return all(bool(x >= 0) for x in res)
    c = max(4.0, f(n*((1+8*(n+d0)/A(n)**2)*(A(n)+1)*(n+2)/((A(n)+3)*(n+4))-1)))*(1+1e-9)
    c = dec(repr(c))
    assert shifted_ok(c)
    return up(c/n)

def position(n, rp, delta, alpha, rounds=14):
    N0 = n; n = A(n); rp = A(rp)
    varpi = up((-(n/2)*(1+2/n).log()).exp())       # P(R<t) <= varpi (t/L)^N, varpi decreasing in N
    xi = (n+3)*(n+4)/((n+1)*(n+2)) - 1
    d0 = None; v = up((4+8*A("6.25")*delta/n)/n)      # start: ||S-Id||^2 <= 6.25 delta (interior section)
    d0 = up(A("6.25")*delta); v = nv_const(N0, d0)
    for _ in range(rounds):
        L = lo((-rp - delta/n).exp())
        # (1.4) |S-Id|^2 <= 8 alpha^2 [ k0(c)^2 v + zeta(c) ]  for every cut c < L
        best = None
        for i in range(1, 40):
            c = dec(repr(round(f(L)*(1-0.004*i), 4)))
            if not c < L: continue
            k0 = (1+c+c*c)/(c**3*(1+c))
            zeta = varpi*((c/L).log()*n).exp()*n/((n-6)*c**6)
            val = up(8*alpha**2*(k0**2*v+zeta))
            if best is None or f(val) < f(best): best = val; cut = c; zz = up(zeta)
        d0 = amin(d0, best); v = amin(v, nv_const(N0, d0))
        # (1.5), (1.6)
        best = None
        for i in range(1, 40):
            c = dec(repr(round(f(L)*(1-0.004*i), 4)))
            if not c < L: continue
            val = up((c+2)/(2*c*(1+c)**2)*v + varpi*((c/L).log()*n).exp()/((n-1)*c))
            if best is None or f(val) < f(best): best = val
        bp = up(1+best)
        al = up(bp*(1+(8*alpha-n*xi)/(2*n*(1+xi))+(8*v).sqrt()/2)**q(3,2))
        assert 8*alpha > 4
        alpha = amin(alpha, al)
        d = lo((L.log()*3*n/(n-1)).exp())
        kap = up((d-1-d.log())/(2*(1-d)**2))
        delta = amin(delta, amin(up(kap*d0), up(n*best)))
    L = lo((-rp - delta/n).exp())
    # (U1) tilted laws: b1 >= b_*/E Omega ; crossing at .61
    c = dec("0.61"); err = varpi*((c/L).log()*n).exp()*(n/((n-1)*c)+1)
    Om = (q(3,2)*(1-c*c)).exp(); assert 1+2*c**3-3*c**3*Om < 0       # derivative sign at .61 for Omega >= 1/R+1-Q
    b1 = up(1/(1-err))
    return dict(n=n, N0=N0, L=L, delta=delta, alpha=alpha, v=v, d0=d0, bp=bp, varpi=varpi, b1=b1, xi=xi)

def scalar_R5():
    """R^-5 <= exp(3(1-R)) + .002 for R>=1 : monotone comparison on a grid of [2.5,3.6]; for R<=2.5 the ratio R^-5 e^{3(R-1)} is <=1."""
    assert (-5*A("2.5").log()+3*(A("2.5")-1)).exp() < 1
    M = 220
    for i in range(M):
        a = A("2.5")+q(11*i, 10*M); b = A("2.5")+q(11*(i+1), 10*M)
        assert a**-5 - (-3*(b-1)).exp() < dec("0.002")
    assert A("3.6")**-5 < dec("0.002")

def A2_bound(P):
    """(U2)"""
    n, L, v = P['n'], P['L'], P['v']
    H2 = up(8*P['alpha']**2+P['d0'])
    cL = up(L**-5*(3*(L-1)).exp())
    c = lo(L*A("0.955")); k1 = up(q(3,2)*(1-c)/(c**4*(1+c)))      # |W0-R^-3| <= k1 |Q-1| for R>=c, (for R>1 the constant 1/9 suffices)
    k1 = up(k1 if k1 > q(1,9) else q(1,9))
    zeta = P['varpi']*((c/L).log()*n).exp()*n/((n-6)*c**6)
    return up(cL*(8*P['b1']+H2*(k1**2*v+zeta))+dec("0.002")*H2+10*P['varpi']*n*n/((n-1)*(n+4)*(n+2)*L)), H2

def parity(P, g0=3):
    """(U3): K_e >= even, K_o >= odd Poincare constant of the tilted law; sqrt(s)K_e, sqrt(s)K_o are valid in dimension sn"""
    g = A(g0)/P['n']; b1 = P['b1']
    F = lambda K: g*K*K*(b1+K/(1+g*K))-b1*b1*(1+g*K)
    lo_, hi_ = 1.0, 40.0
    for _ in range(60):
        m = (lo_+hi_)/2
        if f(F(A(m))) > 0: hi_ = m
        else: lo_ = m
    Ke = A(hi_*(1+1e-7)); assert F(Ke) > 0
    assert g*Ke*Ke <= b1                          # needed for the scaling K_o(s n) <= sqrt(s) K_o
    return Ke, up((Ke+b1)/(1+g*Ke))

def Tprime(j, p, P):
    """(U4): bound of (9/4)E_*(Q-p^2)_+|Pi_j|^2"""
    n, al, v = P['n'], P['alpha'], P['v']
    base = q(9,2)*(n*al/2)**q(j,2)/((j+1)*p**(j-1))*(q(j-1, j+1))**q(j-1, 2)
    opts = []
    if j != 3: opts.append(base*fact(j))          # for j=3 only the options carrying sqrt(Var Q) scale like s
    if p > 1:
        opts.append(base*(fact(2*j)*v).sqrt()/(p*p-1))
        b = 1+p*p+2*(p*p-1)/(j+1); qq = (b+(b*b-4*p*p).sqrt())/2
        # sup over Q>p^2 of (Q-p^2)/((Q-1) Q^((j+1)/2)) attained at qq (unique critical point)
        opts.append(q(9,4)*(n*al/2)**q(j,2)*(fact(2*j)*v).sqrt()*(qq-p*p)/((qq-1)*qq**q(j+1, 2)))
    r = up(opts[0])
    for x in opts[1:]: r = amin(r, up(x))
    return r

def slice_val(j, Aprev, mj, P, K, o, p, th, strict=True):
    """(U5): bound A_j of E_*|Pi_j|^2"""
    n, L, v = P['n'], P['L'], P['v']
    c = L*(A(o)/n).exp()
    e = 2*P['varpi']*n*fact(j-1)*A(o).exp()/((n-1)*(n-3)*c)
    g = K*j*j/c**2
    kp = (3*p-1/p)**2/4
    beta = 1-K*kp/n
    err = (q(1, 2)+K/(n-3))*n**j*P['varpi']/A(3)**(P['N0']-3)*(-(L.log())*n).exp()+dec("1e-30")      # part R<1/3, decreasing in N
    if strict: assert err < dec("1e-6") and j/n < (3*L).log()
    F = Tprime(j, p, P)
    if j % 2 == 0:
        eps = v.sqrt()/2
        if p > 1: eps = amin(up(eps), up(v/(4*(p*p-1))))
        ab = q(9,2)*(1+1/th)*eps
        F = (1+th)*F+ab*mj
        if strict: assert beta > K*ab/n
    if strict:
        assert beta > 0
        # scaling condition: 4 o max(1,1+a) <= n, a=(g-K kp)/n
        a_ = (g-K*kp)/n; assert A(4*o)*(1+a_) <= n and 4*o <= P['N0'] and 1+a_ > 0
    val = (beta*mj+g*(Aprev+e)+err+K*F/n)/(beta+g/n)
    return val

def slice_step(j, Aprev, mj, P, K):
    best = 1e300; arg = None
    ctx.prec = 53
    PP = dict(P); ths = [1.0] if j % 2 else [.25, .5, 1.0]
    for o in ([0, 2, 4, 6, 8, 10, 12, 15]):
        for ip in range(0, 26, 2):
            for th in ths:
                p = A(10+ip)/10
                if j == 3 and ip == 0: continue
                x = slice_val(j, Aprev, mj, PP, K, o, p, A(th), strict=False)
                n = f(P['n']); 
                beta = 1-f(K)*(3*f(p)-1/f(p))**2/(4*n)
                if beta < .2: continue
                g = f(K)*j*j/(f(P['L'])*math.exp(o/n))**2
                if 4*o*(1+(g-f(K)*(3*f(p)-1/f(p))**2/4)/n) > .99*n: continue
                if f(x) < best: best = f(x); arg = (o, 10+ip, th)
    ctx.prec = 200
    o, ip, th = arg
    val = up(slice_val(j, Aprev, mj, P, K, o, q(ip, 10), A(th)))
    return amin(val, up(P['n']*Aprev)), arg

def heat(k, As, P, rm, cells=512):
    """(U6): lower bound I_* with |T_k|^2/a <= 2 s^{k-3}/I_*,  W_k/a <= 2 C_k(n)/(s n^{k-2} I_*)"""
    h = k-1; n = P['n']
    co = [up(As[i])*math.comb(h, i)**2*math.factorial(h-i) for i in range(h+1)]
    ex = q(-k*(k-2))/n
    I = A(0); J = A(0)
    for c in range(1, cells):
        x = q(c, cells); y = q(cells-c, c)
        D = A(0)
        for i in range(h+1): D = D*y+co[i]
        D = D*(x.log()*ex).exp()
        Y = 1/D; I += Y; J += x*Y*Y
    I = I/cells; J = J/cells
    return lo(I+2*rm*J/I)

def Ck(k, n):
    n = A(n); r = A(1)
    for i in range(k//2): r = r*(2*i+1)/(n-1+2*i)
    d = A(1)
    for i in range(k): d = d*(n+2*i)
    return (k*(k+n-2))**2*r*r*d/(n*n*math.factorial(k))

def tail(k, P, rm):
    """(U7): bound of sum_{j>=k} W_j/a in the base dimension; in dimension sn it is <= this/s"""
    n, L, v, al, b1 = P['n'], P['L'], P['v'], P['alpha'], P['b1']
    c = q(3,2)/n
    def I012(t):
        I0 = (PI/(4*c)).sqrt()*(t*t/(4*c)).exp()*(t/(2*c.sqrt())).erfc()
        I1 = (1-t*I0)/(2*c); I2 = (I0-t*I1)/(2*c)
        return I0, I1, I2
    ctx.prec = 400
    lo_, hi_ = 1.0, 1.5
    for _ in range(45):
        m = (lo_+hi_)/2; I0, I1, I2 = I012(A(m))
        if f(I2/I0) > f(b1): lo_ = m
        else: hi_ = m
    t = A(lo_*(1-1e-9)); I0, I1, I2 = I012(t); assert I2/I0 >= b1
    I0 = lo(I0); ctx.prec = 200
    wk = q(k*k*math.comb(k, k//2), 2**k); pref = (n-4)**2*wk
    J0 = lo((A(k+1)/3).sqrt()); assert L < J0
    best = None
    for d in (15, 17, 19, 21, 23):
        l = lo(L*(-A(d)/n).exp())
        main = (1+2*v)/(t*I0)/l*(q(3,2)*(l*l-1)).exp()*fact(k)/(t*t*n*l*l)**(k//2)
        M = 300; g = A(0)
        for i in range(1, M+1):
            y = (J0.upper()*q(i, M)/l)**2
            g += y**(k//2)*(1+y/4)/(1+y)**(k//2-1)
        g = g*up(J0)/M
        exc = dec("0.31")*n.sqrt()*(k+1)*(-A(d)).exp()/((n-2-k)*l*l)*g
        l0 = lo(L*(-A(46)/n).exp())
        far = fact(k)*(al/(2*n))**(k//2)*J0**(4-k)/l0**5
        # h<l0 : E 4n^2 h^-5 with P(h<t) <= 2 n t^(n-1)/L^n
        near = 8*n**3*(n-1)/(n-6)*(-A(46)).exp()/l0**6
        T = up(pref*(main+exc+far+near))
        if best is None or f(T) < f(best): best = T; arg = d
    # density constant .31: 2 varpi kappa_{n-1}/kappa_n <= .31 sqrt n   (kappa_{n-1}/kappa_n < sqrt((n+1)/(2 pi)))
    assert 2*P['varpi']*((n+1)/(2*PI)).sqrt() < dec("0.31")*n.sqrt()
    assert al < 4*n*n/((n+1)*(n+2))
    r = A(1)
    for i in range(k//2): r = r*(2*i+1)/(n-1+2*i)
    om = (k*(k+n-2)*r)**2
    w = None
    for i in range(8, 60):
        F = A(i).exp(); x = F-1
        psi = (F*i-x)/x**2; dp = 2*(F*i-x)/x**3-A(i)/x**2
        assert dp > 0 and psi-F*dp > 0
        val = up((dp*best+(psi-F*dp)*om)/psi**2)
        if w is None or f(val) < f(w): w = val; ai = i
    if rm > 0: w = amin(w, up(best/(rm*n)))
    return w, best, (arg, ai)

def final(W, tw, kt, P, rm, rp):
    """(U8): bound of p/a"""
    n = P['n']; rm = A(rm); rp = A(rp)
    ks = sorted(W)
    G = up(sum((W[k]/k for k in ks), A(0))+tw/kt); V = up(sum((W[k]/(k*k) for k in ks), A(0))+tw/(kt*kt))
    Wt = up(sum((W[k] for k in ks), A(0))+tw)
    D = up(sum((W[k]*(1-(n-2)/(k*(k+n-2))) for k in ks), A(0))+tw)
    Z = up(PI*(3*rp*n/(n-1)).exp()); assert Z >= 3
    # z >= 1/2
    assert PI/(6*P['bp']**2*P['alpha']) > q(1,4)
    def lhs(t):
        b = rm*t*t+(t-G)**2/(n*Wt)
        return b+G*(1+b/t)**2
    a_, b_ = f(G), 60.0
    for _ in range(60):
        m = (a_+b_)/2
        if f(lhs(A(m))) > f(G*Z): b_ = m
        else: a_ = m
    F0 = A(b_*(1+1e-9)); assert F0 > G and lhs(F0) > G*Z
    best = None
    for ie in range(4, 200):
        xi = q(ie, 400); et = 1-xi; Ga = -xi.log()-et
        p0 = A(3)
        if not (p0-2)*Ga >= et*et: p0 = up(2+et*et/Ga)*(1+dec("1e-30")); p0 = up(p0)
        assert (p0-2)*Ga >= et*et
        B = 1-(p0/2)*(rp*V/n).sqrt()
        if not B > 0: continue
        val = up(((G+p0*V)/n+Ga*D+xi*F0)/B+V*((p0/(B*n))**2+4/n))
        if best is None or f(val) < f(best): best = val; arg = ie
    return best, dict(G=f(G), V=f(V), W=f(Wt), D=f(D), F0=f(F0), Z=f(Z), xi=arg/400)

def run(n0, rm, rp, kt=12, start=None, verbose=False):
    rm = A(rm); rp = A(rp)
    P = position(n0, rp, start[0], start[1])
    A2, H2 = A2_bound(P); n = P['n']
    Ke, Ko = parity(P)
    q4 = up(A2-2*n/(n+2)); q4 = q4 if q4 > 2 else A(2)
    As = {0: A(1), 1: A(1), 2: A2}; W = {}; args = {}
    As[3], args[3] = slice_step(3, A2, A(0), P, Ko)
    Is = heat(4, As, P, rm)
    T4 = up(2*rp*n/Is); W[4] = up(2*Ck(4, n0)/(n**2*Is))
    m = {4: amin(amin(T4, up(n*As[3])), up((T4+8*As[3]+6*q4**2)/15))}
    for k in range(6, kt, 2):
        j = k-2
        As[j], args[j] = slice_step(j, As[j-1], m[j], P, Ke)
        As[j+1], args[j+1] = slice_step(j+1, As[j], A(0), P, Ko)
        Is = heat(k, As, P, rm)
        m[k] = amin(up(2*rp*n/Is), up(n*As[j+1]))
        W[k] = up(2*Ck(k, n0)/(n**(k-2)*Is))
    tw, T, targ = tail(kt, P, rm)
    y, info = final(W, tw, kt, P, rm, rp)
    score = up(q(223, 150)*y)
    if verbose:
        print(dict(L=f(P['L']), alpha=f(P['alpha']), v=f(P['v']), d0=f(P['d0']), delta=f(P['delta']), bp=f(P['bp']), b1=f(P['b1']), Ke=f(Ke), Ko=f(Ko)))
        print({k: float('%.5g' % f(x)) for k, x in As.items()}, args)
        print({k: f(x) for k, x in W.items()}, 'tail', f(tw), f(T), targ); print(info)
    return score, y

if __name__ == "__main__":
    print('Curated by Paata Ivanisvili'); n0 = int(sys.argv[1]); M = int(sys.argv[2]) if len(sys.argv) > 2 else 38
    t0 = time.time()
    assert n0 >= 130
    ok, delta0, al0, Lp0 = interior(130, "1.74"); assert ok
    print("interior position for all N>=130, h=1.74: alpha", al0.str(8), " L^", Lp0.str(8), " delta <", delta0.str(8))
    scalar_R5()
    worst = None
    for i in range(M):
        rm = fmpq(19*i, 100*M); rp = fmpq(19*(i+1), 100*M)
        s, y = run(n0, rm, rp, start=(delta0, A("1.74")), verbose=(i in (0, M-1)))
        assert s < 1, (i, s)
        if worst is None or f(s) > f(worst): worst = s
        print("strip %2d  [%s,%s]  p/a <= %.8f   223y/150 <= %.8f" % (i, rm, rp, f(y), f(s)), flush=True)
    print("ALL %d strips pass for every N >= %d;  max 223y/150 <= %s ; time %.1fs" % (M, n0, worst.str(12), time.time()-t0))
