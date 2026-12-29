# Curated by Paata Ivanisvili
"""Harmonic estimates (Sections 8-11, Appendices B, C) for 47 <= n <= 474 in Arb arithmetic.

For every n: position (Lemma 8.1), moments A_2..A_5, heat estimates in degrees 4 and 6, the tail
(k = 8, T = e^15), first contact (Lemma 9.3), and finally  b/a <= C_lambda(r_*)/lambda.
Search for r_* and lambda in floating point; every accepted comparison is an Arb comparison.
Usage: python3 harmonic.py 47 474 harmonic_results.csv
"""
import sys
from math import comb, factorial
from base import *
ctx.prec = 128
B1 = A(Fr('1.000001'))
S3 = A(3).sqrt()

def up(x): return arb(x.upper())
def lo(x): return arb(x.lower())
def amin(L):
    m = L[0]
    for x in L[1:]:
        if x.upper() < m.upper(): m = x
    return m

POS = [(50,'.88','2'),(51,'.88','1.93'),(52,'.85','2'),(54,'.85','1.93'),(57,'.82','1.93'),(64,'.775','1.93'),(78,'.775','1.85'),(277,'.80','1.85'),(474,'.775','1.85')]
UG = [Fr(700+6*i, 1000) for i in range(50)]

def position(n, astar_):
    """constants of Lemma 8.1; returns dict with L, alpha, v, D, b_plus, z_plus"""
    sm, sp = next((A(Fr(a)), A(Fr(b))) for e, a, b in POS if n <= e)
    xi = A(Fr((n+3)*(n+4), (n+1)*(n+2)) - 1)
    Dl = -n*((1-sm)*sp.log() + (sp-1)*sm.log())/(2*(sp-sm))
    D2 = n*(1-sm)*(sp-1)
    vf = lambda D2: (1 + 8*(n+D2)/(n*n))/(1+xi) - 1
    v = vf(D2); hn = (A(Fr(n, n+2)))**(A(Fr(n, 2)))
    L = (-(astar_+Dl)/n).exp()
    def bp(L): return amin([1 + (A(u)+2)/(2*A(u)*(1+A(u))**2)*v + hn/((n-1)*A(u))*(A(u)/L)**n for u in UG])
    for _ in range(5):
        b = bp(L); Dl = amin([Dl, n*b.log()]); L = (-(astar_+Dl)/n).exp()
    b = bp(L)
    t = (8*sp - n*xi + ((8-xi)*(8*(n+D2)-n*n*xi)).sqrt())/(2*n*(1+xi))
    al = b*(1+t)**A(Fr(3, 2)); low = L**A(Fr(3*n, n-1))
    assert lt(al, sp) and lt(sm, low), ('inward', n)
    # after interiority: low <= S <= alpha, tr S = n
    D2b = amin([D2, 4*al**2*Dl, n*(1-low)*(al-1)])
    zp = (PI*(1+A(Fr(2, n)))).sqrt()*(A(Fr(3, 2))*astar_/(n-1)).exp()
    return dict(n=n, L=L, al=al, D=D2b.sqrt(), v=vf(D2b), b=b, zp=zp, Dl=Dl, v0=v)

def Lj(j): return A(Fr(33*factorial(j), 6))*A(Fr('22.3'))**A(Fr(j-3, 2))

def neumann(n):
    a0 = A(Fr(3, n)); k0 = Fr('2.93') + Fr('.012')*(n-79); m = 0
    while True:
        K = A(k0 + Fr(m, 100))
        if gt(a0*K**2*(1+K/(1+a0*K)), B1**2*(1+a0*K)): break
        m += 1
    return K, (K+B1)/(1+a0*K)

def moments(P):
    n, L, al, D, v = P['n'], P['L'], P['al'], P['D'], P['v']
    sa = al.sqrt(); H = {}
    H[1] = al; H[2] = 8*al**2 + D**2; H[3] = (33*al*sa + 3*D*sa)**2; m0 = (n*H[3]).sqrt()
    H[4] = (Lj(4)*al**2 + 6*D*A(8).sqrt()*al)**2 + m0**2
    H[5] = (Lj(5)*al**2*sa + 330*D*al*sa + 5*m0*sa)**2
    P['H'] = H
    # tilts: scalar facts are proved in tilt_facts(); the omitted part below R=.61 must be < 1e-6
    assert lt(2*n*(A(Fr('.61'))/L)**n/(A(Fr('.61'))*(n-1)), Fr(1, 10**6)), 'tilt'
    q8 = (A(Fr('.8'))/L)**n
    Zp = 1 + A(Fr('2.4'))*v + A(3).exp()*q8
    e0 = n*q8/((n-6)*A(Fr('.8'))**6) + v/10
    assert lt(e0, 1)
    d1 = e0*(8*Zp*B1**2 + A(Fr('.002'))*H[2])/(1-e0)
    c = []
    for i in range(6):
        u = Fr(i, 2); l = L*A(u/n).exp()
        if lt(l, 1): c.append(l**-5*(3*(l-1)).exp()*(B1*(8*B1**2+d1) + A(Fr('.002'))*H[2]) + 10*(A(-1+Fr(1, n)+u)).exp()/((n-1)*l))
    P['A'] = {0: A(1), 1: A(1), 2: amin(c)}
    P['Ke'], P['Ko'] = neumann(n)
    assert lt(P['Ko'], n) and lt(P['Ke'], n)
    assert lt(20*A(n)**5/(A(3)**(n-3)*L**n), Fr(1, 10**6))
PG = [Fr(10+i, 10) for i in range(11)]
UJ = {3: Fr('1.4'), 4: Fr(4), 5: Fr('6.3')}
def Bj(j, p): p = A(p); return A(Fr(9, 2))*p/(2*j-1)*(A(Fr(2*j-1, 2*j+1))/p**2)**j
def common(P, j, K, p):
    n = P['n']; l = P['L']*A(UJ[j]/n).exp()
    dp = 2*n*factorial(j-1)*A(UJ[j]).exp()/((n-1)*(n-3)*l)
    return l, dp, K/l**2, 1 - K/(4*n)*(3*A(p)-1/A(p))**2
def recursion(P, j, m=None):
    n = P['n']; K = P['Ke'] if j == 4 else P['Ko']; out = []
    for p in PG:
        l, dp, c, be = common(P, j, K, p)
        if j == 4:
            if not gt(be, 9*K*P['v'].sqrt()/n): continue
            E = 2*Bj(j, p)*P['H'][j] + 9*P['v'].sqrt()*m; mm = m
        else:
            if not gt(be, 0): continue
            E = Bj(j, p)*P['H'][j]; mm = A(0)
        out.append((be*mm + c*j*j*(P['A'][j-1]+dp) + A(Fr(1, 10**6)) + K*E/n)/(be + c*j*j/n))
    P['A'][j] = amin(out)
def cubic_direction(P):
    n = P['n']; K = P['Ko']; H = P['H']; best = []
    for p in PG:
        l, dp, c, be = common(P, 3, K, p)
        if not gt(be, 0): continue
        b3, b1 = (Bj(3, p)*H[3]).sqrt(), (Bj(1, p)*H[1]).sqrt()
        for i in range(21):
            s = A(Fr(i, 2))
            F0 = c*(9*P['A'][2] + s**2 + dp*(9+s**2/2)) + A(Fr(1, 10**6)) + K/n*(b3+s*b1)**2 - (be+c/n)*s**2
            AA = be + 9*c/n; BB = (be+3*c/n)*s
            if gt(F0, 0): best.append(((BB**2+AA*F0).sqrt()-BB)/AA)
    return amin(best)

@lru_cache(None)
def eta_(n, j):
    r = Fr(1)
    for i in range(0, j, 2): r *= -Fr(i+1, n+i-1)
    return r
lam = lambda n, j: j*(n+j-2)
def Nj(n, j):
    r = Fr(1)
    for i in range(j): r *= 1 + Fr(2*i, n)
    return r
def frakC(n, j): return Fr(lam(n, j)**2)*eta_(n, j)**2*Fr(n)**(j-2)/factorial(j)*Nj(n, j)
def heat(P, j, cells=480):
    """lower bound I_j for int_0^1 dx/D_j(x)"""
    n = P['n']; h = j-1; terms = []
    # powers of the grid points
    lg = [None] + [A(Fr(i, cells)).log() for i in range(1, cells+1)]
    for i in range(h+1):
        ex = A(i+1-j + Fr(2*i*(i-1)-j*(j-2), n)); de = A(1+Fr(4*i, n))
        cf = comb(h, i)*Fr(factorial(h), factorial(i))*1
        pw = [None] + [(ex*g_).exp() for g_ in lg[1:]]
        qw = [None] + [((1-(de*g_).exp())/de)**(h-i) if h > i else A(1) for g_ in lg[1:]]
        terms.append((A(cf)*P['A'][i], pw, qw, Fr(i+1-j)+Fr(2*i*(i-1)-j*(j-2), n) > 0))
    tot = A(0)
    for k in range(1, cells):         # interval [k/cells,(k+1)/cells]
        s = A(0)
        for c, pw, qw, inc in terms: s += c*(pw[k+1] if inc else pw[k])*qw[k]
        tot += 1/up(s)
    return tot/cells
def Rheat(P, j):
    n = P['n']; return 2*A(frakC(n, j))/(A(n)**(j-2)*(1+A(Fr(j-2, n)))**2*heat(P, j))

# ------------------------------------------------------------------ row integrals (Appendix C)
def Bim(n, i, m, t):
    s = A(0); x = A(-Fr(3, 2)/n)
    for r in range(m+1): s += x**r*factorial(i+2*r)/(factorial(r)*A(t)**(i+2*r+1))
    return s
EXPW = [None] + [(-A(Fr(i, 64))).exp() for i in range(1, 4097)]
E64 = (A(Fr(1, 64))).exp() - 1
def rows(P):
    n, L, al, v = P['n'], P['L'], P['al'], P['v']; sn = A(n).sqrt()
    J0 = A(Fr('2.05')); H = (A(Fr(n, 60))).log() if n > 60 else A(0)
    nu, nu0 = 11+4*H, 29+6*H; l = L*(-nu/n).exp(); l0 = L*(-nu0/n).exp()
    assert lt(l, 1)
    for k in (7, 8): assert gt((S3+A(k-2).sqrt())**2, 3*(l**2+J0**2))
    assert lt(2*kappa(n-1)/kappa(n)*A(Fr(n, n+2))**A(Fr(n, 2)), A(Fr('.31'))*sn)
    assert lt(al*(1+A(Fr(2, n)))*(n+1)/2, 2*n)
    t = Fr('1.32')
    while not (gt(Bim(n, 0, 15, t), 0) and gt(Bim(n, 2, 15, t), B1*Bim(n, 0, 14, t))): t -= Fr(1, 100); assert t > 0
    B0 = Bim(n, 0, 15, t); T = A(t); out = {}
    fac = (1+(A(Fr(3, 2)).exp()-A(Fr(5, 2)))*v)*(A(Fr(3, 2))*(l**2-1)).exp()/(l*B0)
    ys = [None]; c = 1/(T*T*n*l**2*4096)
    # y_i = (w_i/(t sqrt n))^2/l^2 , w_i = i/64
    g7 = A(0); g8 = A(0)
    for i in range(1, 4097):
        y = c*(i*i); r = y/(1+y); g8t = EXPW[i]*y*r**3; g8 += g8t; g7 += EXPW[i]*y*r**2*r.sqrt()
    tail = (-A(64)).exp()*(64**2+128+2)/(T*T*n*l**2)
    for k, s in ((7, g7), (8, g8)):
        one = fac/T*(E64*s + tail)
        G = A(0)
        for i in range(1, 161):
            y = (J0*A(Fr(i, 160)))**2/l**2; r = y/(1+y); G += y*(r**3 if k == 8 else r**2*r.sqrt())
        G = G*J0/160
        two = A(Fr('.31'))*(n-1)*sn*(-nu).exp()/l**2*A(Fr(1, n-k-2)-Fr(1, n-1))*G
        three = factorial(k)*(al/(2*n))**A(Fr(k, 2))/(J0**(k-2)*l0**3) + 4*n*n*(n-1)*(-nu0).exp()/((n-4)*l0**4)
        out[k] = one+two+three
    return out

def tail(P):
    n = P['n']; k = 8; T = A(15).exp(); Dk = A((n-4)*k*Fr(comb(k, k//2), 2**k)); tr = rows(P)
    lg = (1+T).log(); u = ((1+T)*lg - T)/T**2; p = -(lg/T**2 - 2*((1+T)*lg-T)/T**3)
    rest = u-(1+T)*p; assert gt(p, 0) and gt(rest, 0)
    Rk = (p*n*Dk*tr[8] + rest*n*(1+lam(n, 8))*A(eta_(n, 8))**2)/u**2
    return Dk*tr[7], Rk, tr

def frac_up(n, i): return Fr((i+1)**2*(n+i-2), (n+2*i-2)*(1+lam(n, i)))

def constants(n, a_):
    P = position(n, a_); moments(P); recursion(P, 3)
    R4 = Rheat(P, 4); m4 = a_*R4*n*n/A(frakC(n, 4)); recursion(P, 4, m4); recursion(P, 5); R6 = Rheat(P, 6)
    me = cubic_direction(P)
    d3 = A((3*eta_(n, 2))**2/6*Nj(n, 3))*me**2
    d5 = A((5*eta_(n, 4))**2/120*Nj(n, 5))*P['A'][5]
    d7, R8, tr = tail(P)
    u4 = n*(1+lam(n, 4))*R4/lam(n, 4)**2; u6 = n*(1+lam(n, 6))*R6/lam(n, 6)**2
    p4, p6 = A(frac_up(n, 4)), A(frac_up(n, 6))
    e3, e5, e7 = (1-p4)*u4, p4*u4+(1-p6)*u6, p6*u6+R8
    zp = P['zp']
    U0 = (zp**2+2*zp+3)/(2*n)*(n*n*R4/lam(n, 4)**2 + n*n*R6/lam(n, 6)**2 + n*R8/(1+lam(n, 8)))
    P.update(d={3: up(d3), 5: up(d5), 7: up(d7)}, e={3: up(e3), 5: up(e5), 7: up(e7)}, U0=up(U0), me=me, T=tr, R4=R4, R6=R6, R8=R8, a=a_)
    return P
def Cl(P, la, rs):
    la = A(la); rs = A(rs)
    c = {j: A(Fr('.8'))/(j*(1-la)-A(Fr('1.6'))*la) for j in (3, 5, 7)}
    ds = up(sum((c[j]*P['d'][j] for j in c), A(0)))
    f = [rs**2 - ell(rs)/ds]
    if lt(8*ds, 1): x = 2/(1+(1-8*ds).sqrt()); f.append(x**2 - ell(x)/ds)
    elif not gt(8*ds, 1): raise ArithmeticError('d* near 1/8')
    F = arb(max(x.upper() for x in f))
    return P['U0'] + F*sum((c[j]*P['e'][j] for j in c), A(0)), ds
def contact(P):
    n = P['n']; ch = A(Fr(n-1, 2)).gamma()**2/(A(Fr(n, 2)).gamma()*A(Fr(n-2, 2)).gamma())
    cs = (ch/(1-A(Fr(1, n))).sqrt())**(n-1); assert lt(cs, 1) and gt(n-2, 3*P['zp']**2)
    best = None
    for i in range(178, 601):
        rs = Fr(i, 100); C0, _ = Cl(P, 0, rs)
        if gt((cs*A(rs)/PI.sqrt()).log(), P['a']*C0): best = rs; break
    return best, cs
def solve(n):
    a_ = up(astar(n, dn(n))); P = constants(n, a_); rs, cs = contact(P)
    if rs is None: return P, None, None, None
    best = None
    for i in range(12, 110):
        la = Fr(i, 200); C, _ = Cl(P, la, rs); r = C/A(la)
        if best is None or r.upper() < best[1].upper(): best = (i, r)
    return P, rs, best[0], up(best[1])

if __name__ == "__main__":
    n0, n1 = int(sys.argv[1]), int(sys.argv[2]); f = open(sys.argv[3], 'w'); bad = []
    f.write("# Curated by Paata Ivanisvili\nn,a_star,r_star,200*lambda,C/lambda,L_ent,a_star*C/lambda,ok\n")
    for n in range(n0, n1+1):
        P, rs, i, r = solve(n)
        if rs is None: ok = False; f.write("%d,no contact\n" % n)
        else:
            tgt = Lent(n)
            ok = lt(P['a']*r, '3.20') if n <= 52 else lt(r, tgt-A(Fr('.12')))
            f.write("%d,%s,%s,%d,%s,%s,%s,%s\n" % (n, P['a'].str(6, radius=False), float(rs), i, r.str(6, radius=False), tgt.str(6, radius=False), (P['a']*r).str(6, radius=False), ok))
        f.flush()
        if not ok: bad.append(n)
        if n <= 60 or n % 50 == 0 or not ok:
            print(n, 'OK' if ok else 'FAIL', 'r*=', rs and float(rs), '200la=', i, 'C/la=', r and r.str(6, radius=False), 'Lent=', Lent(n).str(6, radius=False), 'a*C/la=', r and (P['a']*r).str(6, radius=False), flush=True)
    print('failures:', bad)
