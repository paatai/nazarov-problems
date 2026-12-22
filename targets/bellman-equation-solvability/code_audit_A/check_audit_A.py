# Curated by Paata Ivanisvili
# Numerical and symbolic checks of hostile audit A (N012). Evidence only; the proofs were checked by hand. Run time about 20 s.
import random
import numpy as np, sympy as sp
from mpmath import mp, mpf, exp, log, sqrt, findroot, matrix, eigsy

print("== 1. symbolic: B(i), C(b), C(d), V_0 of the Carleson embedding, Theorem D")
x1, x2, e = sp.symbols('x1 x2 e', real=True); r = sp.sqrt(e**2 - x2 + x1**2); b = (1 - r)/(1 - e)*sp.exp(x1 + r - e); k = sp.exp(x1 + r - e)/(4*r*(1 - e)); H = sp.hessian(b, (x1, x2))
print("B(i) Hessian + kappa*(a2-2(x1+r)a1)^2:", [sp.simplify(H[1, 1] + k), sp.simplify(H[0, 1] - 2*(x1 + r)*k), sp.simplify(H[0, 0] + 4*(x1 + r)**2*k)])
t, X2, C, p, A = sp.symbols('t X2 C p A', positive=True); X1 = C*sp.exp(t)*(1 + X2 - t); V = A*sp.exp(p*t)*(1 + p*(X2 - t)); t1 = 1/sp.diff(X1, t); t2 = -sp.diff(X1, X2)*t1
V1 = sp.simplify(sp.diff(V, t)*t1); V2 = sp.simplify(sp.diff(V, X2) + sp.diff(V, t)*t2); K = A*p**2*(p - 1)*sp.exp(p*t)/(X2 - t)
print("C(d) Hessian:", [sp.simplify(sp.diff(V1, t)*t1 - K*sp.exp(-2*t)/C**2), sp.simplify(sp.diff(V1, X2) + sp.diff(V1, t)*t2 + K*sp.exp(-t)/C), sp.simplify(sp.diff(V2, X2) + sp.diff(V2, t)*t2 - K)])
u, v = sp.symbols('u v', positive=True); a1, a2 = sp.symbols('a1 a2', real=True); W = 16*sp.sqrt(u*v) - 4*u*v; q = (sp.Matrix([[a1*u, a2*v]])*sp.hessian(W, (u, v))*sp.Matrix([a1*u, a2*v]))[0]/2
print("C(b) form:", sp.simplify(q + 2*sp.sqrt(u*v)*(a1 - a2)**2 + 4*u*v*a1*a2))
F, f, M = sp.symbols('F f M', positive=True); V0 = 4*(F - f**2/(1 + M)); print("V_0: Hessian in (f,M) applied to (f,1+M):", list(sp.simplify(sp.hessian(V0, (f, M))*sp.Matrix([f, 1 + M]))), " V_0 is affine in F")
x, s = sp.symbols('x s', positive=True); Ph = lambda y: sp.sqrt(sp.pi/2)*sp.erfc(y/sp.sqrt(2)); ser = sp.series((Ph((x + s)/sp.sqrt(1 - s**2)) + Ph((x - s)/sp.sqrt(1 - s**2)))/2, s, 0, 6).removeO()
print("D: mean of Phi after a step s, minus Phi:", sp.factor(sp.simplify(ser - Ph(x))))

print("== 2. B(ii): comb on a grid of step 1/12, all grid chords")
n = 12; Wd, Hh = 6*n + 1, 2*n + 1
D = lambda i, j: abs(i) <= 3*n and 0 <= j <= 2*n and (j >= n or 2*abs(i) <= n or abs(i) >= 2*n)
O = lambda i, j: 2*n <= abs(i) <= 3*n and 0 <= j <= n
Q = lambda i, j: 2*abs(i) <= n and 0 <= j < n
bad = sum(1 for i in range(-(n//2), n//2 + 1) for j in range(n) for a in range(0, 4*n) for b_ in range(-2*n, 2*n + 1) if (a > 0 or b_ > 0) and D(i + a, j + b_) and D(i - a, j - b_)
          and not (Q(i + a, j + b_) and Q(i - a, j - b_)) and not ((O(i + a, j + b_) and O(i - a, j - b_) and a >= 2*n + abs(i)) or abs(b_) >= n - j))
DD = np.array([[D(i, j) for j in range(Hh)] for i in range(-3*n, 3*n + 1)]); B = np.array([[(-(i*i + j*j)/n**2 if O(i, j) else -20.) if D(i, j) else -np.inf for j in range(Hh)] for i in range(-3*n, 3*n + 1)])
sh = [(a, b_) for a in range(0, 3*n + 1) for b_ in range(-n, n + 1) if a > 0 or b_ > 0]
for it in range(1000):
    N = B.copy()
    for a, b_ in sh:
        ib = abs(b_); c = (slice(a, Wd - a), slice(ib, Hh - ib)); P = (slice(2*a, Wd), slice(ib + b_, Hh - ib + b_)); R = (slice(0, Wd - 2*a), slice(ib - b_, Hh - ib - b_))
        N[c] = np.where(DD[c], np.maximum(N[c], 0.5*(B[P] + B[R])), N[c])
    d = np.max(N[DD] - B[DD]); B = N
    if d < 1e-13: break
gap = min(-4 - (j/n)**2 - (1 - j/n)**2*abs(i)/n - B[i + 3*n, j] for i in range(-(n//2), n//2 + 1) for j in range(n))
print("chords violating (A)/(A'):", bad, " min(bound-B) on the tooth:", gap, " equality at x1=0:", all(abs(B[3*n, j] + 4 + (j/n)**2) < 1e-12 for j in range(n)))

print("== 3. C(b): only internal (radial and tangential) chords, variable s=sqrt(uv)")
for n in (50, 100, 200):
    s_ = np.arange(n)/n; w = np.zeros(n)
    for it in range(100000):
        N = w.copy(); tt = np.maximum.accumulate(w - 4*s_**2); N[1:] = np.maximum(N[1:], tt[:-1] + 4*s_[1:]**2)
        for q_ in range(1, 8): N[q_:n - q_] = np.maximum(N[q_:n - q_], 0.5*(w[2*q_:] + w[:n - 2*q_]) + 4*(q_/n)**2)
        d = np.max(N - w); w = N
        if d < 1e-10: break
    print("n", n, " max|w-(16s-4s^2)| =", round(float(np.max(np.abs(w - 16*s_ + 4*s_**2))), 4))

print("== 4. C(c): formula (1.6)-(1.7) of arXiv:0803.2247 for the Carleson embedding against the equation")
mp.dps = 40; random.seed(3)
def BC(f, F, M):
    a = findroot(lambda a: ((1 - 2*a*(1 - M))/(1 - 2*a))**2*(1 - 4*a)/(1 - 4*a*(1 - M)) - f*f/F, (mpf(0), mpf(1)/4), solver='anderson', maxsteps=400, tol=mpf(10)**-70)
    return M*F/((1 - 2*a)**2*(1 - 4*a*(1 - M)))
h = mpf(10)**-9; top = mpf(0); low = mpf(10)
for _ in range(15):
    f_ = mpf(random.uniform(0.1, 1)); q0 = [f_, f_*f_*(1 + mpf(random.uniform(0.02, 5))), mpf(random.uniform(0.03, 0.97))]
    def S(i, a, j, c):
        y = list(q0); y[i] += a*h; y[j] += c*h; return BC(*y)
    Hs = matrix(3, 3)
    for i in range(3):
        for j in range(3): Hs[i, j] = (S(i, 1, i, 0) - 2*BC(*q0) + S(i, -1, i, 0))/h**2 if i == j else (S(i, 1, j, 1) - S(i, 1, j, -1) - S(i, -1, j, 1) + S(i, -1, j, -1))/(4*h*h)
    top = max(top, abs(max(eigsy(Hs, eigvals_only=True)))); low = min(low, (S(2, 1, 2, 0) - S(2, -1, 2, 0))/(2*h) - f_**2)
print("largest eigenvalue of D^2B: max|.| =", mp.nstr(top, 3), " min(B_M-f^2) =", mp.nstr(low, 3))

print("== 5. C(d): V for c'>c against Vasyunin's Theorem 2_infinity; main inequality on the staircase")
ra = lambda c: findroot(lambda t: (1 - t)*exp(t) - 1/c, (mpf('1e-6'), 1 - mpf('1e-12')), solver='anderson', maxsteps=600, tol=mpf(10)**-70)
for c in (mpf('1.2'), mpf(4)/3, mpf(5)):
    a = ra(c); lam = 1 + sqrt(1 - 1/c); p_ = (log(2)/log(lam) + 1/a)/2; c1 = c*(1 + mpf('1e-4'))
    while p_ >= 1/ra(c1): c1 = (c + c1)/2
    a1_ = ra(c1); Kc = (1 - a1_)**p_/(1 - p_*a1_)
    def VV(y1, y2):
        s0 = findroot(lambda s0: c1*(1 + s0)*exp(-s0) - y1*exp(-y2), (-a1_ - mpf(10)**-30, mpf(0)), solver='anderson', maxsteps=900, tol=mpf(10)**-66); return exp(-p_*a1_)/(1 - p_*a1_)*(1 + p_*s0)*exp(p_*(y2 - s0))
    err = mpf(0); lo = mpf(10); hi = mpf(0)
    for _ in range(40):
        y2 = mpf(random.uniform(-1, 1)); q_ = 1 + (c - 1)*mpf(random.random()); y1 = q_*exp(y2)
        ro = findroot(lambda t: (1 - t)*exp(t) - q_/c1, (mpf(0), a1_ + mpf(10)**-30), solver='anderson', maxsteps=900, tol=mpf(10)**-66); vas = y1**p_*((1 - a1_)/(1 - ro))**p_*(1 - p_*ro)/(1 - p_*a1_)
        w_ = VV(y1, y2); err = max(err, abs(w_/vas - 1)); lo = min(lo, w_/y1**p_); hi = max(hi, w_/y1**p_/Kc)
    mu = (mpf(2)**(1/p_) + lam)/2; X = lambda k_: (mu**k_/(2 - mu), (k_ + 1)*log(mu))
    print("c", mp.nstr(c, 5), "ln2/ln(lambda)", mp.nstr(log(2)/log(lam), 9), "< p", mp.nstr(p_, 9), "< 1/a", mp.nstr(1/a, 9), "| rel. err.", mp.nstr(err, 2), "| V/x1^p >=", mp.nstr(lo, 5), "V/(K x1^p) <=", mp.nstr(hi, 5),
          "| staircase constant/c", mp.nstr(X(0)[0]*exp(-X(0)[1])/c, 6), "defect of main ineq.", mp.nstr(VV(*X(0)) - (1 + VV(*X(1)))/2, 4))

print("== 6. Theorem A with drift, bonus and four chord directions on [0,1]^2: all internal moves against the shortest moves")
n = 32; g_ = np.arange(n + 1)/n; Y, Mm = np.meshgrid(g_, g_, indexing='ij'); kk = 1.2*np.sin(6*Y)**2 + 0.1; g0 = 0.5*np.cos(9*Y)*np.sin(5*Mm) + 0.2*Y
def solve(moves, drifts):
    B = g0.copy()
    for it in range(200000):
        N = B.copy()
        for a, b_ in moves:
            ib = abs(b_); c = (slice(a, n + 1 - a), slice(ib, n + 1 - ib)); N[c] = np.maximum(N[c], 0.5*(B[2*a:, ib + b_:n + 1 - ib + b_] + B[:n + 1 - 2*a, ib - b_:n + 1 - ib - b_]))
        for m in drifts: N[:, m:] = np.maximum(N[:, m:], B[:, :n + 1 - m] + kk[:, m:]*m/n)
        d = np.max(N - B); B = N
        if d < 1e-13: return B
dirs = [(1, 0), (0, 1), (1, 1), (1, -1)]; B1 = solve([(a*j, b_*j) for a, b_ in dirs for j in range(1, n//2 + 1)], range(1, n + 1)); B2 = solve(dirs, [1])
print("max difference:", np.max(abs(B1 - B2)), " max(B-g):", round(float(np.max(B1 - g0)), 3))
