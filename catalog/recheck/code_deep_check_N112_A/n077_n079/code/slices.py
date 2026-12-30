# Curated by Paata Ivanisvili
"""Parity constants, radial weights, slice bounds A_j, heat bounds e_k (SYSTEM.md, Sections 4-6) in ball arithmetic.
usage: python3 slices.py n P      prints A_j, e_k, w_k for 0<a<=P"""
import sys, math
from flint import arb, ctx, fmpq
from entry import up, lo, amin, amax, Q as D, refine, interior, a_end, f
ctx.prec = 128
B1 = None
def b1():
    global B1
    if B1 is None:
        g = D('3.3')
        B1 = up(((g-3)/2).exp()*(3/g)**D('1.5')*(1+arb(2)**-20))
    return B1

def parity(n):
    """upper bounds K_e,K_o of the even/odd Poincare constants of the tilted law, gamma=3.3/n (SYSTEM.md (4.5))"""
    g = D('3.3')/n; b = b1()
    def ok(K):
        H = K/(1+g*K)
        return bool(g*K*K/(1+g*K) > (b*b+g*b-g*H)/(b+H+g)) and bool(H > b)
    # float solve then bump
    l, h = 1.0, 6.0
    while h-l > 1e-9:
        m = (l+h)/2
        if ok(arb(m)): h = m
        else: l = m
    Ke = arb(h); assert ok(Ke)
    # monotone: left side increasing in K, right side decreasing in H -> every k>=Ke is excluded as well
    Ko = up((Ke+b)/(1+g*Ke))
    return Ke, Ko

class Weight:
    """piecewise linear u(R), u=1 on [1/3,l], u<=R/l above l, with u^2-kap(u'+w u)^2 >= 1-kap*B on [1/3,Rm]; B certified"""
    def __init__(self, kap, l, Rm, pieces=160):
        kapf, lf, Rf = float(kap.mid()), float(l.mid()), float(Rm.upper())+1e-9
        w = lambda R: (3.3*R-1/R)/2
        def path(B, N):
            R = lf; h = (Rf-lf)/N; u = 1.0; us = [1.0]
            for i in range(N):
                # choose slope so that the interval test passes: use right endpoint w,u
                S2 = (u*u-1)/kapf+B
                R1 = R+h; w1 = w(R1)
                # need (s+w1*(u+s h))^2 <= S2  (u increasing)  -> s <= (sqrt(S2)-w1 u)/(1+w1 h)
                if S2 <= 0: return None
                s = (math.sqrt(S2)-w1*u)/(1+w1*h)
                if s < 0:
                    # decreasing u: test with left values
                    s = min(0.0, (math.sqrt(max(0, ((u+s*h)**2-1)/kapf+B))-w1*u))
                    if s < -1e-3: return None
                u1 = min(u+s*h, R1/lf*(1-1e-12))
                u = u1; R = R1; us.append(u)
            return us
        a, b = max(0.9026, w(lf)**2), 12.0
        for _ in range(30):
            m = (a+b)/2
            if path(m, pieces): b = m
            else: a = m
        B = b*1.0000001+1e-9
        us = path(B, pieces)
        # certification
        self.B = None
        for bump in (0, 1e-6, 1e-4, 1e-3, 1e-2, 5e-2):
            if self.certify(us, arb(B+bump), kap, l, Rm): self.B = arb(B+bump); break
        assert self.B is not None, 'weight not certified'
    @staticmethod
    def certify(us, B, kap, l, Rm):
        w = lambda R: (D('3.3')*R-1/R)/2
        lu = up(l); l = lo(l); N = len(us)-1
        h = (up(Rm)+arb(2)**-20-l)/N
        if not bool(w(arb(1)/3)**2 <= B): return False
        if not bool(w(l)**2 <= B): return False
        U = [arb(x) for x in us]
        for i in range(N):
            R0 = l+h*i; R1 = l+h*(i+1); u0, u1 = U[i], U[i+1]
            if not bool(u1*lu <= R1): return False
            s = (u1-u0)/h
            um = u0 if bool(u0 <= u1) else u1; uM = u1 if bool(u0 <= u1) else u0
            if not bool(um >= 1): return False
            if not bool(w(R0) > 0): return False
            hi = s+w(R1)*uM; loo = s+w(R0)*um
            t = amax(hi*hi, loo*loo)
            if not bool((um*um-1)/kap+B >= t): return False
        return True

class WeightP(Weight):
    """weight for the projected odd inequality: u=1 on [1/3,max(1,l)], then growing; also D_W >= sup_e E_*(1-W)^2 X_e^2, W=u R^{3/2} exp(.825(1-R^2)).
    D_W=min_c b_c z0 + s_c, b_c=sup_{R>=c}(1-W)^2 R^{-3}|1-R^2|^{-4/3}, z0=(720 v^2)^{1/3} alpha/2, s_c=ball (c/L)^n n/((n-1)c)"""
    def __init__(self, kap, l, Rm, pieces=160):
        s0 = lo(l) if bool(l > 1) else arb(1)
        self.s0 = s0; self.l = l
        kapf, lf, Rf = float(kap.mid()), float(s0.mid()), float(Rm.upper())+1e-9; l_ = float(lo(l))
        w = lambda R: (3.3*R-1/R)/2
        def path(B, N):
            R = lf; h = (Rf-lf)/N; u = 1.0; us = [1.0]
            for i in range(N):
                S2 = (u*u-1)/kapf+B; R1 = R+h; w1 = w(R1)
                if S2 <= 0: return None
                s = (math.sqrt(S2)-w1*u)/(1+w1*h)
                if s < 0:
                    s = min(0.0, (math.sqrt(max(0, ((u+s*h)**2-1)/kapf+B))-w1*u))
                    if s < -1e-3: return None
                u = min(u+s*h, R1/max(l_, 1.0)*(1-1e-12)); R = R1; us.append(u)
            return us
        a, b = max(0.9026, w(lf)**2), 12.0
        for _ in range(30):
            m = (a+b)/2
            if path(m, pieces): b = m
            else: a = m
        B = b*1.0000001+1e-9; us = path(B, pieces); self.B = None
        for bump in (0, 1e-6, 1e-4, 1e-3, 1e-2, 5e-2):
            if self.certify(us, arb(B+bump), kap, s0, Rm): self.B = arb(B+bump); break
        assert self.B is not None, 'weight not certified'
        self.us = us; N = len(us)-1; h = (up(Rm)+arb(2)**-20-s0)/N; self.h = h
        # sup of (1-W)^2 R^-3 |1-R^2|^(-4/3)
        W1 = lambda R: R**D('1.5')*(D('.825')*(1-R*R)).exp()
        def ratio(R, u, du):
            if bool(abs(R-1) > D('.02')):
                return up((1-u*W1(R))**2/R**3/((abs(1-R*R)).log()*4/3).exp())
            y = R.union(arb(1))
            dW = W1(y)*(du+u*(D('1.5')/y-D('1.65')*y))       # |W'| on the hull; u,du hulls supplied
            q = abs(R-1); q = up(q)
            return up(dW**2*((q.log()*2/3).exp() if bool(q > 0) else arb(0))/R**3/((1+R).log()*4/3).exp())
        big = arb(0); uh = arb(1); duh = arb(0)
        for i in range(N):
            R0 = s0+h*i; R1 = s0+h*(i+1); u0, u1 = arb(us[i]), arb(us[i+1]); s = (u1-u0)/h
            for t in range(3):
                x = R0+(R1-R0)*t/3; y = R0+(R1-R0)*(t+1)/3
                R = x.union(y); u = (u0+(u1-u0)*t/3).union(u0+(u1-u0)*(t+1)/3)
                if bool(abs(R-1) > D('.02')): big = amax(big, ratio(R, u, s))
                else:
                    uh = uh.union(u); duh = duh.union(s); big = amax(big, ratio(R, uh, duh))
        # below s0: u=1 ; profile of b_c for c on a grid
        self.prof = []; run = arb(0); step = arb(fmpq(1, 200)); R1 = s0
        while bool(R1 > D('.60')):
            R0 = R1-step; run = amax(run, ratio(R0.union(R1), arb(1), arb(0))); self.prof.append((R0, amax(big, run))); R1 = R0
    def DWof(self, n, L, v, alpha):
        nn = arb(n); ball = (nn/(nn+2))**(nn/2); best = None
        z0 = ((720*v*v).log()/3).exp()*alpha/2
        for c, bc in self.prof:
            val = up(bc*z0+ball*(c/L)**n*nn/((nn-1)*c))
            if best is None or bool(val < best): best = val; self.c = c
        return best
_wpc = {}
def weight_P(n, K, l, Rm):
    R = arb(fmpq(int(math.ceil(float(Rm.upper())*20+1e-9)), 20)); key = (n, round(float(K), 10), round(float(l), 6), round(float(R), 3))
    if key not in _wpc: _wpc[key] = WeightP(K/n, l, R)
    return _wpc[key]

class Heat:
    """upper bounds of C_{hi}(x) on 256 cells for k=4,6,8,10,12"""
    def __init__(self, n, cells=256, ks=(4, 6, 8, 10, 12)):
        self.n = n; self.cells = cells; N = arb(n); self.C = {}
        xs = [arb(fmpq(i, cells)) for i in range(cells+1)]
        logs = [None]+[x.log() for x in xs[1:]]
        for k in ks:
            h = k-1
            mu = [arb(fmpq(i*n+2*i*(i-1), n)) for i in range(h+1)]
            tab = []
            coef = {}
            for i in range(h+1):
                pr = arb(1)
                for j in range(i+1, h+1): pr = pr*(j*j)
                cs = []
                for j in range(i, h+1):
                    de = arb(1)
                    for l in range(i, h+1):
                        if l != j: de = de*(mu[l]-mu[j])
                    cs.append(pr/de)
                coef[i] = cs
            for c in range(1, cells):
                row = []
                for i in range(h+1):
                    G = arb(0)
                    for j in range(i, h+1):
                        G += coef[i][j-i]*((mu[j]-mu[i])*logs[c]).exp()
                    p = mu[i]-h-arb(fmpq(k*(k-2), n))
                    e0 = (p*logs[c]).exp(); e1 = (p*logs[c+1]).exp()
                    row.append(up(G)*amax(e0, e1))
                tab.append([up(z) for z in row])
            self.C[k] = tab
    def e_bound(self, k, A):
        """e_k <= (H_f/a) * 2/((1+(k-2)/n)^2 int dx/D)"""
        S = arb(0); h = k-1
        for row in self.C[k]:
            d = arb(0)
            for i in range(h+1): d += row[i]*A[i]
            S += 1/d
        S = S/self.cells
        return up(2/((1+arb(k-2)/self.n)**2*S))

def rj(n, jmax=40):
    r = {0: fmpq(1)}
    for j in range(0, jmax, 2): r[j+2] = -r[j]*fmpq(j+1, j+n-1)
    return r
def dj(n, j):
    p = fmpq(1)
    for i in range(j): p *= n+2*i
    return p
def ell(n, j): return j*(j+n-2)
def w_over_e(n, j):
    r = rj(n, j)[j]
    fac = fmpq(math.factorial(j))
    return fmpq(ell(n, j))**2*r*r*dj(n, j)/(fmpq(n)**j*fac)

_wcache = {}
def weight_B(n, K, l, Rm):
    """B for l=il/250, with Rm rounded up to a multiple of 1/20"""
    R = arb(fmpq(int(math.ceil(float(Rm.upper())*20+1e-9)), 20)); key = (n, round(float(K), 10), round(float(l), 6), round(float(R), 3))
    if key not in _wcache: _wcache[key] = Weight(K/n, l, R).B
    return _wcache[key]
def Uw(j, c5, n):
    """U_j (c5=5: gauge 5/(n+4)) or U_j^* (c5=3: 3/(n+2)); returns functions w, w', w''"""
    c = arb(fmpq(c5, n+c5-1)); 
    def w(t): return t**(j+1)*(1+c*(t-1))**(-(n+j))
    def p(t): return (j+1)/t-(n+j)*c/(1+c*(t-1))
    def dp(t): return -(j+1)/t**2+(n+j)*c*c/(1+c*(t-1))**2
    return w, (lambda t: w(t)*p(t)), (lambda t: w(t)*(p(t)**2+dp(t)))

def ratio_to_V(j, c5, n, tmax):
    """sup over [.75,tmax] of (1-U_j)^2/(t(t^2-1)^2): near 1 by the mean value theorem with running suprema of |U_j'|"""
    w, dw, _ = Uw(j, c5, n)
    best = arb(0); one = arb(1); st = arb(1)/400
    # below 1
    for sgn, stop in ((-1, arb('0.75')), (1, up(tmax))):
        run = arb(0); i = 0
        while True:
            x = one+sgn*st*(i+arb(0.5, 0.5000001)); 
            if bool((x-stop)*sgn > 0): break
            run = amax(run, abs(dw(x)))
            if i <= 60: r = run**2/(x*(x+1)**2)
            else: r = (1-w(x))**2/(x*(x*x-1)**2)
            best = amax(best, r); i += 1
    return best

def opnorms(n, P, A, e, q, T4):
    """operator norms of flattenings i|j-i of T_4, T_6 ; T4 = bound of |T_4|"""
    N = arb(n)
    s3 = A[4][3].sqrt()
    op4 = [T4, s3, q, s3, T4]
    T6 = (P*e[6]).sqrt() if 6 in e else (N*A[6][5]).sqrt()
    c = N/(N+8)
    s61 = A[5][5].sqrt()+5*c*T4
    s62 = (A[2][2]*A[4][4]).sqrt()+8*c*s3
    s63 = amax(A[4][3]+18*c, 6+9*c*q)
    op6 = [amin(x, T6) for x in (T6, s61, s62, s63, s62, s61, T6)]
    return dict(op4=[up(amin(x, T4)) for x in op4], op6=op6, T6=up(T6))

def slice_bounds(n, P, ent, heat, passes=6, orders=(4, 5, 6, 8, 10, 12)):
    """A[k][j]: bound of E|Pi[X^j,.]|^2 for unit symmetric trace-free Pi of order k; e_k^+ from the heat flow; |T_4| bound T4.
    ent = output of entry.refine for r_+=P/n"""
    N = arb(n); L = ent['L']; Rm = ent['Rmax']
    Ke, Ko = parity(n)
    ball = up((N/(N+2))**(N/2)); P = arb(P)
    A = {2: [arb(1), arb(1), ent['A2']]}
    for k in orders:
        A[k] = [arb(1), arb(1), A[2][2]]+[N**(j-1) for j in range(3, k+1)]
    e = {}
    if n >= 90: z0 = up(40*N**12/(arb(3)**(n-3)*L**n)); assert bool(z0 < arb(10)**-6); z0 = arb(0)      # covered by the 10^-6 below
    else:       # R<1/3: loss <= z0 n^j per unit tensor (SYSTEM.md 5.1), z0=(K/n)(n/(n+2))^{n/2} n/((n-3)3^{n-3}L^n)
        z0 = up(Ko/N*ball*N/(N-3)/(arb(3)**(n-3)*L**n)); assert bool(3*z0*N**8 < arb(10)**-7)
    used = {}
    # auxiliary exponential law: |STF E U_4^* X^4|<=c4
    r2 = ratio_to_V(2, 3, n, ent['tmax']); r4 = ratio_to_V(4, 3, n, ent['tmax'])
    E2 = up(r2*ent['Vt']+ent['m0']); E4 = up(r4*ent['Vt']+ent['m0'])
    U0 = lo(1-3*D('.67')**(n-1)/L**n)
    b4 = N*(N+1)/((N+2)*(N+3))
    c4 = up(b4*((D('28.223')*N).sqrt()+3*A[2][2]*E2)/U0)
    T4 = up((N*A[4][3]).sqrt())
    def upd(k, j, m):
        K = Ke if j % 2 == 0 else Ko
        best = None
        # l on the fixed grid 1/250 (weights are cached), o=n log(l/L)
        g0 = math.ceil(float(L)*250)
        cand = range(g0, g0+45, 2) if (k, j) not in used and j not in used else ([used[j]-1, used[j], used[j]+1] if ps > 0 or (k, j) in used else range(used[j]-2, used[j]+3))
        for il in cand:
            l = arb(fmpq(il, 250)); o = N*(l/L).log()
            if not bool(o > 0) or bool(l > D('1.2')): continue
            B = weight_B(n, K, l, Rm)
            beta = 1-K*B/N; g = K*j*j/l**2
            q = arb(math.factorial(j-1))*fmpq(n+j-2, n+2*j-2)
            for s in range(j-1): q = q/(1+arb(2*s)/N)
            ej = ball*2*N*arb(o).exp()/((N-1)*(N-3)*l)*q
            val = up((beta*m+g*(A[k][j-1]+ej)+arb(10)**-6+z0*N**j)/(beta+g/N))
            if best is None or bool(val < best): best = val; bi = il
        used[j] = bi; used[(k, j)] = bi
        return best
    for ps in range(passes):
        if 4 in e:
            for kk in A: A[kk][2] = amin(A[kk][2], 2*N/(N+2)+T4)
        q = amax(arb(2), A[2][2]-2*N/(N+2))
        for k in orders:
            for j in range(3, k+1):
                if j % 2: m = arb(0)
                else:
                    m = N*A[k][j-1]
                    if j == 4:
                        on = [T4, A[4][3].sqrt(), q, A[4][3].sqrt(), T4]
                    elif j == 6 and 6 in e:
                        on = opnorms(n, P, A, e, q, T4)['op6']
                    elif j in e: on = [(P*e[j]).sqrt()]+[(P*e[j]).sqrt()]*(j)
                    else: on = None
                    if on is not None:
                        tot = arb(0)
                        for i in range(0, min(j, k-j)+1): tot += math.comb(j, i)*math.comb(k-j, i)*on[i]**2
                        m = amin(m, tot/math.comb(k, j))
                A[k][j] = amin(A[k][j], N*A[k][j-1], upd(k, j, m))
            if k in heat.C:
                v = heat.e_bound(k, A[k])
                e[k] = v if k not in e else amin(e[k], v)
            if k == 4: T4 = amin(T4, (P*e[4]).sqrt(), c4+(E4*A[4][4]).sqrt(), (N*A[4][3]).sqrt())
    ops = opnorms(n, P, A, e, q, T4)
    return dict(A=A, e=e, Ke=Ke, Ko=Ko, off=used, T4=T4, q=q, c4=c4, E2=E2, E4=E4, **ops)

if __name__ == '__main__':
    n = int(sys.argv[1]); P = sys.argv[2]; H = Heat(n); ent = refine(n, r_plus=D(P)/n, start=interior(n)); R = slice_bounds(n, D(P), ent, H)
    print('entry:', {k: f(v, 5) for k, v in ent.items() if k != 'n'}); print('K_e, K_o', f(R['Ke']), f(R['Ko']), '|T_4|<=', f(R['T4'], 2), 'c_4', f(R['c4'], 2), 'q', f(R['q'], 3))
    for k in R['A']: print('A, order', k, [f(x, 1) for x in R['A'][k]])
    print('w_k<=', {k: f(v*w_over_e(n, k), 5) for k, v in R['e'].items()})
