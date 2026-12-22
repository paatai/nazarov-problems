# Sanity checks for blind_reconstruction_B.md (illustration only, the proof does not use them).
# 1. Loop model: u* = u0 + s*v with u0 = cos z2 - cos z1; v from a linear system; the nodal arc at 0.
# 2. Gaussian lemma: comparison of the lower bound with a Monte Carlo value of E Var(S | X_I).
# 3. One-point law: variance of the traceless Hessian of f_n on the sphere of radius kappa.
import numpy as np
from numpy.linalg import lstsq, eigh, norm
rng = np.random.default_rng(3)

# ---------- 1. loop model
def build_v(R=10.0, m=60):
    ang = np.linspace(0, 2*np.pi, m, endpoint=False)
    k = np.c_[np.cos(ang), np.sin(ang)]
    pts = [np.pi*np.array([a, b]) for a in range(-4, 5) for b in range(-4, 5)
           if (a-b) % 2 == 0 and 0 < np.hypot(a, b)*np.pi <= R]
    rows, rhs = [], []
    def val(p): return np.r_[np.cos(k@p), np.sin(k@p)]
    def dx(p, i): return np.r_[-k[:, i]*np.sin(k@p), k[:, i]*np.cos(k@p)]
    z = np.zeros(2)
    rows += [val(z), dx(z, 0), dx(z, 1)]; rhs += [0, 0, 0]
    for p in pts: rows.append(val(p)); rhs.append(-1)
    A = np.array(rows); c, *_ = lstsq(A, np.array(rhs, float), rcond=None)
    print('interpolation: points', len(pts), 'rank', np.linalg.matrix_rank(A), 'of', A.shape[0], 'residual', norm(A@c-np.array(rhs)))
    return lambda X, Y: sum(c[i]*np.cos(k[i, 0]*X+k[i, 1]*Y)+c[i+m]*np.sin(k[i, 0]*X+k[i, 1]*Y) for i in range(m))
v = build_v()
s0 = 0.02
u = lambda X, Y: np.cos(Y)-np.cos(X)+s0*v(X, Y)
from scipy.ndimage import label
g = np.linspace(-9, 9, 2401); X, Y = np.meshgrid(g, g, indexing='ij')
for beta in (-1e-3, 1e-3):
    lab, _ = label(u(X, Y)+beta > 0)
    i = np.argmin(abs(g-np.pi)); j = np.argmin(abs(g)); i2 = np.argmin(abs(g+np.pi))
    comp = lab == lab[i, j]
    x = X[comp]; y = Y[comp]
    print('beta', beta, ': positive component of (pi,0): x-range', x.min().round(2), x.max().round(2), 'y-range', y.min().round(2), y.max().round(2),
          '; joined to the cell at (-pi,0):', bool(lab[i, j] == lab[i2, j]))

# ---------- 2. Gaussian lemma
phi = lambda t: np.exp(-t*t/2)/np.sqrt(2*np.pi)
def test(D, nJ, nI):
    V = rng.normal(size=(D, nJ+nI)); V /= norm(V, axis=0)
    J = np.arange(nJ); I = np.arange(nJ, nJ+nI)
    G = V.T@V; Sig = (G**2).sum()-(nJ+nI)
    Q, _ = np.linalg.qr(V[:, I]); Wp = V[:, J]-Q@(Q.T@V[:, J]); K = Wp.T@Wp
    th = rng.uniform(-1, 1, nJ); sg = rng.choice([-1, 1], nJ)
    c2 = sg*th*phi(th)/2; c3 = sg*(th**2-1)*phi(th)/6
    low = 2*c2@(K**2)@c2+6*c3@(K**3)@c3
    # Monte Carlo of E Var(S|X_I): two copies with the same projection to E
    n = 4000; tot = 0
    for _ in range(n):
        z = rng.normal(size=D); PE = Q@(Q.T@z)
        a, b = rng.normal(size=D), rng.normal(size=D)
        a = PE+a-Q@(Q.T@a); b = PE+b-Q@(Q.T@b)
        f = lambda t: ((sg*(V[:, J].T@t-th)) > 0).sum()
        tot += (f(a)-f(b))**2/2
    print(f'D={D} |J|={nJ} |I|={nI} Sigma*={Sig:.1f}: chaos 2+3 bound {low/nJ:.4f}|J|, Monte Carlo {tot/n/nJ:.4f}|J|')
test(200, 30, 60); test(400, 30, 120); test(100, 30, 65)

# ---------- 3. one-point law on the sphere: E A^2 = 1/8 - 1/(4 kappa^2)
from numpy.polynomial import legendre as Le
for n in (5, 20, 60):
    kap2 = n*(n+1)
    # K(t)=P_n(cos(t/kappa)), 4th derivative at 0 gives E f_11^2 = 3/8 + O(kappa^-2)
    c = np.zeros(n+1); c[n] = 1
    P1, P2 = [Le.legval(1.0, Le.legder(c, m)) for m in (1, 2)]
    # P_n(cos s) = 1 - P1 s^2/2 + (P1/24 + P2/8) s^4 ; E f_11^2 (geodesic) = K''''(0)
    k4 = 24*(P1/24+P2/8)/kap2**2
    print('n', n, ': E f_11^2 =', round(k4, 6), ' predicted s^2+1/4 =', round(1/8-1/(4*kap2)+1/4, 6))
