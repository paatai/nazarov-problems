# Independent checks for paper audit 2 (evidence only; every proof was re-derived by hand).
import numpy as np, sympy as sp, mpmath as mp
rng = np.random.default_rng(2)
ok = lambda name, c: print(("OK   " if c else "FAIL ") + name)

# 1. One-dimensional example with a gain and an obstacle: D=[0,1], f=w(x)a^2,
#    G = int (1-|t|) f(x+ta) dt (additive), bonus g.  The least discrete supersolution is computed
#    with ALL chords on a grid and compared with the solution of max(V''/2+w, g-V)=0.
N = 60; xs = np.linspace(0, 1, N+1); h = 1/N
w = lambda x: 1+np.sin(5*x)**2
g = 0.6*np.maximum(0, 0.25-np.abs(xs-0.5))*4 - 0.0*xs
fine = np.linspace(0, 1, 6001); W1 = np.concatenate([[0], np.cumsum((w(fine[1:])+w(fine[:-1]))/2*np.diff(fine))])
W2 = np.concatenate([[0], np.cumsum((W1[1:]+W1[:-1])/2*np.diff(fine))]); P = 2*np.interp(xs, fine, W2)  # P''=2w
B = g.copy()
for it in range(20000):
    C = B.copy()
    for k in range(1, N//2+1):
        i = np.arange(k, N-k+1)
        C[i] = np.maximum(C[i], (B[i+k]+B[i-k])/2 + (P[i+k]+P[i-k])/2 - P[i])
    if np.max(C-B) < 1e-13: break
    B = C
V = g.copy()   # obstacle problem: V+P is the least concave majorant of g+P
y = g+P; hull = [0]
for i in range(1, N+1):
    while len(hull) > 1 and (y[hull[-1]]-y[hull[-2]])*(i-hull[-2]) <= (y[i]-y[hull[-2]])*(hull[-1]-hull[-2]): hull.pop()
    hull.append(i)
V = np.interp(xs, xs[hull], y[hull]) - P
ok("1D example: Bellman function = least solution of the obstacle problem, max diff %.1e" % np.max(np.abs(V-B)), np.max(np.abs(V-B)) < 1e-9)

# 2. Comb (Theorem 2(b)): discrete inequality for the majorant on random chords, near-equality included.
def inO(x): return (2 <= abs(x[0]) <= 3) and (0 <= x[1] <= 1)
def inQ(x): return abs(x[0]) <= .5 and 0 <= x[1] < 1
def inT(x): return abs(x[0]) <= 3 and 1 <= x[1] <= 2
inD = lambda x: inO(x) or inQ(x) or inT(x)
def Vc(x):
    if inO(x) or inT(x): return -max(4, x[0]**2)-x[1]**2
    return -4-x[1]**2-(1-x[1])**2*abs(x[0])/(1-abs(x[0]))
worst = 9; cnt = 0
while cnt < 120000:
    x = np.array([rng.uniform(-.5, .5), rng.uniform(0, 1)])
    a = np.array([rng.uniform(-3.5, 3.5) if rng.random() < .7 else rng.uniform(-.3, .3), rng.uniform(-1, 1)*rng.choice([1, .1, .01])])
    if inD(x+a) and inD(x-a):
        cnt += 1; worst = min(worst, Vc(x)-.5*(Vc(x+a)+Vc(x-a)))
ok("comb: minimal slack of (4.2) on %d chords = %.2e" % (cnt, worst), worst > -1e-12)

# 3. Strip (Theorem 2(a)): Hessian, chain of points, and the constant delta(eps) > eps of Slavin-Vasyunin.
x1, x2, e, a1, a2 = sp.symbols('x1 x2 e a1 a2', real=True)
r = sp.sqrt(e**2-x2+x1**2); b = (1-r)/(1-e)*sp.exp(x1+r-e)
H = sp.hessian(b, (x1, x2)); q = (sp.Matrix([[a1, a2]])*H*sp.Matrix([a1, a2]))[0]
rhs = -sp.exp(-e)/(1-e)*sp.exp(x1+r)/r*((x1+r)*a1-a2/2)**2
pt = {x1: .3, x2: .09+.2, e: .8, a1: .7, a2: -1.1}
ok("strip: Hessian formula", abs(float((q-rhs).subs(pt))) < 1e-10)
k = sp.symbols('k'); A = sp.symbols('A', positive=True)
Pk = lambda j: sp.Matrix([(j+1)*A, (j+1)**2*A**2+2*A**2]); Sk = lambda j: sp.Matrix([j*A, j**2*A**2])
ok("strip: P_k = (S_k+P_{k+1})/2", sp.simplify(Pk(k)-(Sk(k)+Pk(k+1))/2) == sp.zeros(2, 1))
ok("strip: 9/4 (log 2)^2 > 1", 9/4*np.log(2)**2 > 1)

# 4. Two-weight problem: discrete inequality for all chords of D; internal chords alone give 16m-4m^2.
u = rng.uniform(0, 3, 400000); v = rng.uniform(0, 1, 400000)/np.maximum(u, 1e-9); v = np.minimum(v, 5)
al = rng.uniform(-1, 1, 400000)*u; be = rng.uniform(-1, 1, 400000)*v
m = ((u+al)*(v+be) <= 1) & ((u-al)*(v-be) <= 1)
Wf = lambda p, q: 16*np.sqrt(p*q)-4*p*q
s = (Wf(u, v)-.5*(Wf(u+al, v+be)+Wf(u-al, v-be))-4*np.abs(al*be))[m]
ok("two-weight: minimal slack on %d chords = %.1e" % (m.sum(), s.min()), s.min() > -1e-9)
n = 160; mm = np.linspace(0, 1, n+1); beta = np.zeros(n+1)   # b(m)=V_*(m)+4m^2, two families of internal chords
beta = 4*mm**2
for it in range(200000):
    c = beta.copy()
    c[1:n-0] = np.maximum(c[1:n-0], .5*(np.r_[beta[2:n], -9]+beta[0:n-1]))
    c[1:n] = np.maximum(c[1:n], np.maximum.accumulate(np.r_[beta[0]-0, (beta-8*mm**2)[1:n]])[0:n-1]+8*mm[1:n]**2)
    if np.max(c-beta) < 1e-12: break
    beta = c
err = np.max(np.abs(beta[:n]-16*mm[:n])); ok("two-weight: internal chords alone, |b-16m| <= %.3f on a grid of 160 points" % err, err < .2)

# 5. Carleson embedding: V0 against random moves; exact values B=M f^2 for F=f^2; the drift inequality.
F0 = lambda F, f, M: 4*(F-f**2/(1+M))
f = rng.uniform(-1, 1, 300000); F = f**2+rng.uniform(0, 1, 300000); M = rng.uniform(0, 1, 300000)
df, dF, dM = rng.uniform(-.5, .5, (3, 300000)); mu = rng.uniform(0, 1, 300000)*M; M1 = M-mu
g1 = (F+dF >= (f+df)**2) & (F-dF >= (f-df)**2) & (M1+dM <= 1) & (M1-dM <= 1) & (M1+dM >= 0) & (M1-dM >= 0)
s = (F0(F, f, M)-mu*f**2-.5*(F0(F+dF, f+df, M1+dM)+F0(F-dF, f-df, M1-dM)))[g1]
ok("Carleson: key property of V0 on %d moves, minimal slack %.1e" % (g1.sum(), s.min()), s.min() > -1e-10)

# 6. Inverse Hoelder: exponents, series, Hessian, bounds, chain of points.
mp.mp.dps = 30; L = mp.log(2)
s2 = min(2*2**t-4**t-(1-t)*mp.e**t for t in [mp.mpf(i)/400 for i in range(1, 400)])
ok("inverse Hoelder: (5.2) on a grid, min = %s" % mp.nstr(s2, 5), s2 > 0)
sig = lambda j: (2**j-2)*L**j
ok("inverse Hoelder: signs of c_n", sig(2) < 1 and sig(3) < 2 and all(sig(j) > j-1 for j in range(4, 60)))
for cc in (1.05, 1.5, 3., 40.):
    a = mp.findroot(lambda t: (1-t)*mp.e**t-1/mp.mpf(cc), (.0001, .99999), solver='anderson', tol=1e-20, maxsteps=200) if cc < 30 else mp.findroot(lambda t: (1-t)*mp.e**t-1/mp.mpf(cc), .99)
    lam = 1+mp.sqrt(1-1/mp.mpf(cc)); lo, hi = L/mp.log(lam), 1/a
    ok("inverse Hoelder c=%g: 1 < %s < %s" % (cc, mp.nstr(lo, 8), mp.nstr(hi, 8)), 1 < lo < hi)
def Vih(X1, X2, p, c):
    a = mp.findroot(lambda t: (1-t)*mp.e**t-1/c, .5); La = mp.e**(-p*a)/(1-p*a)
    s = mp.findroot(lambda s: c*(1+s)*mp.e**(-s)-X1*mp.e**(-X2), (-a, -1e-9), solver='anderson', tol=1e-24)
    return La*(1+p*s)*mp.e**(p*(X2-s)), a
c = mp.mpf('1.5'); p = mp.mpf('1.2'); X = (mp.mpf('1.25'), mp.mpf('0.02'))
f2 = lambda s, t: Vih(X[0]+s, X[1]+t, p, c)[0]
d = mp.mpf('1e-6'); Hxx = (f2(d, 0)-2*f2(0, 0)+f2(-d, 0))/d**2; Hyy = (f2(0, d)-2*f2(0, 0)+f2(0, -d))/d**2
Hxy = (f2(d, d)-f2(d, -d)-f2(-d, d)+f2(-d, -d))/(4*d**2)
det = Hxx*Hyy-Hxy**2; ok("inverse Hoelder: det D^2V = %s, trace = %s" % (mp.nstr(det, 3), mp.nstr(Hxx+Hyy, 5)), abs(det) < 1e-6 and Hxx+Hyy < 0)
mu_, kk = sp.symbols('mu k', positive=True)
Pp = lambda j: sp.Matrix([mu_**j/(2-mu_), (j+1)*sp.log(mu_)]); Ss = lambda j: sp.Matrix([mu_**j, j*sp.log(mu_)])
ok("inverse Hoelder: P_k = (S_k+P_{k+1})/2", sp.simplify(Pp(kk)-(Ss(kk)+Pp(kk+1))/2) == sp.zeros(2, 1))

# 7. Theorem 2(d): fourth order term, and Theorem 2.1 of the source on the segment.
x, t, tau = sp.symbols('x t tau', positive=True); y = sp.symbols('y')
Phi = lambda z: sp.sqrt(sp.pi/2)*sp.erfc(z/sp.sqrt(2)); U = Phi(x/sp.sqrt(t))
ok("heat equation for Phi(x/sqrt t)", sp.simplify(sp.diff(U, t)-sp.diff(U, x, 2)/2) == 0)
M4 = sp.series(((Phi((x+tau)/sp.sqrt(1-tau**2))+Phi((x-tau)/sp.sqrt(1-tau**2)))/2).subs(x, 1), tau, 0, 5).removeO()
ok("tau^4 coefficient at x=1 is -(x^3-3x)e^{-x^2/2}/12", abs(sp.N(M4.coeff(tau, 4)-2*sp.exp(-sp.Rational(1, 2))/12)) < 1e-12 and abs(sp.N(M4.coeff(tau, 2))) < 1e-12)

# 8. Slavin-Vasyunin, Theorem 2d: delta(eps) > eps for 0 < eps < sqrt2 log 2.  The defining equation is the main
#    inequality with equality for the chord (0,0), (c,c^2+eps^2), (2c,4c^2+eps^2), c = eps/sqrt2; at delta = eps it fails.
cs = np.linspace(1e-3, np.log(2)-1e-3, 500); ee = np.sqrt(2)*cs
ok("dyadic BMO: b_eps violates the main inequality on a long chord, so delta(eps) > eps", np.all((2-np.exp(cs))-(1-ee)*np.exp(ee-cs) < 0))

# 9. The function V of Theorem 3(c) against Vasyunin's formula (30), q=p, delta=c'.
def Vas(X1, X2, q_, de):
    up = lambda s: mp.findroot(lambda t: (1-t)*mp.e**t-s, (1e-9, 1-1e-9), solver='anderson', tol=1e-24)
    sp_, rp_ = up(1/de), up(X1*mp.e**(-X2)/de)
    return X1**q_*((1-sp_)/(1-rp_))**q_*(1-q_*rp_)/(1-q_*sp_)
ok("V equals B_max of Vasyunin, Theorem 2_infinity", all(abs(Vih(mp.mpf(z), mp.mpf('0.02'), p, c)[0]-Vas(mp.mpf(z), mp.mpf('0.02'), p, c)) < 1e-15 for z in ('1.1', '1.25', '1.45')))

# 10. Carleson embedding with the explicit Bellman function (Melas; Vasyunin-Volberg, arXiv:0803.2247, (1.6)-(1.7)):
#     main inequality for random long moves, B = M f^2 for F = f^2, B <= V0, and the equation (1.14) at random points.
def Bex(F, f, M, it=80):
    F, f, M = map(np.asarray, (F, f, M)); lo = np.zeros(np.broadcast(F, f, M).shape); hi = lo+.25
    R = lambda a: ((1-2*a*(1-M))/(1-2*a))**2*(1-4*a)/(1-4*a*(1-M))
    for _ in range(it):
        mid = (lo+hi)/2; up = R(mid) > f**2/F; lo = np.where(up, mid, lo); hi = np.where(up, hi, mid)
    a = (lo+hi)/2
    return M*F/((1-2*a)**2*(1-4*a*(1-M)))
i = g1 & (M1-np.abs(dM) > 1e-6) & (M > 1e-6)
F_, f_, M_, m_, dF_, df_, dM_, M1_ = (z[i] for z in (F, f, M, mu, dF, df, dM, M1))
s = Bex(F_, f_, M_)-m_*f_**2-.5*(Bex(F_+dF_, f_+df_, M1_+dM_)+Bex(F_-dF_, f_-df_, M1_-dM_))
ok("Carleson: exact B, main inequality on %d moves, minimal slack %.1e; V0-B >= %.1e" % (i.sum(), s.min(), (F0(F_, f_, M_)-Bex(F_, f_, M_)).min()), s.min() > -1e-9)
mp.mp.dps = 40
def Bm(F, f, M):
    a = mp.findroot(lambda a: ((1-2*a*(1-M))/(1-2*a))**2*(1-4*a)/(1-4*a*(1-M))-f**2/F, (mp.mpf('1e-9'), mp.mpf('0.25')-mp.mpf('1e-9')), solver='anderson', tol=1e-60, maxsteps=500)
    return M*F/((1-2*a)**2*(1-4*a*(1-M)))
top = []; dr = []
for _ in range(12):
    f0, M0 = mp.mpf(rng.uniform(.2, .9)), mp.mpf(rng.uniform(.15, .85)); P0 = [f0**2+mp.mpf(rng.uniform(.1, 1)), f0, M0]
    d = mp.mpf('1e-9'); e_ = lambda *k: Bm(*[P0[j]+d*k[j] for j in range(3)]); H = np.zeros((3, 3)); E = np.eye(3, dtype=int)
    for r1 in range(3):
        for r2 in range(3):
            H[r1, r2] = float((e_(*(E[r1]+E[r2]))-e_(*(E[r1]-E[r2]))-e_(*(E[r2]-E[r1]))+e_(*(-E[r1]-E[r2])))/(4*d**2))
    top.append(np.linalg.eigvalsh(H)[-1]); dr.append(float((e_(0, 0, 1)-e_(0, 0, -1))/(2*d)-f0**2))
ok("Carleson: exact B, largest eigenvalue of D^2B in [%.1e, %.1e], B_M-f^2 >= %.1e" % (min(top), max(top), min(dr)), max(map(abs, top)) < 1e-6 and min(dr) > -1e-9)

# 11. One-dimensional example with a drift: D=[0,1], C=R, K=[0,oo), f=0, h(x,b)=k(x)b, H = int k, g=0.  By Theorem 1 the
#     Bellman function is the least V >= 0 with V concave, V' >= k, that is V(x) = int_0^x sup_{y>=t} k(y) dt.
N = 40; cell = np.array([(j+.5)/N for j in range(N)]); kc = (np.sin(7*cell)**2*(1.3-cell))/N; K = np.concatenate([[0], np.cumsum(kc)])
B = np.zeros(N+1)
for it in range(60000):
    C = B.copy()
    for s_ in range(1, N//2+1):
        i = np.arange(s_, N-s_+1); C[i] = np.maximum(C[i], (B[i+s_]+B[i-s_])/2)
    for j in range(1, N+1): C[j] = max(C[j], np.max(B[:j]+K[j]-K[:j]))
    if np.max(C-B) < 1e-14: break
    B = C
V = np.concatenate([[0], np.cumsum(np.maximum.accumulate(kc[::-1])[::-1])])
ok("1D drift example: Bellman function = int_0^x sup_{y>=t} k, max diff %.1e" % np.max(np.abs(B-V)), np.max(np.abs(B-V)) < 1e-10)
