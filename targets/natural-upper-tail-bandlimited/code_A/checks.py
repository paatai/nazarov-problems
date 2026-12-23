# Curated by Paata Ivanisvili
# Sanity checks for constructor_A.md (numerical evidence only; not used in any proof).
# (1) Kergin interpolation with doubled real nodes: values, gradients, bound of Lemma 5.1(iii).
# (2) orbit averages on the complexified sphere S^2, formula (9.1).
# (3) sphere window, (G3)(b),(c),(d).
# (4) determinants: one box (Lemma 5.3) and decoupling of boxes of different sizes (Lemma 5.4) on R^2, band = disc.
# (5) averaging lemma 4.3: ratio avg(ell) / s for the smallest G allowed by property (H), several configurations.
import numpy as np, math, itertools, time
from mpmath import mp, mpf, matrix, det, besselj, log, quad
rng = np.random.default_rng(1)
t0 = time.time()

# ---------- (1) Kergin on exponentials: K e_zeta(z) = p(z.zeta), p = Hermite interpolant of exp ----------
def divdiff_exp(w):
    # divided differences exp[w0], exp[w0,w1], ... by the exponential of a bidiagonal matrix
    from scipy.linalg import expm
    n = len(w)
    A = np.diag(np.array(w, dtype=complex)) + np.diag(np.ones(n-1), 1)
    return expm(A)[0, :]
def kergin_exp(nodes, zeta, z):
    w = nodes @ zeta; dd = divdiff_exp(w); x = z @ zeta
    s = 0; p = 1
    for j in range(len(w)):
        s += dd[j]*p; p *= (x - w[j])
    return s
def test_kergin(k=6, m=2, r=1.0, nterms=5):
    pts = rng.normal(size=(k, m)); pts = r*pts/np.maximum(1, np.linalg.norm(pts, axis=1))[:, None]*rng.random((k, 1))
    pts[1] = pts[0] + 1e-3*rng.normal(size=m)      # a close pair
    nodes = np.repeat(pts, 2, axis=0)
    zs = [rng.normal(size=m)+1j*rng.normal(size=m) for _ in range(nterms)]
    cs = rng.normal(size=nterms)
    f = lambda z: sum(c*np.exp(z@zeta) for c, zeta in zip(cs, zs))
    Kf = lambda z: sum(c*kergin_exp(nodes, zeta, z) for c, zeta in zip(cs, zs))
    ev = max(abs(f(p)-Kf(p)) for p in pts)
    h = 1e-5; eg = 0
    for p in pts:
        for e in np.eye(m):
            gf = (f(p+h*e)-f(p-h*e))/(2*h); gK = (Kf(p+h*e)-Kf(p-h*e))/(2*h)
            eg = max(eg, abs(gf-gK))
    sup_small = 0; sup_big = 0
    for _ in range(400):
        u = rng.normal(size=m)+1j*rng.normal(size=m); u /= np.linalg.norm(u)
        sup_small = max(sup_small, abs(Kf(r*u))); sup_big = max(sup_big, abs(f(12*r*u)))
    return ev, eg, sup_small, 2*sup_big
print("(1) Kergin: max |f-Kf|, max |grad f - grad Kf| at nodes; sup_{|z|<=r}|Kf| versus 2 sup_{|z|=12r}|f| (sampled)")
for k in (2, 4, 6):
    print("   k=%d  %.1e  %.1e   %.3g <= %.3g" % ((k,)+test_kergin(k)))

# ---------- (2) orbit averages on S^2 ----------
from scipy.special import sph_harm_y, eval_legendre
def rand_rot():
    q = rng.normal(size=4); q /= np.linalg.norm(q); a, b, c, d = q
    return np.array([[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)], [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)], [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]])
# use zonal harmonics Y_l^{(e)}(x) = P_l(x.e), norm^2 = 4 pi/(2l+1); h = sum_l a_l P_l(x.e_l)
ls = [2, 3, 5]; es = [rng.normal(size=3) for _ in ls]; es = [e/np.linalg.norm(e) for e in es]; al = [1.0, -0.7+0.4j, 0.5]
def Pl(l, x):  # Legendre polynomial at complex x
    c = np.zeros(l+1); c[l] = 1; return np.polynomial.legendre.legval(x, c)
t = 0.35; a = math.cosh(t)*np.array([1., 0, 0]); b = math.sinh(t)*np.array([0, 1., 0]); z = a+1j*b
acc = []
for _ in range(60000):
    R = rand_rot(); y = R@z; acc.append(abs(sum(al[i]*Pl(l, y@es[i]) for i, l in enumerate(ls)))**2)
lhs = np.mean(acc); err = np.std(acc)/math.sqrt(len(acc))
rhs = sum(abs(al[i])**2*(4*math.pi/(2*l+1))*Pl(l, math.cosh(2*t)).real for i, l in enumerate(ls))/(4*math.pi)
print("(2) orbit average on S^2: Monte Carlo %.4f +- %.4f, formula (9.1) %.4f" % (lhs, err, rhs))

# ---------- (3) sphere window ----------
def window_test(T=4000., r=2.0, C9=60, cs=0.1):
    N = math.ceil(C9*r); n = math.ceil(cs*T/N); l0 = int(0.5*T)
    c = np.array([0., 0, 1]); csh = np.array([1., 0, 0])
    def logW(z):
        w = z@c; th = np.arccos(w+0j)
        D = np.sin(n*th/2)/(n*np.sin(th/2)) if abs(th) > 1e-12 else 1.0
        return l0*math.log(abs(z@c+1j*(z@csh))) + 2*N*math.log(max(abs(D), 1e-300)), abs(th.imag)
    def chart(cp, s):
        # orthographic chart at cp
        q, _ = np.linalg.qr(np.column_stack([cp, rng.normal(size=(3, 2))])); O = q[:, 1:3]
        w = s/T; return O@w+np.sqrt(1-w@w+0j)*cp
    lo = min(logW(chart(c, 12*r*(u/np.linalg.norm(u))))[0] for u in (rng.normal(size=(300, 2))+1j*rng.normal(size=(300, 2))))
    viol = 0; worst = -1e9; viol_im = 0
    for _ in range(3000):
        th = rng.random()*math.pi; ph = rng.random()*2*math.pi
        cp = np.array([math.sin(th)*math.cos(ph), math.sin(th)*math.sin(ph), math.cos(th)]); D = T*th
        if D < 1: continue
        u = rng.normal(size=2)+1j*rng.normal(size=2); s = u/np.linalg.norm(u)*min(D/8, T/8)*rng.random()
        z = chart(cp, s); lw, imth = logW(z)
        bound = 3*np.linalg.norm(s) + 2*N*math.log(5*N/(cs*D)) if True else 0
        worst = max(worst, lw-bound); viol += lw > bound+1e-6; viol_im += imth > np.linalg.norm(z.imag)+1e-9
    return lo/r, viol, viol_im, worst
print("(3) sphere window: min log|W|/r on |s|=12r: %.2f; violations of (d): %d; of |Im theta|<=|Im z|: %d; worst margin %.1f" % window_test())

# ---------- (4) determinants on R^2, spectral measure = normalized disc: K(x)=2J_1(|x|)/|x| ----------
mp.dps = 60
def Kjet(x, y):
    # covariance block (3x3) of (F, dF)(p), (F, dF)(q), with d = p-q=(x,y): via power series in rho^2 or Bessel functions
    rho = mp.sqrt(x*x+y*y)
    if rho < mpf('1e-25'):
        k0, k1, k2 = mpf(1), -mpf(1)/4, mpf(1)/24*1   # K = k0 + k1' ...
        g1, g2 = -mpf(1)/4, mpf(1)/24
    else:
        g0 = 2*besselj(1, rho)/rho
        g1 = -2*besselj(2, rho)/rho**2      # (1/rho) d/drho
        g2 = 2*besselj(3, rho)/rho**3
        k0 = g0
    # K = G(rho); K_i = x_i g1 ; K_ij = delta g1 + x_i x_j g2
    v = (x, y)
    M = matrix(3, 3); M[0, 0] = k0
    for i in range(2):
        M[0, i+1] = -v[i]*g1; M[i+1, 0] = v[i]*g1
        for j in range(2):
            M[i+1, j+1] = -((g1 if i == j else 0)+v[i]*v[j]*g2)
    return M
def gram(P):
    n = len(P); G = matrix(3*n, 3*n)
    for a in range(n):
        for b in range(n):
            B = Kjet(P[a][0]-P[b][0], P[a][1]-P[b][1])
            for i in range(3):
                for j in range(3): G[3*a+i, 3*b+j] = B[i, j]
    return G
def pts_in_ball(c, r, k, mode):
    if mode == 'generic': Q = [(r*math.sqrt(rng.random()), 2*math.pi*rng.random()) for _ in range(k)]; Q = [(q*math.cos(t), q*math.sin(t)) for q, t in Q]
    if mode == 'line': Q = [(-r+2*r*(i+0.5)/k, 0.0) for i in range(k)]
    if mode == 'cluster': Q = [(0.01*r*rng.normal(), 0.01*r*rng.normal()) for _ in range(k)]
    return [(mpf(c[0]+q[0]), mpf(c[1]+q[1])) for q in Q]
def ell_sum(P, r): return sum(log(4*r/mp.sqrt((p[0]-q[0])**2+(p[1]-q[1])**2)) for p, q in itertools.combinations(P, 2))
print("(4a) one box, m=2: (-log det Gamma - 12 sum ell)/(k r)  [Lemma 5.3: bounded above]")
for r in (1, 2, 4, 6):
    k = r; row = []
    for mode in ('generic', 'line', 'cluster'):
        P = pts_in_ball((0, 0), r, k, mode); row.append(float((-log(det(gram(P)))-12*ell_sum(P, r))/(k*r)))
    print("    r=k=%d  generic %.2f  line %.2f  cluster %.2f" % (r, *row))
print("(4b) decoupling: log det Gamma - sum log det Gamma_i for one big box and small boxes at distance L*(r+1)")
for L in (1.5, 3, 6):
    big = pts_in_ball((0, 0), 5, 5, 'line'); D = L*6
    small = [pts_in_ball((D*math.cos(t), D*math.sin(t)), 1, 1, 'generic') for t in np.arange(6)*math.pi/3]
    tot = log(det(gram(big+[p for S in small for p in S]))); parts = log(det(gram(big)))+sum(log(det(gram(S))) for S in small)
    print("    L=%.1f: %.3f   (sum k_i r_i = %d)" % (L, float(tot-parts), 25+6))

# ---------- (5) averaging lemma ----------
def averaging(Y, r, CH=8.0, c=1/8):
    n = len(Y); d = np.linalg.norm(Y[:, None]-Y[None], axis=2); G = np.zeros(n); m = 2
    # smallest-type G: greedily raise G so that (H) holds at every dyadic scale
    for t in range(0, 40):
        rho = 2*r*2.0**(-t); inb = d <= rho; cnt = inb.sum(1)
        if cnt.max() < 2: break
        for x in np.argsort(-cnt):
            if cnt[x] < 2: continue
            lam = math.log(cnt[x]**(1/m)/(CH*rho))
            if lam < 1: continue
            need = c*cnt[x]**(1/m)*lam; idx = np.where(inb[x])[0]; have = (G[idx] >= need).sum(); miss = math.ceil(cnt[x]/2)-have
            if miss > 0:
                cand = idx[np.argsort(-G[idx])]; cand = [i for i in cand if G[i] < need][:miss]; G[cand] = need
    off = d+np.eye(n); el = np.log(4*r/off); avl = el[~np.eye(n, dtype=bool)].mean()
    return G.mean()/math.sqrt(n), avl
print("(5) averaging lemma, m=2, r=1: avg G / K^{1/2} and avg ell (their ratio must stay bounded below)")
K = 1600
conf = {'uniform': rng.normal(size=(K, 2))*0.3, 'one cluster 1e-6': 1e-6*rng.normal(size=(K, 2)),
        '40 clusters 1e-6': np.repeat(rng.normal(size=(40, 2))*0.3, 40, axis=0)+1e-6*rng.normal(size=(K, 2)),
        'Cantor-like': np.array([[sum(rng.integers(0, 2)*4.0**(-j) for j in range(1, 14)), sum(rng.integers(0, 2)*4.0**(-j) for j in range(1, 14))] for _ in range(K)]),
        'half in cluster': np.vstack([rng.normal(size=(K//2, 2))*0.3, 1e-9*rng.normal(size=(K//2, 2))])}
for name, Y in conf.items():
    nr = np.linalg.norm(Y, axis=1).max(); Y = Y/max(1, nr); a, b = averaging(Y, 1.0)
    print("    %-18s avgG/sqrt(K)=%.3f  avg ell=%.2f  ratio=%.3f" % (name, a, b, a/b))
print("time %.1fs" % (time.time()-t0))
