# Curated by Paata Ivanisvili
"""Second program, part 2: parity constants (4.5), radial weights (5.1), D_W (5.3), slice bounds A_j^{(k)} (5.4), operator norms (5.5), |T_4| (5.6), heat flow (6.1)."""
from consts import *
G0 = r('3.3')
B1 = hi(exp((G0-3)/2)*(3/G0)**r('1.5')*(1+arb(2)**-20))
def parity2(n):
    g = G0/n; b = B1
    def bad(K): H = K/(1+g*K); return bool(H > b) and bool(g*K*K/(1+g*K)*(b+H+g) > b*b+g*b-g*H)       # (4.5) is violated, so k<K
    lo_, h = arb(1), arb(8); assert bad(h)
    for _ in range(40):
        m = arb(((lo_+h)/2).mid())
        if bad(m): h = m
        else: lo_ = m
    return h, hi((h+b)/(1+g*h)), hi(h/(1+g*h))          # K_e, K_o, H_e
def rjs(n, J=24):
    d = {0: fmpq(1)}
    for j in range(0, J, 2): d[j+2] = -d[j]*fmpq(j+1, j+n-1)
    return d
def dd(n, j):
    p = fmpq(1)
    for i in range(j): p *= n+2*i
    return p
def el(n, j): return fmpq(j*(j+n-2))
def ratio_w(n, j): R = rjs(n)[j]; return (el(n, j)*R)**2*dd(n, j)/(fmpq(n)**j*math.factorial(j))          # w_j/e_j
wR = lambda R: (G0*R-1/R)/2
class U:
    """u=1 on [1/3,l0], then piecewise linear, 1<=u<=R/l0, (u'+wu)^2<=(u^2-1)/kap+B on [1/3,Rm]; found in floats, proved in balls.  l0=l, or max(1,l) for the projected version."""
    def __init__(s, kap, l, Rm, one=False, N=160):
        l0 = arb(1) if one and not bool(l > 1) else l; s.l0 = l0; kf, lf, Rf = float(kap), float(l0), float(Rm)+1e-9; w = lambda R: (3.3*R-1/R)/2; h = (Rf-lf)/N
        def path(B):
            R, u, out = lf, 1., [1.]
            for i in range(N):
                S2 = (u*u-1)/kf+B; R1 = R+h; w1 = w(R1)
                if S2 <= 0: return None
                sl = (math.sqrt(S2)-w1*u)/(1+w1*h)
                if sl < 0:
                    sl = min(0., math.sqrt(max(0, ((u+sl*h)**2-1)/kf+B))-w1*u)
                    if sl < -1e-3: return None
                u = min(u+sl*h, R1/lf*(1-1e-12)); R = R1; out.append(u)
            return out
        a, b = max(.9026, w(lf)**2), 12.
        for _ in range(30):
            m = (a+b)/2
            if path(m): b = m
            else: a = m
        us = path(b*1.0000001+1e-9); s.B = None
        for bump in (0, 1e-6, 1e-4, 1e-3, 1e-2, 5e-2):
            if s.test(us, arb(b*1.0000001+1e-9+bump), kap, Rm): s.B = arb(b*1.0000001+1e-9+bump); break
        assert s.B is not None, 'weight'
        s.us, s.h, s.N = [arb(x) for x in us], (hi(Rm)+arb(2)**-20-l0)/N, N
    def test(s, us, B, kap, Rm):
        N = len(us)-1; l0 = s.l0; h = (hi(Rm)+arb(2)**-20-l0)/N
        if not (bool(wR(arb(1)/3)**2 <= B) and bool(wR(l0)**2 <= B) and bool(l0 > r('.7'))): return False           # |w| is largest at an end of [1/3,l0], as w increases
        for i in range(N):
            u0, u1, R0, R1 = arb(us[i]), arb(us[i+1]), l0+h*i, l0+h*(i+1); sl = (u1-u0)/h; lo_, hi_ = (u0, u1) if us[i] <= us[i+1] else (u1, u0)
            if not (bool(lo_ >= 1) and bool(u1*l0 <= R1)): return False
            x = sl+wR(R1)*hi_; y = sl+wR(R0)*lo_; rhs = (lo_**2-1)/kap+B        # w>0 increases on [l0,Rm]
            if not (bool(x*x <= rhs) and bool(y*y <= rhs)): return False
        return True
    def profile(s):
        """b_c=sup_{R>=c}(1-om)^2 R^-3|1-R^2|^(-4/3), om=u R^{3/2}exp(.825(1-R^2)), for c=l0-i/200>=.6"""
        E = lambda R: R**r('1.5')*exp(r('.825')*(1-R*R))
        def rat(R, u, du, near):
            if not near: return hi((1-u*E(R))**2/R**3/exp(arb(4)/3*(abs(1-R*R)).log()))
            Y = R.union(arb(1)); d = E(Y)*(du+u*(r('1.5')/Y-r('1.65')*Y)); z = hi(abs(R-1)); return hi(d*d*(exp(arb(2)/3*z.log()) if bool(z > 0) else 0)/(R**3*exp(arb(4)/3*(1+R).log())))
        top = arb(0); uh, dh = arb(1), arb(0)
        for i in range(s.N):
            sl = (s.us[i+1]-s.us[i])/s.h
            for t in range(3):
                R = cell(s.l0+s.h*(i+arb(t)/3), s.l0+s.h*(i+arb(t+1)/3)); u = cell(s.us[i]+(s.us[i+1]-s.us[i])*t/3, s.us[i]+(s.us[i+1]-s.us[i])*(t+1)/3)
                if bool(abs(R-1) > r('.02')): top = mx(top, rat(R, u, sl, False))
                else: uh, dh = uh.union(u), dh.union(sl); top = mx(top, rat(R, uh, dh, True))
        out = []; R1 = s.l0; run = top
        while bool(R1 > r('.6')):
            R0 = R1-arb(1)/200; c = cell(R0, R1); run = mx(run, rat(c, arb(1), arb(0), not bool(abs(c-1) > r('.02')))); out.append((R0, run)); R1 = R0
        return out
_U = {}
def weight(n, K, l, Rm, one=False):
    Rq = fmpq(math.ceil(float(hi(Rm))*20+1e-9), 20); key = (n, float(K), float(l), str(Rq), one)
    if key not in _U:
        w = U(K/n, l, arb(Rq), one); w.K, w.pr = K, (w.profile() if one else None); _U[key] = w
    assert bool(_U[key].K == K); return _U[key]
def DW(n, w, E):
    N = arb(n); ball = (N/(N+2))**(N/2); z0 = exp((720*E['VQ']**2).log()/3)*E['al']/2; return mn(*[b*z0+ball*(c/E['L'])**n*N/((N-1)*c) for c, b in w.pr])
class Flow:
    """lower bounds of int_0^1 dx/D(x), D=x^{-h-k(k-2)/n} y_h(x), h=k-1, on 256 cells; coefficient functions as iterated integrals"""
    def __init__(s, n, cells=256):
        s.n, s.m, s.C = n, cells, {}; lg = [None]+[arb(fmpq(i, cells)).log() for i in range(1, cells+1)]
        for k in (4, 6, 8, 10, 12):
            h = k-1; mu = [arb(fmpq(i*(n+2*i-2), n)) for i in range(h+1)]; tab = [[None]*(h+1) for _ in range(cells)]
            for i in range(h+1):
                f = arb(math.factorial(h)//math.factorial(i))**2; co = []
                for j in range(i, h+1):
                    z = f
                    for m in range(i, h+1):
                        if m != j: z = z/(mu[m]-mu[j])
                    co.append(z)
                e = mu[i]-h-arb(fmpq(k*(k-2), n))
                for c in range(1, cells):
                    g = sum((z*exp((mu[j]-mu[i])*lg[c]) for z, j in zip(co, range(i, h+1))), arb(0)); tab[c][i] = hi(hi(g)*mx(exp(e*lg[c]), exp(e*lg[c+1])))
            s.C[k] = tab[1:]
    def e_plus(s, k, A): return hi(2/((1+arb(k-2)/s.n)**2*sum((1/sum((x*y for x, y in zip(row, A)), arb(0)) for row in s.C[k]), arb(0))/s.m))
def sup_ratio(j, c, n, tm):
    """sup_{[.75,tm]} (1-U_j)^2/(t(t^2-1)^2)"""
    f, p, _ = wj(j, c, n); best = arb(0)
    for sg, end in ((-1, r('.75')), (1, tm)):
        run = arb(0); i = 0
        while True:
            x = 1+sg*cell(fmpq(i, 400), fmpq(i+1, 400))
            if bool((x-end)*sg > 0): break
            run = mx(run, abs(f(x)*p(x))); best = mx(best, run**2/(x*(x+1)**2) if i <= 60 else (1-f(x))**2/(x*(x*x-1)**2)); i += 1
    return best
def norms6(n, P, A, e6, qq, T4):
    N = arb(n); c = N/(N+8); s3 = A[4][3].sqrt(); T6 = (P*e6).sqrt(); a = A[5][5].sqrt()+5*c*T4; b = (A[2][2]*A[4][4]).sqrt()+8*c*s3; d = mx(A[4][3]+18*c, 6+9*c*qq); return [mn(x, T6) for x in (T6, a, b, d, b, a, T6)]
def slices(n, P, E, fl, passes=6):
    N = arb(n); L = E['L']; Ke, Ko, He = parity2(n); ball = hi((N/(N+2))**(N/2)); P = arb(P); A = {2: [arb(1), arb(1), E['A2']]}; orders = (4, 5, 6, 8, 10, 12)
    for k in orders: A[k] = [arb(1), arb(1), E['A2']]+[N**(j-1) for j in range(3, k+1)]
    z0 = hi(Ko/N*ball*N/(N-3)/(arb(3)**(n-3)*L**n)); assert bool(3*z0*N**8 < r('1e-7')); c3 = arb(3)/(N+2)
    E2, E4 = hi(sup_ratio(2, c3, n, E['tm'])*E['Vt']+E['m0']), hi(sup_ratio(4, c3, n, E['tm'])*E['Vt']+E['m0']); b4 = N*(N+1)/((N+2)*(N+3)); c4 = hi(b4*((K4(n)*N).sqrt()+3*A[2][2]*E2)/E['U0'])
    T4 = hi((N*A[4][3]).sqrt()); e, used = {}, {}
    qf = lambda j: arb(math.factorial(j-1))*fmpq(n+j-2, n+2*j-2)/math.prod([1+arb(2*s)/N for s in range(j-1)], start=arb(1))
    def step(k, j, m, first):
        K = Ko if j % 2 else Ke; best = None; g = math.ceil(float(L)*250)
        if not first: cand = (used[j]-1, used[j], used[j]+1)
        elif j in used: cand = range(used[j]-2, used[j]+3)
        else: cand = range(g, g+45, 2)
        for i in cand:
            l = arb(fmpq(i, 250)); o = N*(l/L).log()
            if not bool(o > 0) or bool(l > r('1.2')): continue
            be = 1-K*weight(n, K, l, E['Rm']).B/N; g_ = K*j*j/l**2; er = ball*2*N*exp(o)/((N-1)*(N-3)*l)*qf(j); v = hi((be*m+g_*(A[k][j-1]+er)+r('1e-6')+z0*N**j)/(be+g_/N))
            if best is None or bool(v < best[0]): best = (v, i)
        used[j] = used[k, j] = best[1]; return best[0]
    for ps in range(passes):
        if 4 in e:
            for k in A: A[k][2] = mn(A[k][2], 2*N/(N+2)+T4)
        qq = mx(arb(2), A[2][2]-2*N/(N+2))
        for k in orders:
            for j in range(3, k+1):
                m = arb(0)
                if j % 2 == 0:
                    m = N*A[k][j-1]; s3 = A[4][3].sqrt(); on = [T4, s3, qq, s3, T4] if j == 4 else norms6(n, P, A, e[6], qq, T4) if j == 6 and 6 in e else [(P*e[j]).sqrt()]*(j+1) if j in e else None
                    if on: m = mn(m, sum((math.comb(j, i)*math.comb(k-j, i)*on[i]**2 for i in range(min(j, k-j)+1)), arb(0))/math.comb(k, j))
                A[k][j] = mn(A[k][j], N*A[k][j-1], step(k, j, m, ps == 0))
            if k in fl.C: v = fl.e_plus(k, A[k]); e[k] = v if k not in e else mn(e[k], v)
            if k == 4: T4 = mn(T4, (P*e[4]).sqrt(), c4+(E4*A[4][4]).sqrt(), (N*A[4][3]).sqrt())
    s3 = A[4][3].sqrt(); return dict(A=A, e=e, Ke=Ke, Ko=Ko, He=He, used=used, T4=T4, q=qq, c4=c4, op4=[mn(x, T4) for x in (T4, s3, qq, s3, T4)], op6=norms6(n, P, A, e[6], qq, T4))
