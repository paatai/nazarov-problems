# Curated by Paata Ivanisvili
# Theorem 3, own tests (floating point, no proof).
# (1) I_j I_{j-1} = pi/(2j), gamma_d = 1/((d-1) I_{d-2}), formula (4.3) by quadrature.
# (2) the inequality inside the proof of Lemma 4.1 holds for EVERY K in the class (not only maximal K): if x is a unit vector
#     with (4.2), x not in K, then <s(K_x),e> - q M(K_x) > |s(K)| - q M(K).  Random polytopes, d = 2, 3, 4, polar quadrature at x.
# (3) d = 3: values |s| for a few families (paper: a search gives 0.406);  d = 2: the half-disc and obtuse angles.
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma as G
I = lambda j: quad(lambda x: np.sin(x)**j, 0, np.pi/2, epsabs=1e-13)[0]
gam = lambda d: G(d/2)/(np.sqrt(np.pi)*G((d+1)/2))
print('max error of I_j I_{j-1} = pi/2j:', max(abs(I(j)*I(j-1)-np.pi/(2*j)) for j in range(1, 20)), ' of gamma_d:', max(abs(gam(d)-1/((d-1)*I(d-2))) for d in range(2, 20)))
rng = np.random.default_rng(0); err = 0
for _ in range(100):
    d = int(rng.integers(2, 12)); phi = rng.uniform(0, 1.5); ve = rng.uniform(-1, 1)*np.sin(phi); q = rng.uniform(0, .63); c = q/gam(d)
    err = max(err, abs(quad(lambda p: (d*(np.cos(p)*np.cos(phi)+np.sin(p)*ve)-c)*np.sin(p)**(d-1), 0, np.pi/2)[0]-(np.cos(phi)+d*I(d)*ve-np.pi*q/2)))
print('max error of (4.3):', err)
def dirs(d, n): U = rng.normal(size=(n, d)); U /= np.linalg.norm(U, axis=1)[:, None]; return np.vstack([U, -U])
def hs(P, U): return (U @ P.T).max(1)
low = 9; cnt = 0; neg = 0
ps = (np.arange(400)+.5)/400*np.pi/2
for d in (2, 3, 4):
    U = dirs(d, 40000)
    for _ in range(250):
        P = rng.normal(size=(rng.integers(d+1, 3*d+3), d)); P /= np.linalg.norm(P, axis=1)[:, None]
        if rng.random() < .3: P[1] = -P[0]
        # 0 in the hull?  min over directions of h must be >= 0
        if hs(P, U).min() < 0: continue
        s = d*(hs(P, U)[:, None]*U).mean(0); ns = np.linalg.norm(s)
        if ns < .02: continue
        e = s/ns; q = rng.choice([0, 0, .2, .4]); 
        for _ in range(4):
            f = rng.normal(size=d); f -= f @ e*e; f /= np.linalg.norm(f); lim = np.arctan(1/(d*I(d))); ph = rng.uniform(0, lim); x = np.cos(ph)*e+np.sin(ph)*f
            if not np.cos(ph)-d*I(d)*np.sin(ph) > np.pi*q/2+1e-3 or np.linalg.norm(P-x, axis=1).min() < 1e-3: continue
            V = rng.normal(size=(60, d)); V -= (V @ x)[:, None]*x; V /= np.linalg.norm(V, axis=1)[:, None]
            Y = np.cos(ps)[None, :, None]*x+np.sin(ps)[None, :, None]*V[:, None, :]; Y2 = Y.reshape(-1, d)
            F = np.maximum(Y2 @ x-hs(P, Y2), 0).reshape(60, -1); u = d*(Y2 @ e).reshape(60, -1)-q/gam(d)
            val = (F*u*np.sin(ps)**(d-2)).sum(1); nor = (F*np.sin(ps)**(d-2)).sum(1); cnt += 60; neg += int((val < 0).sum()); low = min(low, (val/nor).min())
print('Lemma 4.1: half-circles tested', cnt, ' negative integrals', neg, ' smallest normalized value', round(float(low), 4))
U = dirs(3, 30000)
def st(P): return np.linalg.norm(3*(hs(P, U)[:, None]*U).mean(0))
t = np.linspace(0, np.pi/2, 26); p = np.linspace(0, 2*np.pi, 50, endpoint=False); A, B = np.meshgrid(t, p)
X = np.c_[(np.sin(A)*np.cos(B)).ravel(), (np.sin(A)*np.sin(B)).ravel(), np.cos(A).ravel()]; E2 = np.array([[1., 0, 0], [-1, 0, 0]]); R = []
for a in np.linspace(.4, 1, 13):
    for b in np.linspace(.2, 1, 9): R.append((st(np.vstack([X[(X[:, 0]/a)**2+(X[:, 1]/b)**2 <= 1], E2])), 'two antipodal points + region', round(a, 2), round(b, 2)))
for al in np.linspace(.3, 1.5, 25):
    for k in (3, 48): T = np.c_[np.cos(2*np.pi*np.arange(k)/k), np.sin(2*np.pi*np.arange(k)/k), np.zeros(k)]; R.append((st(np.vstack([X[X[:, 2] >= np.cos(al)], T])), '%d points on the equator + cap' % k, round(al, 2), 0))
R.sort(key=lambda r: -r[0]); print('d = 3:', [(round(float(r[0]), 4),)+r[1:] for r in R[:3]], ' standard error about', round(float(3*.5/np.sqrt(60000)), 4))
print('d = 2, half-disc: s = (0, 1/pi); boundary points with obtuse phi in K: none, although tan(phi) <= 0 < 2/pi')
