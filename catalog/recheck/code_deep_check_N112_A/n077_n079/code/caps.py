# Curated by Paata Ivanisvili
"""One-sided estimate, caps and suffix masses mu(E_r) (SYSTEM.md, Section 13); rows of the transport step (Section 3)."""
import math, itertools
import numpy as np
from flint import arb, fmpq
from entry import up, lo, amin, amax, Q as D, f
import algebra as al
from algebra import add, tri, quad, dj, rj, ell
from model import comb, scale
from even import even_range
LAM = '0.9'

def cj(j, n):
    return rj(n, 14)[j]*dj(n, j)/(math.factorial(j)*fmpq(n)**(j//2))
def z3(j, k, l, n):
    """<z_j z_k z_l>/a as linear form"""
    t = tri(j, k, l)
    if not t: return {}
    a, b, c = (j+k-l)//2, (j+l-k)//2, (k+l-j)//2
    cnt = fmpq(math.factorial(j)*math.factorial(k)*math.factorial(l), math.factorial(a)*math.factorial(b)*math.factorial(c))
    return scale(t, cj(j, n)*cj(k, n)*cj(l, n)*cnt/dj(n, (j+k+l)//2))
def z4(js, n):
    out = {}; s = sum(js)//2; c = fmpq(1)
    for j in js: c *= cj(j, n)
    for m, cnt in al.pairings(tuple(js)):
        add(out, {quad(js, m): fmpq(1)}, c*cnt/dj(n, s))
    return out

class OneSided:
    """rows u_+ >= .038 P/a (2<(Y'+lam)B>-<B^2>), B=tau (h+Z')^2, Z'=(z_4+alpha z_6)/Omega"""
    def __init__(self, m, lam=LAM):
        self.m = m; d = m.d; n = m.n; self.n = n; N = arb(n)
        self.k = D('.038')*d.P; self.Om = self.k.sqrt()/N; self.lam = D(lam); self.c = {}
        lamj = lambda j: fmpq(ell(j, n), n)
        w = lambda j: ({('e', j): d.woe[j]} if j <= 12 else {'w14': fmpq(1)})
        self.v = lambda j: scale(w(j), 1/lamj(j)**2)
        assert bool(m.Vmax+self.k*self.lam**2/d.Q < 10)      # bound of the coordinate u_+ (main.tex l. 3405)
        m.setvar('up', 10); m.scalar('up>=0', {'up': arb(1)})
        self.m0 = 1-self.lam*self.Om
        self.obj = comb((1, m.V), (self.k*self.lam**2, {'zeta': arb(1)}), (-1, {'up': arb(1)}))
    def parts(self, alpha):
        if alpha in self.c: return self.c[alpha]
        n = self.n; N = arb(n); a_ = {4: fmpq(1), 6: alpha}; ids = (4, 6) if alpha != 0 else (4,)
        YZ = comb((1, self.v(4)), (alpha, self.v(6))); ZZ = comb((1, self.v(4)), (alpha**2, self.v(6)))
        YZZ = {}; ZZZ = {}
        for i in ids:
            for j in ids:
                for l in (4, 6, 8, 10, 12):
                    if l <= i+j: add(YZZ, z3(l, i, j, n), a_[i]*a_[j])
                for l in ids: add(ZZZ, z3(l, i, j, n), a_[i]*a_[j]*a_[l])
        Z4 = {}
        for t in itertools.product(ids, repeat=4):
            c = fmpq(1)
            for i in t: c *= a_[i]
            add(Z4, z4(t, n), c)
        r = dict(YZ=YZ, ZZ=ZZ, YZZ=scale(YZZ, N**2/self.Om), ZZZ=scale(ZZZ, N**2/self.Om), Z4=scale(Z4, N**2/self.Om**2))
        self.c[alpha] = r; return r
    def lin(self, h, alpha):
        """L, M with .038P/a(2<(Y'+lam)B>-<B^2>) = tau L - tau^2 M"""
        p = self.parts(alpha); h = arb(h)
        k = {'zeta': self.k}
        L = comb((4*h, p['YZ']), (2, p['YZZ']), (2*self.lam*h*h, k), (2*self.lam, p['ZZ']))
        M = comb((h**4, k), (6*h*h, p['ZZ']), (4*h, p['ZZZ']), (1, p['Z4']))
        return L, M
    def row(self, h, tau, alpha):
        L, M = self.lin(h, alpha); assert tau >= 0; tau = arb(tau)      # the row is used with B=tau(h+Z')^2>=0
        self.m.scalar('oneside h=%.3f tau=%.3f al=%s' % (h, float(tau), alpha), comb((1, {'up': arb(1)}), (-tau, L), (tau**2, M)))

def capC(n, b, pihalf):
    """normalised measure of a cap of angular radius b"""
    x = b.sin()**2; a_ = arb(n-1)/2; h = arb(1)/2
    I = x.beta_lower(a_, h, regularized=True)
    return I/2 if bool(b < pihalf) else 1-I/2

def cap_measures(n, P, Q, L, m0, u, vminus, radii, steps=314, h=None):
    """upper bounds c_i of sigma{t>=r_i} for a radial list; own step h=.005"""
    N = arb(n); h = arb(fmpq(5, 1000)) if h is None else h; pih = arb.pi()/2
    cp = (((u-1)*(Q if bool(u < 1) else P))/N).exp()
    rhs = up(P*vminus/(N**2*m0**2))
    # tabulate C on the grid multiples of h
    Cg = [capC(n, h*i, pih) for i in range(0, steps+1)]
    out = []
    for r in radii:
        es = up(cp/(r*m0))
        if not bool(es < 1): out.append(arb(1)); continue
        ph = []
        for i in range(0, steps+1):
            c = (h*i).cos()
            v = 1-es/c if bool(c > es) else arb(0)
            if not bool(v > 0): break
            ph.append(lo(v)**2)
        # smallest b=h*j with lower bound of the sum > rhs
        def ok(j):
            s = ph[0]*Cg[j]
            for i in range(1, len(ph)):
                if j+i > steps: break
                s += ph[i]*(Cg[j+i]-Cg[j+i-1])
            return bool(s > rhs)
        a, b = 0, steps
        if not ok(b): out.append(arb(1)); continue
        while b-a > 1:
            q = (a+b)//2
            if ok(q): b = q
            else: a = q
        out.append(up(Cg[b]))
    return out

def suffix_masses(n, L, radii, c):
    """mu(t>=r_i) <= L^-n [r_i^{n-1} c_i + sum_{j>=i} c_j (r_{j+1}^{n-1}-r_j^{n-1})]"""
    k = len(radii); out = [None]*k; acc = arb(0)
    for i in range(k-1, -1, -1):
        if i < k-1: acc += c[i]*(radii[i+1]**(n-1)-radii[i]**(n-1))
        out[i] = amin(arb(1), (radii[i]**(n-1)*c[i]+acc)/L**n)
    return out

_C = {}
def ctab(n, k):
    """C(i/k), i=0..floor(1.57 k): balls and floats"""
    if (n, k) not in _C:
        pih = arb.pi()/2; T = [capC(n, arb(fmpq(i, k)), pih) if i else arb(0) for i in range(0, int(1.57*k)+1)]; _C[(n, k)] = (T, np.array([float(x.mid()) for x in T]))
    return _C[(n, k)]
def cap_bounds(n, P, Q, L, m0, u, vminus, radii, k=500):
    """upper bounds of sigma{t>=r} for rational radii, as cap_measures with the angle step 1/k. The candidate is found in floats, the strict inequality (13.2) is proved in balls."""
    N = arb(n); T, Tf = ctab(n, k); cp = (((u-1)*(Q if bool(u < 1) else P))/N).exp(); rhs = up(P*amax(vminus, 0)/(N**2*m0**2)); rf = float(rhs.upper()); S = len(T)-1
    cs = np.cos(np.arange(S+1)/k); out = []
    for r in radii:
        es = up(cp/(arb(r)*m0))
        if not bool(es < 1): out.append(arb(1)); continue
        ef = float(es.mid()); m = int(np.searchsorted(-cs, -ef)); w = (1-ef/cs[:m])**2
        def val(j):
            i1 = min(m-1, S-j); return w[0]*Tf[j]+float(np.dot(w[1:i1+1], Tf[j+1:j+i1+1]-Tf[j:j+i1]))
        a, b = 0, S
        if val(b) <= rf: out.append(arb(1)); continue
        while b-a > 1:
            q = (a+b)//2
            if val(q) > rf: b = q
            else: a = q
        ok = None
        for j in (b, b+1, b+2):
            if j > S: break
            s = lo(1-es)**2*T[j]
            for i in range(1, m):
                if j+i > S: break
                v = 1-es/arb(fmpq(i, k)).cos()
                if not bool(v > 0): break
                s += lo(v)**2*(T[j+i]-T[j+i-1])
            if bool(s > rhs): ok = j; break
        out.append(up(T[ok]) if ok is not None else arb(1))
    return out
def cap_bounds_even(n, P, Q, L, m0, u, vminus, radii, k=500):
    """as cap_bounds for the even set {t>=r} with F7: if sigma{t>=r}>=2C(b), b>=.8, then sigma{d<=s}>=2C(b+s) as long as 2C(b+s)<=v_1=even_range(n) (SYSTEM.md 13.2)"""
    v1 = even_range(n); N = arb(n); T, Tf = ctab(n, k); cp = (((u-1)*(Q if bool(u < 1) else P))/N).exp(); rhs = up(P*amax(vminus, 0)/(N**2*m0**2)); rf = float(rhs.upper())
    S = max(i for i in range(len(T)) if bool(2*T[i] <= v1)); j0 = 4*k//5; assert fmpq(j0, k) >= fmpq(4, 5); cs = np.cos(np.arange(len(T))/k); out = []
    for r in radii:
        es = up(cp/(arb(r)*m0))
        if not bool(es < 1): out.append(arb(1)); continue
        ef = float(es.mid()); m = int(np.searchsorted(-cs, -ef)); w = (1-ef/cs[:m])**2
        def val(j):
            i1 = min(m-1, S-j); return 2*(w[0]*Tf[j]+float(np.dot(w[1:i1+1], Tf[j+1:j+i1+1]-Tf[j:j+i1])))
        a, b = j0, S
        if val(b) <= rf: out.append(arb(1)); continue
        while b-a > 1:
            q = (a+b)//2
            if val(q) > rf: b = q
            else: a = q
        ok = None
        for j in (b, b+1, b+2):
            if j > S: break
            s = lo(1-es)**2*T[j]
            for i in range(1, m):
                if j+i > S: break
                v = 1-es/arb(fmpq(i, k)).cos()
                if not bool(v > 0): break
                s += lo(v)**2*(T[j+i]-T[j+i-1])
            if bool(2*s > rhs): ok = j; break
        out.append(up(2*T[ok]) if ok is not None else arb(1))
    return out
_Q = {}
def suffix2(n, P, Q, L, m0, u, vminus, ends):
    """marker "g3" (SYSTEM.md 13.4): as fine_suffix(even=True) with the angle step 1/2000 and the radius step 1/1000 up to 1.2 (then 1/200 up to 1.45); for r>1.2 the bound (13.2) for one cap is used too"""
    R = []; lim = fmpq(6, 5)
    for a, b in zip(ends[:-1], ends[1:]):
        R.append((a, True)); x = a; 
        while True:
            x = x+(fmpq(1, 1000) if x < lim else fmpq(1, 200))
            if not (x < b-fmpq(1, 4000) and x < fmpq(29, 20)): break
            R.append((x, False))
    R.append((ends[-1], True)); rs = [r for r, _ in R]; k = 2000; v1 = even_range(n); N = arb(n); T, Tf = ctab(n, k)
    if (n, k) not in _Q:
        S = max(i for i in range(len(T)) if bool(2*T[i] <= v1)); _Q[(n, k)] = (S, [1/arb(fmpq(i, k)).cos() for i in range(1600)], [arb(0)]+[T[i]-T[i-1] for i in range(1, len(T))])
    S, qi, dT = _Q[(n, k)]; cp = (((u-1)*(Q if bool(u < 1) else P))/N).exp(); rhs = up(P*amax(vminus, 0)/(N**2*m0**2)); rf = float(rhs.upper()); cs = np.cos(np.arange(1600)/k); j0 = 4*k//5; c = []; hint = S
    for r in rs:
        es = up(cp/(arb(r)*m0)); out = arb(1)
        if bool(es < 1):
            ef = float(es.mid()); m = min(1599, int(np.searchsorted(-cs, -ef))); w = (1-ef/cs[:m])**2
            def val(j):
                i1 = min(m-1, S-j); return 2*(w[0]*Tf[j]+float(np.dot(w[1:i1+1], Tf[j+1:j+i1+1]-Tf[j:j+i1])))
            a, b = j0, S
            if val(b) > rf:
                while b-a > 1:
                    q = (a+b)//2
                    if val(q) > rf: b = q
                    else: a = q
                w_ = [1-es*qi[i] for i in range(m)]
                for j in (b, b+1):
                    if j > S: break
                    s = lo(1-es)**2*T[j]
                    for i in range(1, min(m-1, S-j)+1):
                        v = w_[i]
                        if not bool(v > 0): break
                        s += v*v*dT[j+i]
                    if bool(2*s > rhs): out = up(2*T[j]); break
        c.append(out)
    fl_ = up(2*T[j0+2]); big = [i for i, r in enumerate(rs) if r > lim or not bool(c[i] > fl_)]      # b close to .8: the comparison of the tubes stops there
    if big:
        for i, x in zip(big, cap_bounds(n, P, Q, L, m0, u, vminus, [rs[i] for i in big])): c[i] = amin(c[i], x)
    for i in range(1, len(c)): c[i] = amin(c[i], c[i-1])
    s = suffix_masses(n, L, [arb(r) for r in rs], c); return [x for x, (r, e) in zip(s, R) if e]
def fine_suffix(n, P, Q, L, m0, u, vminus, ends, step=fmpq(1, 200), top=fmpq(29, 20), even=False):
    """suffix masses mu{t>=r} at the cell end points `ends` (rationals), from bounds c on the finer radial list ends+multiples of step up to top"""
    R = []
    for a, b in zip(ends[:-1], ends[1:]):
        R.append((a, True)); x = a+step
        while x < b-step/2 and x < top: R.append((x, False)); x += step
    R.append((ends[-1], True)); rs = [r for r, _ in R]; c = cap_bounds(n, P, Q, L, m0, u, vminus, rs)
    if even: c = [amin(x, y) for x, y in zip(c, cap_bounds_even(n, P, Q, L, m0, u, vminus, rs))]
    for i in range(1, len(c)): c[i] = amin(c[i], c[i-1])      # sigma{t>=r} decreases in r
    s = suffix_masses(n, L, [arb(r) for r in rs], c); return [x for x, (r, e) in zip(s, R) if e]

def add_suffix(m, s, radii):
    """s_i bound of mu(t>=r_i): sum of the masses of the cells above r_i <= s_i zeta"""
    for i, (r, b) in enumerate(zip(radii, s)):
        if not bool(b < 1): continue
        js = [j for j, (l, h) in enumerate(m.cells) if bool(l >= r-arb(10)**-9)]
        if js: m.scalar('suffix r=%s' % f(r, 3), comb((b, {'zeta': arb(1)}), (-1, {'m%d' % j: arb(1) for j in js})))

def transport_rows(m, rs=(70, 75, 80, 84, 87, 90, 92, 94, 95, 96, 97, 98)):
    """Delta/a=:dd <= y and dd <= y-gain_r (SYSTEM.md (3.2)), usable once p/a<1.6 is proved.
    gain_r=(n/2)[J_*-(V_0/n^2)(8+1/(1-r^2))], J_* = cell chords of t-t^3/(r c_*)^2 below r c_*"""
    d = m.d; n = m.n; N = arb(n)
    # c_0>=c_*=exp(max(-(1-dQ)P/n, -log(16/15)/2)-delta_+/n), dQ any number with Phi_Q(dQ)<1
    a, b = 0.0, 1.0
    def Ph(u):
        u = arb(u); return u+N/(2*d.Q)*amin(1+D('.965')*d.Q*u/N, arb(16)/15).log()
    for _ in range(40):
        c = (a+b)/2
        if bool(Ph(c) < 1): a = c
        else: b = c
    e1 = -(1-arb(a))*d.P/N; e2 = -(arb(16)/15).log()/2
    cs = lo(((e1 if bool(e1 > e2) else e2)-d.ent['delta']/N).exp())
    m.setvar('dd', arb(2)); m.scalar('dd<=y', {'y': arb(1), 'dd': arb(-1)})
    for r in rs:
        r = arb(fmpq(r, 100)); R = r*cs; J = {}
        F = lambda t: t-t**3/R**2
        for i, (l, h) in enumerate(m.cells):
            if not bool(l < R): continue
            if bool(F(h) < 0) and bool(F(l)+F(h) < 0): continue
            add(J, {'y%d' % i: F(l)-F(h), 'm%d' % i: F(h)})
        m.scalar('gain r=%s' % f(r, 2), comb((1, {'y': arb(1), 'dd': arb(-1)}), (-N/2, J), ((8+1/(1-r*r))/(2*N), m.V)))
    m.objT = {'dd': arb(1)}

RSL = (750, 840, 900, 930, 950, 960, 970, 975, 980, 985, 990, 993, 996)
def gain_rows(m, y1, y2, de=None, g2=False):
    """slice y1<=y=p/a<=y2 (n<90, SYSTEM.md 3.5): Delta/a=:dd<=y and dd<=y-gain_r with c_0>=c_*=exp(((y1-1)a'-delta_+)/n), a'=P for y1<1, a'=Q for y1>=1; de: a better bound delta_+ (step cb)"""
    d = m.d; n = m.n; N = arb(n); y1 = arb(y1); cs = lo((((y1-1)*(d.P if bool(y1 < 1) else d.Q)-(d.ent['delta'] if de is None else de))/N).exp())
    m.setvar('dd', arb(2)); m.scalar('dd<=y', {'y': arb(1), 'dd': arb(-1)}); m.scalar('y>=y1', {'y': arb(1), 1: -y1}); m.scalar('y<=y2', {'y': arb(-1), 1: arb(y2)})
    for r in RSL:
        r = arb(fmpq(r, 1000)); R = r*cs; J = {}
        F = lambda t: t-t**3/R**2
        for i, (l, h) in enumerate(m.cells):
            if not bool(l < R): continue
            if bool(F(h) < 0) and bool(F(l)+F(h) < 0): continue
            add(J, {'y%d' % i: F(l)-F(h), 'm%d' % i: F(h)})
        m.scalar('gain r=%s' % f(r, 3), comb((1, {'y': arb(1), 'dd': arb(-1)}), (-N/2, J), ((8+1/(1-r*r))/(2*N), m.V)))
    if g2:      # (3.7): r near 1, C_r<=[4V'+(kap-e+16V')^2]/(4kap), e=1-r^2, V'=aV_0/n^2
        Vm = d.P*m.Vmax/N**2
        for r in (990, 995, 1000, 1004, 1008, 1012):
            r = arb(fmpq(r, 1000)); R = r*cs; J = {}; F = lambda t: t-t**3/R**2; e = 1-r*r
            for i, (l, h) in enumerate(m.cells):
                if not bool(l < R): continue
                if bool(F(h) < 0) and bool(F(l)+F(h) < 0): continue
                add(J, {'y%d' % i: F(l)-F(h), 'm%d' % i: F(h)})
            for V in (20, 30, 42):
                kp = arb(round(math.sqrt(float((4*d.P*fmpq(V, 1000)/N**2+e*e).mid())), 5))
                m.scalar('gain2', comb((1, {'y': arb(1), 'dd': arb(-1)}), (-N/2, J), ((4+32*abs(kp-e)+256*Vm)/(8*kp*N), m.V), (N*(kp-e)**2/(8*kp), {'zeta': arb(1)})))
    m.objT = {'dd': arb(1)}
def drop_rows(m, k):
    """removes the rows added after the first k blocks"""
    del m.blocks[k:]; m.var.pop('dd', None); m.var.pop('up', None)
