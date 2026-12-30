# Curated by Paata Ivanisvili
# (1) Lemma 9.4 (both symmetrization identities) for random points and directions in R^d;
# (2) the energy identities (half), (local), (odd), (virial) for an elongated anisotropic density in R^3, by a discrete analogue:
#     for point masses all identities hold exactly if the triples with two equal points are left out, which is what a bounded density does;
# (3) Tricomi's identity on the line: principal values give (pi^2/3) int phi^3, so (half) fails there;
# (4) the three-point sums of Remark 9.23 and the integral pi^2/2 of Remark 9.24.
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(1)
K = lambda v: v/np.sum(v*v, -1, keepdims=True)
err = 0
for d in (2, 3, 4, 6):
    for _ in range(300):
        x, y, z, e = rng.normal(size=(4, d))
        a, b = y-x, z-x
        Q, _r = np.linalg.qr(np.stack([a, b], 1)); pe = Q.T@e
        area = 0.5*np.sqrt(max(a@a*(b@b)-(a@b)**2, 0))
        c = 4*area/np.linalg.norm(a)/np.linalg.norm(b)/np.linalg.norm(y-z)
        cyc = [(x, y, z), (y, z, x), (z, x, y)]
        s1 = sum(K(q-p)@K(r-p) for p, q, r in cyc); s2 = sum((e@K(q-p))*(e@K(r-p)) for p, q, r in cyc)
        err = max(err, abs(s1-c*c/2)/(1+c*c), abs(s2-pe@pe*c*c/4)/(1+c*c*(pe@pe)))
print('(1) largest relative error of the two identities: %.1e' % err)
n = 220; X = rng.normal(size=(n, 3))*np.array([6., 1., .3]); w = rng.uniform(.5, 1.5, n)/n
ph = np.exp(-np.sum(X**2, 1)/40); f = np.exp(-np.sum((X-1)**2, 1)/4)
D = X[None, :, :]-X[:, None, :]; r2 = np.sum(D*D, 2); np.fill_diagonal(r2, 1); KK = D/r2[:, :, None]   # KK[i,j] = K(x_j-x_i), 0 on the diagonal
def R(g): return np.einsum('ijk,j->ik', KK, g*w)
def off(g): return np.einsum('ij,j->i', 1/r2-np.eye(n), (g*w)**2)     # diagonal terms y=z of |R(g mu)|^2
def offc(g, h): return np.einsum('ij,j->i', 1/r2-np.eye(n), g*h*w*w)
Rp, Rf = R(ph), R(f)
tot = np.sum((np.sum(Rp**2, 1)-off(ph))*ph*w)
for e in np.eye(3):
    diag = np.einsum('ij,j->i', (KK@e)**2, (ph*w)**2)
    print('(2) direction', e, ': share of the off-diagonal energy = %.4f (must be <= 1/2)' % (np.sum(((Rp@e)**2-diag)*ph*w)/tot))
print('(2) virial: %.6e  against %.6e' % (np.sum(np.sum(X*Rp, 1)*ph*w), -0.5*(np.sum(ph*w)**2-np.sum((ph*w)**2))))
def H(g, x):      # p.v. int g(y)/(y-x) dy
    return quad(lambda t: (g(x+t)-g(x-t))/t, 0, 12, limit=400, epsabs=1e-12)[0]
g = lambda t: np.exp(-t*t)*(1+.5*np.sin(t))
L = quad(lambda x: H(g, x)**2*g(x), -7, 7, limit=200, epsabs=1e-9)[0]
print('(3) int (p.v.)^2 phi = %.8f, pi^2/3 int phi^3 = %.8f' % (L, np.pi**2/3*quad(lambda x: g(x)**3, -7, 7)[0]))
for s in (.5, 1.5):
    k = lambda v: v/abs(v)**(s+1)
    print('(4) s=%.1f: sum over 0,1,2 = %.6f, 2^(1-s)-1 = %.6f' % (s, k(1)*k(2)+k(1)*k(-1)+k(-2)*k(-1), 2**(1-s)-1))
I = quad(lambda u: np.log(abs((1+u)/(1-u)))/u, 0, 1)[0]*2
print('(4) int |log|(1-u)/(1+u)|| du/u = %.8f, pi^2/2 = %.8f' % (I, np.pi**2/2))
