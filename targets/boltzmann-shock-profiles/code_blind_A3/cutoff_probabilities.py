"""Curated by Paata Ivanisvili
Monte Carlo checks (evidence only) of the elementary facts used in blind_reconstruction_A3.md.
b even, bounded, mean 1; three examples: isotropic, peaked at cos = +-1, vanishing near +-1 (a band).
(1) lower bound  P_b(|v'|<=n, |v_*'|<=n) >= (d(v)+d(v_*))/(2 pi),  d = 1-|v|^2/n^2;
(2) upper bound  P_b(...) <= b_inf min(1, (n^2/2)(d+d_*)/(2 r |m|));   (3) P_b(|v'|<=R) <= b_inf R^2/r^2;
(4) E_b(|v'|/|v|)^{q'} <= C b_inf/q for slow partners;   (5) eigenvalues lambda_k = (1/2) int b P_k: max_{k>=1} |lambda_k| < 1."""
import numpy as np
from numpy.polynomial import legendre as L
rng = np.random.default_rng(7)
bs = {'isotropic': (lambda t: np.ones_like(t), 1.), 'peaked': (lambda t: np.where(np.abs(t) > .9, 10., 0.), 10.), 'band': (lambda t: np.where((np.abs(t) > .3) & (np.abs(t) < .5), 5., 0.), 5.)}
def sphere(k): x = rng.standard_normal((k, 3)); return x/np.linalg.norm(x, axis=1)[:, None]
S = sphere(400000)
def ball(): x = sphere(1)[0]; return x*rng.choice([rng.random()**(1/3), 1-10**rng.uniform(-4, 0)])
for name, (b, binf) in bs.items():
    lo = up = cap = 9.; upv = 0.; capv = 0.
    for _ in range(400):
        v, vs = ball(), ball(); m = (v+vs)/2; w = v-vs; r = np.linalg.norm(w)/2; wt = b(S@(w/(2*r))); d = 2-v@v-vs@vs
        vp = m+r*S; vq = m-r*S; ok = (np.einsum('ij,ij->i', vp, vp) <= 1) & (np.einsum('ij,ij->i', vq, vq) <= 1); p = (wt*ok).mean(); se = np.sqrt(max((wt*ok).var(), 1e-12)/len(S))
        lo = min(lo, (p+4*se)/(d/(2*np.pi))); ub = binf*min(1, d/2/(2*r*np.linalg.norm(m))); upv = max(upv, (p-4*se)/ub)
        R = rng.random()*2*r; capv = max(capv, ((wt*(np.linalg.norm(vp, axis=1) <= R)).mean()-4*binf/np.sqrt(len(S)))/(binf*min(1, R*R/r**2)))
    e = []
    for q in (10, 40, 160):
        v = np.array([.2, .9, .3]); vs = sphere(1)[0]*np.linalg.norm(v)/np.sqrt(q); m = (v+vs)/2; w = v-vs; r = np.linalg.norm(w)/2; e.append(q*(b(S@(w/(2*r)))*(np.linalg.norm(m+r*S, axis=1)/np.linalg.norm(v))**(2+q)).mean()/binf)
    t, wts = L.leggauss(4000); lam = [abs((wts*b(t)*L.legval(t, [0]*k+[1])).sum()/2) for k in range(1, 400)]
    print(f'{name}: (1) min p/((d+d*)/2pi) = {lo:.3f} (>=1);  (2) max p/bound = {upv:.3f} (<=1);  (3) max = {capv:.3f} (<=1);  (4) q E/b_inf for q=10,40,160: ' + ', '.join('%.2f' % x for x in e) + f';  (5) mean b = {(wts*b(t)).sum()/2:.4f}, max |lambda_k| = {max(lam):.4f}')
