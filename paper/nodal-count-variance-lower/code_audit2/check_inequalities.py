# Curated by Paata Ivanisvili
# Numerical control (no proof depends on it) of: (3.3), the variance inequality of Lemma 2.5, the constants of Lemma 5.2,
# the zonal sums in Section 1.2, and the fractions of the first zero / J_0(3) used in Section 7.
import numpy as np
from numpy.polynomial import legendre as Leg
from scipy.special import jv, eval_legendre
rng = np.random.default_rng(11)
# --- (3.3): random unit vectors v_p, v_x (in dimension m), random weights
bad = 0; mn = 9.
for trial in range(400):
    m = int(rng.integers(2, 40)); J = int(rng.integers(1, 25)); X = 200; lam = 10**rng.uniform(0, 2)
    vJ = rng.normal(size=(J, m)); vJ /= np.linalg.norm(vJ, axis=1)[:, None]
    vX = rng.normal(size=(X, m)); vX /= np.linalg.norm(vX, axis=1)[:, None]
    w = rng.exponential(size=X)*10**rng.uniform(-4, 0)
    C = vJ.T@vJ; A = (vX.T*w)@vX; D = np.eye(m)+C+lam*A; Di = np.linalg.inv(D); B = Di@C@Di
    ev = np.linalg.eigvalsh((B+B.T)/2)
    om = (vJ@vJ.T)**2; om = om.sum(1)-1+lam*((vJ@vX.T)**2)@w
    ok = ev[0] > -1e-9 and ev[-1] <= 1+1e-9 and np.sum(B*B) <= J+1e-9 and np.sum(w*np.sum((vX@B)**2, 1)) <= J/lam+1e-9
    s = np.einsum('ij,jk,ik->', vJ, B, vJ)
    ok &= s >= np.sum((2+om)**-2.)-1e-9
    if om.sum() <= J: ok &= s >= J/9-1e-9; mn = min(mn, s/J)
    bad += (not ok)
print('(3.3): violations', bad, 'of 400; smallest sum<Bv,v>/|J| under the hypothesis', round(mn, 3), '(bound 0.111)')
# --- Lemma 2.5: exact chi^2 of the product densities against exp(5||B||^2)-1
bad = 0
for trial in range(2000):
    b = rng.uniform(-1/8, 1/8, size=int(rng.integers(1, 60))); s = 2*b+b*b
    bad += np.sum(-.5*np.log(1-s*s)) > 5*np.sum(b*b)+1e-12
print('Lemma 2.5: violations', bad, 'of 2000')
# --- Lemma 5.2: four zeros on the circle and distances 1/5, random quadratic + cubic/quartic perturbations with |Hess - diag(1,-1)| <= 1/8
def sup_dev(trials):
    w0 = w1 = 0; four = 0; n = 0
    th = np.linspace(0, 2*np.pi, 2001); c, s = np.cos(th), np.sin(th)
    for _ in range(trials):
        S = rng.normal(size=(2, 2)); S = (S+S.T)/2; S *= rng.uniform(0, 1/8)/np.linalg.norm(S, 2)
        z = rng.normal(size=2); z *= rng.uniform(0, .01)/np.linalg.norm(z); val = rng.uniform(-.01, .01)
        H = np.diag([1., -1.])+S; dy = np.stack([c-z[0], s-z[1]])
        u = val+.5*np.einsum('it,ij,jt->t', dy, H, dy); du = np.einsum('it,ij,jt->t', np.stack([-s, c]), H, dy)
        w0 = max(w0, np.max(np.abs(u-.5*np.cos(2*th)))); w1 = max(w1, np.max(np.abs(du+np.sin(2*th))))
        four += (np.count_nonzero(np.diff(np.sign(u[:-1]))) + (np.sign(u[0]) != np.sign(u[-2]))) == 4; n += 1
    return w0, w1, four, n
a = sup_dev(3000); print('Lemma 5.2: max deviations %.3f, %.3f (allowed 0.2); four sign changes in %d of %d' % a)
# --- zonal sums: k_L = sum_{a0 L<=m<=L}(2m+1)P_m / D
for L in (50, 200, 800):
    for a0 in (0., .5):
        m = np.arange(int(np.ceil(a0*L)), L+1); D = np.sum(2*m+1); th = np.linspace(0, np.pi, 6001); x = np.cos(th)
        co = np.zeros(L+1); co[m] = 2*m+1; K = Leg.legval(x, co)/D
        print('L=%d a0=%.1f: sup (1+L theta)|k| = %.3f; L|k(pi L)| = %.3f; L|P\'_{L+1}(-1)|/D = %.1f' % (L, a0, np.max((1+L*th)*np.abs(K)), L*abs(K[-1]), L*(L+1)*(L+2)/2/D))
print('J_0(3) = %.4f' % jv(0, 3.))
