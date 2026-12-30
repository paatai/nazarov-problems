# Curated by Paata Ivanisvili
"""Floating point test that the TEXT (main.tex: Sections 2-8, Appendix A) describes the data correctly.  Written from the text only; no function of the two verifiers is used.  Not a proof.
For a certificate it evaluates: (G) at the four vertices (tolerance 1e-4, because the certificates often have equality there and the programs round R outward), (C2) for even j<=60, (C3) with the field sg, (C4) at points of every segment.     usage: python3 check_text.py file.jsonl[.xz] [k]     (every k-th sdp record)"""
import sys, json, lzma, math
from fractions import Fraction
import numpy as np
from scipy.special import betainc, gammaln, beta as Beta
from scipy.optimize import brentq
from scipy.integrate import quad
from mpmath import mp, mpf
mp.dps = 40
def fl(s): q = Fraction(s); return mpf(q.numerator)/q.denominator          # the multipliers are used with 40 digits (cancellation), the constants of the box in double precision
lg = math.lgamma
def mineig(S):
    d = [mp.sqrt(max(S[i, i], mpf(10)**-300)) for i in range(len(S))]; return float(np.linalg.eigvalsh(np.array([[float(S[i, j]/(d[i]*d[j])) for j in range(len(S))] for i in range(len(S))]))[0]) if all(S[i, i] > 0 for i in range(len(S))) else -99.
def poch(a, k): return math.exp(lg(a+k)-lg(a))
class Box:
    def __init__(s, n, box, io, c):
        s.n = n; m = s.m = n-1; s.C0, s.C1, s.s0, s.s1 = box; s.a0 = math.exp(lg((n+1)/2)-lg(n/2+1))*math.sqrt(math.pi)/2; s.ln = (n+1)/(n+3)
        s.r = s.s0*s.lam(s.C0)[0]; s.R = s.s1*s.lam(s.C1)[1]; s.i0 = max(1/(s.C1*s.s1), io[0]); s.i1 = min(1, s.C0**(-m/n), s.C1**(1/n), io[1]); s.g = (s.s0**2/s.C1, s.s1**2/s.C0); s.D = (s.s0**4/(s.C1*s.s1**2), s.ln*(n+c)/(n+2)*s.s1**2/s.C0); s.fk = {}
    def lam(s, C):
        n, m = s.n, s.m; Y = min(1, s.a0/C); k = brentq(lambda k: (1-(1-k)**n)/(n*k)-Y, 1e-9, 1) if Y < 1 else 0; I = quad(lambda v: v*v*(1-k*v)**m, 0, 1)[0]; b = (n*Y-1)/m; J = b**3/3+(1-b)*(b*b/n+2*b*(1-b)/(n*(n+1))+2*(1-b)**2/(n*(n+1)*(n+2)))
        return math.sqrt(Y/((n+2)*I)), math.sqrt(Y/((n+2)*J))
    def F(s, k, x):                                      # (Fk): running maximum over the model densities
        if k not in s.fk:
            n = s.n; y0 = s.a0/s.C1; I = lambda j, e: sum(math.comb(i+j, j)*e**i for i in range(n))/(n*math.comb(n+j, j)); es = brentq(lambda e: I(0, e)-y0, 0, 1); T = []
            for e in np.linspace(0, es, 1500):
                a = max(0, (y0-I(0, e))/(1-I(0, e))); L = [I(l, e) for l in range(2*k+1)]; J = lambda j: a**(j+1)/(j+1)+sum(math.comb(j, l)*a**(j-l)*(1-a)**(l+1)*L[l] for l in range(j+1)); W2 = y0/((n+2)*J(2)); T.append((math.sqrt(W2), poch(n/2+1, k)/poch(.5, k)*W2**k*J(2*k)/y0))
            T = np.array(T); s.fk[k] = (T[:, 0], np.maximum.accumulate(T[:, 1]))
        W, M = s.fk[k]; w = 1/(s.s1*x); i = np.searchsorted(-W, -w, side='right')-1; return M[max(i, 0)]
def zonal(n, z, J):
    P = [1., z]
    for j in range(1, J): P.append(((2*j+n-2)*z*P[j]-j*P[j-1])/(j+n-2))
    return P
def beta0(b):
    E = math.log(b.s0)+math.log(b.C1)/b.n; best = b.s0*(1-.35*E)
    for a, c in ((3.2, 0), (2.248888, .01164), (1.4593433, .049138), (1.1307598, .074723), (.6137284, .12409), (0, .2)):
        psi = lambda d: d+.5*math.log(1+(a*d+c)/3)-E
        if psi(0) <= 0: best = max(best, b.C1**(-1/b.n)*math.exp(brentq(psi, 0, 2)))
    return best
def apriori(b):
    n, m = b.n, b.m; S = b.s1*b.i0**(-1/m); A = min(b.i0**(-n/m)/b.C0, S); P = (n+4)/5; M = 6*(n+1)*A*S**4/(n*(n+2)*(n+3)); best = 9.; rr = np.concatenate([np.linspace(.3, 1-1e-3, 900), np.linspace(1+1e-3, 3, 900)])
    for xi in (.6, .7, .8, .9, 1):                       # smallest lambda with (pair): linear in lambda
        lhs = rr**(n-6)*(1-xi*rr**3)**2-rr**m*(1-xi)**2-(5*(1-xi)**2+6*xi*(1-xi))/m*(1-rr**m); den = rr**m*(rr-1)+(1-rr**m)/m; lam = max(np.max(lhs/den), xi*xi); best = min(best, lam*(A-1)+(1-xi)**2)
    d2 = 8*(n+4)*A*S**4/(n*(n+2)**2)*best; gn = Beta(.5, (n-1)/2)/Beta(.5, (n-2)/2); el = lambda q: ((n-4.5)*(q**3+2*q*q)+(n-4)*(2*q+1))/(1+q)**2
    H = (quad(lambda z: z**4*(1-z*z)**((n-3-3*P)/2)*el(math.sqrt(1-z*z))**P, -1, 1)[0]/Beta(.5, (n-1)/2))**(1/P); G = gn*(-1+(n-4.5)*(1/n+d2)+M**(1-1/P)*H); V = n*(n+2)/(2*m*m)*d2+G/(4*(n+2)); return b.i1**2*V, b.i1**2*G, b.i1**2*n*(n+2)*d2/2
def cap(n, b): p = betainc((n-1)/2, .5, math.sin(min(b, math.pi))**2)/2; return 1. if b >= math.pi else p if b <= math.pi/2 else 1-p
def test(c, report=False):
    n = c['n']; box = [float(fl(z)) for z in c['box']]; b = Box(n, box, [float(fl(z)) for z in c.get('iota', ['0', '2'])], float(fl(c.get('ce', 8)))); m = b.m; r, R = b.r, b.R; C0, C1, s0, s1 = box; ln = b.ln; kn = np.array([fl(z) for z in c['kn']]); N = len(kn)-1; i0 = fl(c['i0']); p = {k: ([fl(z) for z in v] if isinstance(v, list) else fl(v)) for k, v in c['p'].items()}
    X = c.get('xf', []); M = len(X); nm = ['1', 'X', 'g', 'D', 'd', 't', 'Y', 'z']+['e%d' % a for a in range(M)]; ix = {k: i for i, k in enumerate(nm)}; cc = np.zeros((8+M, 8+M), dtype=object)
    def put(a, bb, v): cc[ix[a], ix[bb]] = cc[ix[bb], ix[a]] = v
    P = lambda k: p.get(k, 0.)
    for a, bb, v in (('1', '1', P('k0')), ('1', 'X', P('h1')/2), ('1', 'd', P('k')/2), ('1', 't', P('l')/2), ('1', 'g', P('bg')/2), ('1', 'D', P('bD')/2), ('X', 'X', P('a1')), ('X', 'd', P('a2')/2), ('X', 't', P('a3')/2), ('d', 'd', -P('a4')), ('d', 't', P('a5')/2), ('t', 't', -P('a6')), ('Y', 'Y', -P('G')), ('1', 'Y', P('P0')), ('g', 'Y', P('J')), ('X', 'Y', P('P')), ('d', 'Y', P('Qd')), ('t', 'Y', P('Qt')), ('D', 'Y', P('DY')), ('X', 'g', P('U0')), ('d', 'g', P('Ud')), ('t', 'g', P('Ut')), ('g', 'g', P('Bg')), ('X', 'D', P('DX')), ('d', 'D', P('Dd')), ('t', 'D', P('Dt')), ('g', 'D', P('Dg')), ('D', 'D', P('DD'))): put(a, bb, v)
    K = {k: fl(v) for k, v in c.get('kap', {}).items()}; put('1', 'z', K.get('k1', 0)/2); put('z', 'z', K.get('kk', 0)); [put('z', a, K.get(k, 0)) for a, k in (('X', 'kX'), ('g', 'kG'), ('D', 'kD'), ('d', 'kd'), ('t', 'kt'), ('Y', 'kY'))]
    for a, z in enumerate(c.get('xm', [])):
        z = {k: fl(v) for k, v in z.items()}; e = 'e%d' % a; put(e, e, z.get('ee', 0)); put('1', e, z.get('e1', 0)/2); [put(e, q, z.get(k, 0)) for q, k in (('X', 'eX'), ('g', 'eG'), ('D', 'eD'), ('d', 'ed'), ('t', 'et'), ('Y', 'eY'), ('z', 'ek'))]; [put(e, 'e%d' % l, z.get('x%d' % l, 0)) for l in range(a)]
    dim = 3+M; Bk = {}; add = lambda k, A: Bk.__setitem__(k, Bk.get(k, np.zeros((dim, dim)))+A); T3 = lambda v: np.array([[v[0], v[1], v[3]], [v[1], v[2], v[4]], [v[3], v[4], v[5]]])
    def pad(A): Z = np.zeros((dim, dim), dtype=object); Z[:len(A), :len(A)] = A; return Z
    add(2, pad(T3([P(k) for k in ('Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD')]))); [add(int(k), pad(T3([fl(z) for z in v]))) for k, v in c.get('Bk', {}).items()]; [add(int(k), np.array([[fl(z) for z in q] for q in v])) for k, v in c.get('BE', {}).items()]
    def W(name):                                           # (vector c_W, constant) of a function in the list (Wlist)
        v = np.zeros(dim); k0 = 0.
        if name in 'fgD': v['fgD'.index(name)] = 1
        elif name == 'gr': v[1], v[0] = 1, -r**3
        elif name == 'fR': v[0], v[1] = 1, -R**-3
        elif name == 'Dr': v[2], v[1] = 1, -r*r/s1**2
        elif name == 'gR': v[1], v[2] = 1, -s1**2/R**2
        elif name[0] == 'T': h = float(name[1:]); v[1], v[0], k0 = 1, -(n+2)/m*h**3, 3/m*h**(n+2)
        elif name[0] == 'e': v[3+int(name[1:])] = 1
        elif name[0] == 'r': v[0], v[3+int(name[1:])] = 1, -1
        else: raise ValueError(name)
        return v, k0
    lat = [(W(a), W(q), fl(xi), fl(w)) for a, q, xi, w in c.get('lat', [])]; wu = [(W(a), fl(w)) for a, w in c.get('wu', [])]; tau = [P('tau'), P('taug'), P('tauD')]; vV, vG, vY, vD = (fl(c.get(k, 0)) for k in ('vV', 'vG', 'vY', 'vD')); V1a, G1, Y1 = apriori(b); V1 = fl(c['V1']) if 'V1' in c and not c.get('V1ap') else V1a
    QD = (24.48 if c.get('new') else 28.223)*n*n*(n+2)*(n+4)*(n+6)/24*((n+1)*s1**2/(n*(n+2)*(n+3)*C0))**2; w = [P('W%d' % i) for i in range(1, 5)]; q0 = fl(c['q']); vm = bool(c.get('vm')); od = lambda a, q: (np.outer(a, q)+np.outer(q, a))/2; ef, eg, eD = np.eye(dim)[:3]; lamk = lambda k, j: 0. if j > 2*k else math.prod((2*k-2*a)/(n+2*k+2*a) for a in range(j//2)); r_ = {0: 1.}
    for j in range(0, 80, 2): r_[j+2] = -(j+1)/(j+n-1)*r_[j]
    PJ = {xi: zonal(n, xi, 62) for _, _, xi, _ in lat}; res = {}
    # (C2)
    worst = 9
    for j in range(2, 62, 2):
        rj, tj = r_[j], -j*(j+n-2)*r_[j]; Tj = np.zeros((8+M, dim)); Tj[1, 0] = Tj[2, 1] = Tj[3, 2] = 1; Tj[4, 0] = rj; Tj[5, 0] = tj; Tj[6, 0] = j == 2; [Tj.__setitem__((8+a, 3+a), 1) for a in range(M)]
        S = Tj.T @ cc @ Tj+sum(lamk(k, j)*A for k, A in Bk.items())+lamk(2, j)*sum((x*od(a[0], eD) for a, x in wu), np.zeros((dim, dim)))-sum((x*PJ[xi][j]*od(a[0], q[0]) for a, q, xi, x in lat), np.zeros((dim, dim)))-tj*od(tau[0]*ef+tau[1]*eg+tau[2]*eD, ef)+(vV*rj**2-vG*tj*rj)*od(ef, ef)-q0*(rj**2 if vm else 0 if c.get('gm') else 1)*od(ef, ef)
        if j == 2: S = S+(vY-4*ln*s1**4/C0*P('p22'))*od(ef, ef); S = np.delete(np.delete(S, 1, 0), 1, 1)
        if j == 4: S = S+vD*od(eD, eD)
        worst = min(worst, mineig(S))
    res['C2'] = worst
    # (C3): variables (1, zeta, <g>, <D>, <E_a>)
    q = 4+M; mu = np.zeros((8+M, q)); mu[0, 0] = mu[1, 1] = mu[2, 2] = mu[3, 3] = mu[4, 1] = mu[7, 1] = 1; muV = np.zeros((dim, q)); muV[0, :2] = i0, 1; muV[1, 2] = muV[2, 3] = 1
    for a in range(M): mu[8+a, 4+a] = 1; muV[3+a, 4+a] = 1
    lin = lambda a: a[0] @ muV+a[1]*np.eye(q)[0]; O = mu.T @ cc @ mu+sum(muV.T @ A @ muV for A in Bk.values())+sum((x*od(lin(a), muV[2]) for a, x in wu), np.zeros((q, q)))-sum((x*od(lin(a), lin(g_)) for a, g_, xi, x in lat), np.zeros((q, q))); O[0, 0] -= vV*V1+vG*G1+vY*Y1+vD*QD+fl(c['a'])
    one = np.eye(q); Lf = {'1': one[0], 'k-': one[1]+(i0-b.i0)*one[0], 'k+': -one[1]+(b.i1-i0)*one[0], 'g-': one[2]-b.g[0]*one[0], 'g+': b.g[1]*one[0]-one[2], 'D-': one[3]-b.D[0]*one[0], 'D+': b.D[1]*one[0]-one[3]}
    U = lambda k, x: s1**2/C0*b.F(k, float(x)); segR = kn[1:]
    for a, e in enumerate(X):
        let = 'abcdhijlmnopq'[a]; lo, hi = (0, None) if e[0] == 's' else (s0**(2*e[1])/(C1*s1**(2*e[1]-2)), max(U(e[1], x) for x in segR)); Lf[let+'-'] = one[4+a]-lo*one[0]; Lf[let+'+'] = one[1]+i0*one[0]-one[4+a] if hi is None else hi*one[0]-one[4+a]
    for l1, l2, x in c['sg']: O = O-fl(x)*od(Lf[l1], Lf[l2])
    res['C3'] = mineig(O)
    # (G)
    psi, chi = np.array(p['psi']), np.array(p['y1']); Nx = np.array(p['N']) if isinstance(p.get('N'), list) else np.full(N+1, p.get('N', p.get('M'))); h = np.diff(kn); A = p['bb']+np.diff(chi)/h+np.array(p['H']); cg = np.array(p['eta'])+p['bb']-np.diff(psi)/h; dN = np.diff(Nx)/h; res['G'] = min(4*A[i]*Nx[k]-(cg[i]-dN[i]*(y-i0))**2 for i in range(N) for k in (i, i+1) for y in (1/R, kn[k]))/max(np.max(A*Nx[1:]), 1e-300); res['A'] = min(A)
    # (C4): value of B-Q-S at x in segment i as a function of (d,t,Y,zeta); quadratic form by polarisation
    b0 = beta0(b); four = lambda v, i, u: v[2*i]*(1-u)+v[2*i+1]*u; TR = []
    for y0, x in c.get('tr', []):
        y0, x = fl(y0), fl(x); k = max(3, 2*R*y0+(R*y0)**2); LL = []
        for z in kn[:-1]: w1 = z/y0; a = min(w1-1, 1/mpf(k)); LL.append(0 if w1 <= 1 else 1-1/(w1*w1*(1-2*a+k*a*a)))
        TR.append((y0, x, k, LL))
    T2 = []
    for k, ys, x in c.get('t2', []): k = int(k); ys, x = fl(ys), fl(x); u = np.linspace(1/R, float(kn[k]), 4000); T2.append((k, ys, x, max(0, np.max(((float(kn[k])/u)**2-1)/(u-float(ys))**2)) if 1/R < kn[k] else 0))
    CP = []
    for k, b1, x in c.get('cap', []):                      # gamma = E(b1)/C(b1), e(d)=(iota_- - x_k/cos d)_+^2
        k = int(k); b1, x = float(fl(b1)), fl(x); xk = float(kn[k])
        if x and b.i0 > xk: d = np.linspace(0, math.acos(xk/b.i0), 1500); e = np.maximum(b.i0-xk/np.cos(d), 0)**2; CP.append((k, x, sum((e[l]-e[l+1])*cap(n, b1+(d[l]+d[l+1])/2) for l in range(len(d)-1))/cap(n, b1)))
    PB = [(fl(e), C0**(1/n) if y0 == 'L' else fl(y0), fl(al), fl(x)) for e, y0, al, x in c.get('pb', []) if fl(x)]; z1, z2 = b.i0-i0, b.i1-i0; worst = 9; ks = [fl(z) for z in c['ks']] if 'ks' in c else None; kst = max([2]+[e[1] for e in X if e[0] == 'D'])
    Uv = {k: [U(k, z) for z in kn] for k in Bk if np.any(Bk[k])}; Uv.setdefault(2, [U(2, z) for z in kn])
    for i in range(N):
        maj = {}
        for k in Uv:                                       # upper bound of U_k on the segment: right end or affine majorant (Remark on F_k)
            if c.get('ul'): z = np.linspace(float(kn[i]), float(kn[i+1]), 13); v = np.array([U(k, q_) for q_ in z]); c1 = (v[12]-v[0])/(z[12]-z[0]); c0 = np.max(v[1:]-c1*z[:-1]); maj[k] = (c0, c1)
            else: maj[k] = (Uv[k][i+1], 0.)
        for u in (mpf(0), mpf(1)/2):
            x = kn[i]*(1-u)+kn[i+1]*u; rho = 1/x; f, q_, g, D, r4 = rho**m, rho**n, rho**(n+2), rho**(n+4)/s1**2, rho**(n+4); E_ = []
            for e in X: E_.append(rho**(n+2*e[1])/s1**(2*e[1]-2) if e[0] == 'D' else f*(1. if i+1 <= e[1] else 0. if i >= e[2] else (kn[e[2]]-x)/(kn[e[2]]-kn[e[1]])))
            V = np.array([f, g, D]+E_); Uk = {k: mpf(a)+mpf(q1)*x for k, (a, q1) in maj.items()}; lp = lambda v: v[i]*(1-u)+v[i+1]*u; s2 = (s0*s0+s1*s1)*g-s0*s0*s1*s1*q_; ce = fl(c.get('ce', 8))
            const = w[0]*(q_-1/C1)+w[1]*(1/C0-q_)+w[2]*(g-s0*s0*q_)+w[3]*(s1*s1*q_-g)+P('p11')*(ln*(n+8)/(n+2)*s2-r4)+fl(c.get('pe', 0))*(ln*(n+ce)/(n+2)*s2-r4)+sum(Uk[k]*s1**(2*k-2)*x**(n+2*k)*(V @ A @ V) for k, A in Bk.items() if np.any(A))+sum(y_*(a[0] @ V+a[1])*Uk[2] for a, y_ in wu)+sum(y_*q_*(1-2*b0*kn[k]+(1 if i < k else (kn[k]/x)**2)) for k, ys, y_, k2 in T2)-sum(y_*gam for k, y_, gam in CP if i < k)
            def E(d, t, Y, z):
                y = i0+d; Ph = np.array([1, f-i0, g, D, d, t, Y, z]+E_); B = p['eta'][i]*y*(x-y)+lp(psi)*t+lp(Nx)*d*t-p['H'][i]*(r**-2-x*x)-m*x*(lp(chi)+p['bb']*(x-y)); S = four(p['la'], i, u)*(x-y)+four(p['ga'], i, u)*(y-1/R)*(x-y)+four(p['be'], i, u)*((n-3+2*R*R*x*x)*y-t)+(four(ks, i, u)*(z-z1)*(z2-z) if ks else 0); Q = Ph @ cc @ Ph+const-2*P('p12')*r4*Y-P('p22')*r4*Y*Y
                for y0, x_, k, LL in TR: zz = y/y0-1; Q += x_*(1-2*zz+k*zz*zz+1-C0*q_*LL[i]-2*b0*y0)
                for k, ys, y_, k2 in T2: Q += y_*k2/C0*(y-ys)**2
                for k, y_, gam in CP: Q += y_*d*d
                for e, y0, al, y_ in PB: zz = y/y0-1; bs = min(1, 1/(R*y0))**4; La = math.log((1+e)/e)-1/(1+e); Pp = max(0, math.log(C0)-n*math.log(y0)); Q += y_*(La*t*t/y0**2+((n-2)*La-1)*zz*t/y0+(4*n+16/bs+Pp/al)*zz*zz+(n/(1+e)-2*Pp)*zz+n*e/(1+e)*(x/y0-1)-Pp*(1-al))
                if c.get('gm'): Q += q0*(.5*m*m*q_*(1-x)**2 if kn[i+1] <= 1 else (f-1)**2)
                return B-Q-S
            I4 = np.eye(4); c0 = E(0, 0, 0, 0); F5 = np.zeros((5, 5), dtype=object); F5[0, 0] = c0; ep = [E(*I4[l]) for l in range(4)]; em = [E(*-I4[l]) for l in range(4)]
            for l in range(4): F5[0, l+1] = F5[l+1, 0] = (ep[l]-em[l])/4; F5[l+1, l+1] = (ep[l]+em[l])/2-c0
            for l in range(4):
                for k in range(l): F5[l+1, k+1] = F5[k+1, l+1] = (E(*(I4[l]+I4[k]))-ep[l]-ep[k]+c0)/2
            if not ks and not K: F5 = F5[:4, :4]
            worst = min(worst, mineig(F5))
    res['C4'] = worst; return res
if __name__ == '__main__':
    fn = sys.argv[1]; st = int(sys.argv[2]) if len(sys.argv) > 2 else 1; R_ = [json.loads(z) for z in (lzma.open(fn, 'rt') if fn.endswith('.xz') else open(fn)) if z.strip()]; S_ = [c for c in R_ if c['type'] == 'sdp'][::st]+[dict(q, type='ball') for c in R_ if c['type'] == 'ball' for q in c.get('passes', [c])[:1] if 'rR' not in q]; bad = 0
    for c in S_:
        try: r = test(c)
        except (ValueError, ZeroDivisionError) as e: print('   box empty or not testable:', c['box'], str(e)[:60]); continue
        ok = r['C2'] > -1e-6 and r['C3'] > -1e-6 and r['G'] > -1e-4 and r['A'] > -1e-9 and r['C4'] > -1e-6; bad += not ok; print('n=%d' % c['n'], c['type'], c['box'], {k: float('%.2g' % v) for k, v in r.items()}, 'ok' if ok else '<<<<<< NOT OK', flush=True)
    print('tested %d, not ok %d' % (len(S_), bad))
