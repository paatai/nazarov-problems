# Independent numerical checks of formulas in main.tex (first paper audit).
# Usage: nice -n 10 python3 check_paper.py > check_paper.txt      (one process, about two minutes)
import numpy as np, mpmath as mp
from scipy.special import gammaln, gammainc
from scipy.integrate import quad
np.seterr(all="ignore")
rng = np.random.default_rng(20261222)
G = float(mp.euler)
C0 = np.log(2*np.pi) - 1 - G


def head(t):
    print("\n" + t)


def q(s):
    t = 1 + np.pi*s/2
    return ((t*np.log(t) if t > 0 else 0.0) - t + 1)/np.pi


# ---------------------------------------------------------------- 1
head("1. Lemma 3.1 for three correlated variables, by quadrature in the mixing variables")
x, wx = np.polynomial.legendre.leggauss(56)
lo, hi = -34.0, 7.0
y = 0.5*(hi - lo)*x + 0.5*(hi + lo)
wy = 0.5*(hi - lo)*wx
U = np.exp(y)


def Phi(w, Gam, eps):
    """log E prod (|V_i|^2+eps_i^2)^(-w_i/2) for a circular Gaussian vector with covariance Gam"""
    a, b, c = np.meshgrid(U, U, U, indexing="ij")
    g = Gam
    e = np.diag(g).real
    det = (1 + a*e[0] + b*e[1] + c*e[2]
           + a*b*(e[0]*e[1] - abs(g[0, 1])**2)
           + a*c*(e[0]*e[2] - abs(g[0, 2])**2)
           + b*c*(e[1]*e[2] - abs(g[1, 2])**2)
           + a*b*c*np.linalg.det(g).real)
    f = np.exp(-eps[0]**2*a - eps[1]**2*b - eps[2]**2*c)/det
    f = f*a**(w[0]/2)*b**(w[1]/2)*c**(w[2]/2)
    val = np.einsum("ijk,i,j,k->", f, wy, wy, wy)
    return np.log(val) - sum(gammaln(np.array(w)/2))


worst = np.inf
for _ in range(12):
    A = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))
    Gam = A @ A.conj().T
    d = 1/np.sqrt(np.diag(Gam).real)
    Gam = d[:, None]*Gam*d[None, :]
    eps = rng.uniform(0.3, 1.0, 3)
    w = rng.uniform(0.7, 1.5, 3)
    dw = rng.uniform(0, 1.2, 3)
    a = rng.uniform(0, 1.2, 3)
    D = Phi(w + dw + a, Gam, eps) - Phi(w + dw, Gam, eps) - Phi(w + a, Gam, eps) + Phi(w, Gam, eps)
    worst = min(worst, D)
print("   smallest second increment in (3.2) over 12 random cases (must be >= 0): %.5f" % worst)
one = Phi(np.array([1.0, 1.2, 0.9]), np.eye(3), np.array([.5, .7, .6]))
sep = 0
for wi, ei in zip((1.0, 1.2, 0.9), (.5, .7, .6)):
    sep += np.log(quad(lambda t: np.exp(-t)*(t + ei**2)**(-wi/2), 0, np.inf)[0])
print("   test of the quadrature for independent variables: %.8f and %.8f" % (one, sep))
m = np.inf
M = -np.inf
for r2 in (0.1, 0.5, 0.9):
    for b in (0.5, 1, 3):
        for w in (0.3, 1.0, 1.7):
            M = max(M, float(mp.hyp2f1(-b/2, w/2, 1, r2)))
            m = min(m, float(mp.hyp2f1(0.45*b/3*2, w/2, 1, r2)))
print("   two variables without regularization: E|V|^b|W|^-w/(product) <= %.4f, E|V|^-w'|W|^-w/(product) >= %.4f" % (M, m))

# ---------------------------------------------------------------- 2
head("2. The number Sigma_N of Section 4.3: product formula and simulation")


def log_h(N):
    k = np.arange(0, N - 1)
    a = N - N*np.log(N) + gammaln(k + 1) + np.log(gammainc(k + 1, N))
    b = (k + 1 - N)*np.log(N) - np.log(N - 1 - k)
    return np.log(np.pi) + np.logaddexp(a, b)


def log_Sigma(N):
    n = N - 1
    return -n*np.log(np.pi) + gammaln(np.arange(0, N) + 1).sum() + N*N/2 + gammaln(N) + log_h(N).sum()


def roots_and_alpha(z):
    N = z.shape[1]
    c = z/np.exp(0.5*gammaln(np.arange(N) + 1))
    n = N - 1
    comp = np.zeros((z.shape[0], n, n), complex)
    comp[:, np.arange(1, n), np.arange(0, n - 1)] = 1
    comp[:, :, -1] = -c[:, :-1]/c[:, -1:]
    return np.linalg.eigvals(comp), np.abs(c[:, -1])


def disc_integral(rt, al, R2):
    """int over the disc of radius R of log|F_N exp(-|z|^2/2)|"""
    a2 = np.abs(rt)**2
    V = np.where(a2 <= R2, 0.5*R2*np.log(R2) + 0.5*(a2 - R2), 0.5*R2*np.log(np.maximum(a2, 1e-300)))
    return np.pi*(R2*np.log(al) + V.sum(1) - R2**2/4)


print("   N=2: formula %.6f, e^2(e^2+1)/4 = %.6f" % (np.exp(log_Sigma(2)), np.exp(2)*(np.exp(2) + 1)/4))
for N, m in ((2, 400000), (3, 400000), (4, 300000), (6, 200000)):
    z = (rng.normal(size=(m, N)) + 1j*rng.normal(size=(m, N)))
    z /= np.sqrt((np.abs(z)**2).sum(1))[:, None]
    rt, al = roots_and_alpha(z)
    I = disc_integral(rt, al, N)/(np.pi*N)
    v = np.exp(-2*N*I)
    print("   N=%d: formula %.5f, simulation %.5f +- %.5f" % (N, np.exp(log_Sigma(N)), v.mean(), v.std()/np.sqrt(m)))
for N in (50, 500, 5000, 50000):
    print("   N=%6d: (log Sigma_N - N log N)/N = %.6f   (limit log(2 pi) - 1 = %.6f)" %
          (N, (log_Sigma(N) - N*np.log(N))/N, np.log(2*np.pi) - 1))
print("   p(-2/pi) = (log 2pi - gamma)/pi = %.6f,  q(-2/pi) + (log 2pi - 1 - gamma)/pi = %.6f, difference p-q = %.5f" %
      ((np.log(2*np.pi) - G)/np.pi, q(-2/np.pi) + C0/np.pi, C0/np.pi))

# ---------------------------------------------------------------- 3
head("3. Exponential moments of the integral of U over discs (simulation) against the bounds of Theorem 1")
print("   s<0: L(s 1_D)/|D| <= p(s) by Lemma 4.4, so it must stay below q(s)+0.13033|s|; the limit p(s) must be at least q(s)")
NN = 34
m = 80000
z = (rng.normal(size=(m, NN)) + 1j*rng.normal(size=(m, NN)))/np.sqrt(2)
vals = {}
for R in (1.0, 1.7, 2.4):
    vals[R] = []
for i in range(0, m, 20000):
    rt, al = roots_and_alpha(z[i:i + 20000])
    for R in vals:
        vals[R].append(disc_integral(rt, al, R*R) + np.pi*R*R*G/2)
for s in (-0.5, -0.35, -0.2, 0.2, 0.4):
    row = []
    val = {}
    for R in vals:
        X = np.concatenate(vals[R])
        e = np.exp(s*X)
        val[R] = np.log(e.mean())/(np.pi*R*R)
        row.append("%.4f+-%.4f" % (np.log(e.mean())/(np.pi*R*R), e.std()/e.mean()/np.sqrt(m)/(np.pi*R*R)))
    sl = (val[2.4] - val[1.7])/(1/1.7 - 1/2.4)
    print("   s=%5.2f  R=1.0, 1.7, 2.4: %s | extrapolated in 1/R: %.3f | q=%.4f  upper bound %s | pi zeta(3)/8 s^2 = %.4f" %
          (s, "  ".join(row), val[2.4] + sl/2.4, q(s), "%.4f" % (q(s) + C0*abs(s)/2) if s < 0 else "-", np.pi*1.2020569/8*s*s))
X = np.concatenate(vals[2.4])
print("   mean of the integral over D(0,2.4) (must be 0): %.3f +- %.3f" % (X.mean(), X.std()/np.sqrt(m)))

# ---------------------------------------------------------------- 4
head("4. The critical process of Section 4.6: the estimates (ii), (iii) and (iv)")


def crit(N):
    k = np.arange(0, N)
    a = N - N*np.log(N) + gammaln(k + 1) + np.log(gammainc(k + 1, N))
    b = np.empty(N)
    b[:-1] = (k[:-1] + 1 - N)*np.log(N) + np.log((1 - 4.0**(k[:-1] + 1 - N))/(N - 1 - k[:-1]))
    b[-1] = np.log(np.log(4))
    return np.logaddexp(a, b)          # log(h'_k/pi), k=0..n


for N in (20, 80, 320):
    lh = crit(N)
    k = np.arange(0, N)
    n = N - 1
    lT = np.log(np.pi) + lh[n] + np.log(np.exp(gammaln(k + 1) - lh - np.log(np.pi) - (N*np.log(N) - N)).sum()) + N*np.log(N) - N
    out = []
    for frac in (0.0, 0.5, 0.95):
        yy = frac*N
        tot = 0
        for kk in range(n):
            f = lambda t: gammainc(kk + 1, t)*np.exp(N - N*np.log(N) + gammaln(kk + 1) - lh[kk])/t
            lowr = max(yy, 1e-12)
            val = np.log(N) - quad(f, lowr, N, limit=200, epsabs=1e-9)[0]
            g = lambda u: np.exp((kk + 1 - N)*(np.log(N) + u) - lh[kk])*u          # t = N e^u
            val += quad(g, 0, np.log(4), limit=200)[0]
            tot += val
        out.append(0.5*(tot - yy) - 0.5*(N*np.log(N) - N))
    print("   N=%4d: log E||T||^2 - (N log N - N) = %.3f = %.2f log N;   E log|T^(z)| - (N log N - N)/2 at |z|^2/N = 0, .5, .95: %s  (-log N /2 = %.3f)"
          % (N, lT - (N*np.log(N) - N), (lT - (N*np.log(N) - N))/np.log(N), "  ".join("%.3f" % u for u in out), -np.log(N)/2))
for N in (12, 24, 48):
    lh = crit(N)
    n = N - 1
    Rmax = 2*np.sqrt(N)
    xr, wr = np.polynomial.legendre.leggauss(500)
    # radial grid with a break at sqrt N
    r1 = 0.5*np.sqrt(N)*(xr + 1); w1 = 0.5*np.sqrt(N)*wr
    r2 = np.sqrt(N) + 0.5*(Rmax - np.sqrt(N))*(xr + 1); w2 = 0.5*(Rmax - np.sqrt(N))*wr
    rr = np.concatenate([r1, r2]); ww = np.concatenate([w1, w2])
    V = np.where(rr**2 <= N, rr**2 - N + N*np.log(N), N*np.log(rr**2))
    sig = 0.25
    x0 = np.sqrt(0.6*N)
    # Fourier coefficients in the angle of |x0 - r e^{i phi}|^(-2 sigma)
    t = np.minimum(rr, x0)/np.maximum(rr, x0)
    M = np.zeros((n, n))
    coef = [np.array([1.0])]
    c = np.ones(4000)
    for j in range(1, 4000):
        c[j] = c[j - 1]*(sig + j - 1)/j
    for d in range(0, n):
        # sum_j c_j c_{j+d} t^(2j+d)
        J = np.arange(0, 3000)
        S = np.array([np.dot(c[J]*c[J + d], tt**(2*J + d)) for tt in t])*np.maximum(rr, x0)**(-2*sig)
        for j in range(0, n - d):
            val = 2*np.pi*np.sum(ww*rr*rr**(2*j + d)*np.exp(-V - 0.5*(lh[j] + lh[j + d]) - np.log(np.pi))*S)
            M[j, j + d] = M[j + d, j] = val
    sgn, ld = np.linalg.slogdet(M)
    ld += sig*0.6*N
    print("   N=%4d, sigma=1/4, |z|^2=.6N: log E|T^(z)|^(-2 sigma) + sigma(N log N - N) = %.3f, Hadamard bound %.3f"
          % (N, ld + sig*(N*np.log(N) - N), np.log(np.diag(M)).sum() + sig*0.6*N + sig*(N*np.log(N) - N)))

# ---------------------------------------------------------------- 5
head("5. Lemma 4.6: C_H^2 K_S - delta sigma sigma* exp(delta z w*) is positive semidefinite")
H = 3.0
delta = 1 - np.pi/H**2


def kap_sigma(z):
    """sigma function of H Z^2 times exp(-pi|z|^2/(2H^2)), with its phase (theta series)"""
    u = z/H
    qn = np.exp(-np.pi)
    th = np.zeros_like(u, complex)
    for nn in range(0, 12):
        th += 2*(-1)**nn*qn**((nn + .5)**2)*np.sin((2*nn + 1)*np.pi*u)
    th1p = sum(2*np.pi*(-1)**nn*(2*nn + 1)*qn**((nn + .5)**2) for nn in range(12))
    sg = H*np.exp(np.pi*u*u/2)*th/th1p          # eta_1 = pi for the square lattice with periods 1, i
    return sg*np.exp(-np.pi*np.abs(z)**2/(2*H*H))


zz = (rng.uniform(-6, 6, 4000) + 1j*rng.uniform(-6, 6, 4000))
k1, k2, k3 = np.abs(kap_sigma(zz)), np.abs(kap_sigma(zz + H)), np.abs(kap_sigma(zz + 1j*H))
print("   |sigma| exp(-pi|z|^2/2H^2) is periodic: max deviations %.1e, %.1e" % (np.abs(k1 - k2).max(), np.abs(k1 - k3).max()))
CH = np.abs(kap_sigma(np.linspace(0, H, 400)[:, None] + 1j*np.linspace(0, H, 400)[None, :])).max()*1.0001
S = np.array([H*(a + 1j*b) for a in range(-2, 3) for b in range(-2, 3)])
K = lambda a, b: np.exp(a[:, None]*b.conj()[None, :] - np.abs(a[:, None])**2/2 - np.abs(b[None, :])**2/2)
mn = np.inf
for _ in range(20):
    p = rng.uniform(-6, 6, 60) + 1j*rng.uniform(-6, 6, 60)
    KS = K(p, p) - K(p, S) @ np.linalg.solve(K(S, S), K(S, p))
    ph = kap_sigma(p)*np.exp(np.pi*np.abs(p)**2/(2*H*H))
    B = delta*ph[:, None]*ph.conj()[None, :]*np.exp(delta*p[:, None]*p.conj()[None, :] - np.abs(p[:, None])**2/2 - np.abs(p[None, :])**2/2)
    E = CH**2*KS - B
    mn = min(mn, np.linalg.eigvalsh((E + E.conj().T)/2).min())
print("   H=3, S = 25 lattice points, C_H=%.4f, smallest eigenvalue over 20 sets of 60 points: %.2e (>= 0 up to rounding)" % (CH, mn))

# ---------------------------------------------------------------- 6
head("6. Lemma 4.7 for N=1 and N=2: Var(X) <= E sum |d_k X|^2 and the identity for the Laplacian")
qs = np.linspace(-0.9, 0.9, 13)
zq = (qs[:, None] + 1j*qs[None, :]).ravel()
wq = (1.8**2)/len(zq)*np.ones(len(zq))
s = -0.5
for eps in (0.5, 0.05, 0.005):
    # N=1: everything is a function of x=|zeta_0|^2
    wt = np.exp(-np.abs(zq)**2)
    Xf = lambda x: np.sum(wq*0.5*np.log(x*wt + eps**2))
    D2 = lambda x: x*np.sum(wq*0.5*wt/(x*wt + eps**2))**2
    ZD = lambda x: np.sum(wq*0.5*x*wt/(x*wt + eps**2))
    La = lambda x: np.sum(wq*0.5*wt*eps**2/(x*wt + eps**2)**2)
    pts = [0] + list(np.geomspace(1e-7, 40, 60))
    I = lambda f: sum(quad(lambda x: f(x)*np.exp(-x + s*Xf(x)), u, v, limit=100)[0] for u, v in zip(pts[:-1], pts[1:]))
    Z = I(lambda x: 1)
    m1 = I(Xf)/Z
    print("   N=1 eps=%.3f, quadrature: Var %.5f <= E|dX|^2 %.5f;  |s|E|dX|^2 + E zeta.dX = %.6f, E Laplacian = %.6f"
          % (eps, I(lambda x: Xf(x)**2)/Z - m1**2, I(D2)/Z, (abs(s)*I(D2) + I(ZD))/Z, I(La)/Z))
for N in (2,):
    for eps in (0.5, 0.1):
        m = 200000
        ze = (rng.normal(size=(m, N)) + 1j*rng.normal(size=(m, N)))/np.sqrt(2)
        B = np.array([zq**k for k in range(N)])*np.exp(-np.abs(zq)**2/2)
        X = np.zeros(m); D = np.zeros((m, N), complex); L = np.zeros(m); Q0 = np.zeros(m)
        for i in range(len(zq)):
            f = ze @ B[:, i]
            a2 = np.abs(f)**2 + eps**2
            X += wq[i]*0.5*np.log(a2)
            D += wq[i]*(0.5*f.conj()/a2)[:, None]*B[:, i][None, :]
            L += wq[i]*0.5*eps**2/a2**2*(np.abs(B[:, i])**2).sum()
        W = np.exp(s*X); W /= W.sum()
        ex = lambda f: (W*f).sum()
        var = ex(X**2) - ex(X)**2
        gr = ex((np.abs(D)**2).sum(1))
        zd = ex((ze*D).sum(1).real)
        dif = abs(s)*(np.abs(D)**2).sum(1) + (ze*D).sum(1).real - L
        se = np.sqrt((W**2*(dif - ex(dif))**2).sum())
        print("   N=%d eps=%.2f, simulation: Var %.4f <= E|dX|^2 %.4f;  |s|E|dX|^2 + E zeta.dX - E Laplacian = %.4f +- %.4f" % (N, eps, var, gr, ex(dif), se))

# ---------------------------------------------------------------- 7
head("7. Section 8: the functional, the normalization of the density of the zeros, the constants")
# hole in the unit disc: b = const for |y|<1, mass M=e on the circle |y|=1
M = np.e
b = lambda r: 0.5*r*r if r*r >= M else (M*np.log(r/np.sqrt(M)) + M/2 if r > 1 else M*np.log(1/np.sqrt(M)) + M/2)
v = lambda r: b(r) - r*r/2
dv = lambda r: (M/r - r) if 1 < r < np.sqrt(M) else (-r if r < 1 else 0)
E1 = quad(lambda r: dv(r)**2*r, 0, 1)[0] + quad(lambda r: dv(r)**2*r, 1, np.sqrt(M))[0]
E2 = quad(lambda r: abs(v(r))*r, 0, 1)[0] + quad(lambda r: abs(v(r))*r, 1, np.sqrt(M))[0]
print("   energy of the hole event for the unit disc: %.6f, e^2/4 = %.6f" % (E1 + 4*E2, np.e**2/4))


def En(M):
    b1 = M*np.log(1/np.sqrt(M)) + M/2
    e1 = 0.25 + quad(lambda r: (M/r - r)**2*r, 1, np.sqrt(M))[0]
    e2 = quad(lambda r: (r*r/2 - b1)*r, 0, 1)[0] + quad(lambda r: (r*r/2 - M*np.log(r/np.sqrt(M)) - M/2)*r, 1, np.sqrt(M))[0]
    return e1 + 4*e2


print("   v(0) and energy for the masses M=2.5, e, 2.9: %s (M<e is not admissible, since v(0)>0; so M=e is the best mass)" %
      "; ".join("%.4f, %.5f" % (0.5*mm*(1 - np.log(mm)), En(mm)) for mm in (2.5, np.e, 2.9)))
lam, r = 0.6, 1.3
for N in (2, 3):
    # integral of the density: change of variables w -> b is N! to 1, tested by importance sampling
    m = 1500000
    sc = 1.2
    nu = 1.5
    ww = (rng.normal(size=(m, N)) + 1j*rng.normal(size=(m, N)))
    ww *= sc/np.sqrt(rng.gamma(nu, 1.0, size=(m, N)))/np.sqrt(2)
    dens = np.prod(nu/(np.pi*sc**2)*(1 + np.abs(ww)**2/sc**2)**(-nu - 1), axis=1)
    e = np.ones((m, 1), complex)
    for j in range(N):
        e = np.concatenate([e, np.zeros((m, 1))], 1) - np.concatenate([np.zeros((m, 1)), e*ww[:, j:j + 1]], 1)
    bk = e[:, ::-1]                                     # b_0..b_N
    k = np.arange(N)
    zeta = lam*r**(N - k)*np.exp(0.5*(gammaln(k + 1) - gammaln(N + 1)))*bk[:, :N]
    van = np.ones(m)
    for i in range(N):
        for j in range(i):
            van *= np.abs(ww[:, i] - ww[:, j])**2
    c = 2*N*np.log(lam) - gammaln(N + 1) - N*np.log(np.pi) + np.sum(2*(N - k)*np.log(r) + gammaln(k + 1) - gammaln(N + 1))
    vv = np.exp(c - (np.abs(zeta)**2).sum(1))*van/dens
    print("   N=%d: total mass of the density of the zeros %.4f +- %.4f" % (N, vv.mean(), vv.std()/np.sqrt(m)))
for beta in (2.0, 5.0):
    val = quad(lambda t: 0.5*t*t*2*t, 0, np.sqrt(beta))[0] + beta*(0.5*beta*np.log(beta) - 0.5*beta)
    print("   beta=%.0f: double integral of log|x-y| %.6f, kappa_beta %.6f" % (beta, val, beta**2*(0.5*np.log(beta) - 0.25)))
for rr in (10., 100., 1000.):
    beta = 3.0
    N = beta*rr*rr
    k = np.arange(0, int(N))
    c = -gammaln(N + 1) - N*np.log(np.pi) + np.sum(2*(N - k)*np.log(rr) + gammaln(k + 1)) - N*gammaln(N + 1) if N < 5e6 else np.nan
    print("   r=%5.0f, beta=3: -r^-4 log(constant of the density) = %.5f, kappa_beta = %.5f" % (rr, -c/rr**4, beta**2*(0.5*np.log(beta) - 0.25)))

# ---------------------------------------------------------------- 8
head("8. Section 7: sup of log(1+2E[(1+2|xi|)^(9x)-1])/Xi(x), and Xi(2x) <= 4 Xi(x)")
Xi = lambda x: x*np.log(2 + x)
best = 0
for x in np.concatenate([np.geomspace(1e-4, 1, 12), np.geomspace(1.5, 60, 12)]):
    lf = lambda t: 9*x*np.log1p(2*np.sqrt(t)) - t
    tm = max((9*x/2 + 1), 1.0)
    mx = max(lf(u) for u in np.linspace(0, 6*tm + 40, 4000))
    I = quad(lambda t: np.exp(lf(t) - mx), 0, 6*tm + 40, limit=400)[0]
    l = mx + np.log(I)
    val = l + np.log(2) if l > 30 else np.log(2*np.exp(l) - 1)
    best = max(best, val/Xi(x))
print("   sup over a grid in [1e-4,60]: %.2f (finite constant)" % best)
xs = np.geomspace(1e-6, 1e6, 2000)
print("   max Xi(2x)/Xi(x) = %.3f" % (Xi(2*xs)/Xi(xs)).max())
