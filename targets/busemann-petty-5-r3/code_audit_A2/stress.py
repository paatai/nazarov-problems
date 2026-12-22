# Curated by Paata Ivanisvili
# Audit of constructor_A2.md: Theorem E (a) with random Lambda, Theorem E (b), Lemmas 3 and 4 on random polytopes, also not symmetric and far from the ball (floating point).
import numpy as np
from numpy.polynomial import Polynomial as Po
from scipy.spatial import ConvexHull
rng = np.random.default_rng(11)
def grid(m):
    z, g = np.polynomial.legendre.leggauss(m); ph = (np.arange(2*m) + .5)*np.pi/m; Z, F = np.meshgrid(z, ph, indexing='ij'); s = np.sqrt(1 - Z*Z)
    return np.stack([s*np.cos(F), s*np.sin(F), Z], -1).reshape(-1, 3), np.repeat(g/2, 2*m)/(2*m)
U, W = grid(110); E = lambda f: np.sum(W*f)
def body(P):
    H = ConvexHull(P); A = H.equations[:, :3]/(-H.equations[:, 3:]); T = U@P.T; j = T.argmax(1); h = T.max(1); X = P[j]; T = U@A.T; i = T.argmax(1); rho = 1/T.max(1)
    gp = X/h[:, None] - U; gf = -(A[i]*rho[:, None] - U); return h, np.linalg.norm(X, axis=1), rho, np.sum(gp*gp, 1), np.sum(gf*gf, 1), np.sum(gp*gf, 1)
mb1 = mb2 = ma = m3 = m4 = np.inf; nb = 0; top = 0
for t in range(260):
    k = int(rng.integers(6, 60)); P = rng.normal(size=(k, 3)); P /= np.linalg.norm(P, axis=1)[:, None]*(1 + rng.uniform(0, .8)*rng.uniform(size=(k, 1))); P = P@np.diag(np.exp(rng.uniform(-1, 1, 3)*rng.choice([0, .3, 1])))
    if t % 2: P = np.vstack([P, -P])
    else: P = P + rng.uniform(-.25, .25, 3)
    if ConvexHull(P).equations[:, 3].max() > -.05: continue                    # 0 well inside
    h, R, rho, ps, pf, pp = body(P); nb += 1; e, Ds, Df = E(np.log(h/rho)), E(ps), E(pf); mb1, mb2 = min(mb1, (Ds - e)/Ds), min(mb2, (Df - e)/Df); top = max(top, h.max()/h.min())
    Om = h.max()**3; g2 = ps*h*h; base = E(2*(R - h)/h + 2*R*g2/h**3); w = np.log(h.max()/h.min()); m3 = min(m3, (2*e - (1 - w)*Df + E(pp))/Df)
    for q in range(12):
        a = rng.normal(size=3); a /= np.linalg.norm(a); x = U@a; g = Po(rng.normal(size=5)); d1 = g.deriv(); d2 = d1.deriv(); y = Po([0, 1]); o = 1 - y*y; K = 2*d1*d2*o - 3*y*d1*d1
        Q = (o*d1*d1 + o*K.deriv() - 2*y*K)(x); L = (o*d2 - 2*y*d1)(x); lin, qu = E(R*R*L), E(h*Q); assert qu > -1e-4*abs(E(np.abs(h*Q)))
        s = -lin/(2*Om*qu); ma = min(ma, (base + 2*s*lin + 2*Om*s*s*qu - Df)/Df)      # best multiple of this Lambda
        be = rng.uniform(0, 4); ka = h.max()**3/(2 + be); s = -lin/(2*ka*qu); m4 = min(m4, ((1 + 2*np.exp(w) + 2*be)*Ds + s*lin + ka*s*s*qu - Df - 2*be*e)/Df)
print('%d bodies, largest max h/min h = %.1f' % (nb, top)); print('smallest relative slack: (b) first %.4f, second %.4f ; (a) with the best multiple of random Lambda %.4f ; Lemma 3 %.4f ; Lemma 4 %.4f' % (mb1, mb2, ma, m3, m4))
# ball cut by many disjoint caps: equality in (b) and in (a) with Lambda = 0 ; polar body: equality in the second inequality of (b)
C = rng.normal(size=(4000, 3)); C /= np.linalg.norm(C, axis=1)[:, None]; cen = []
for c in C:
    if all(c@d < np.cos(.52) for d in cen): cen.append(c)
cen = np.array(cen); ep = .25; U, W = grid(700); D = U@cen.T; j = D.argmax(1); s = np.arccos(np.clip(D.max(1), -1, 1)); cut = s < ep
lh = np.where(cut, np.log(np.cos(ep - s)), 0); lr = np.where(cut, np.log(np.cos(ep)/np.cos(s)), 0); t1 = np.where(cut, np.tan(ep - s)**2, 0); t2 = np.where(cut, np.tan(s)**2, 0); h = np.exp(lh)
print('ball without %d caps of radius %.2f: e/D_psi = %.5f ; (a), Lambda = 0: left/right = %.5f' % (len(cen), ep, E(lh - lr)/E(t1), E(t2)/E(2*(1 - h)/h + 2*t1/h)))
