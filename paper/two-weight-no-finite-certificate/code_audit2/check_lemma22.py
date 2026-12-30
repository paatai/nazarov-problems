# Curated by Paata Ivanisvili
# Test of Lemma 2.2 ("the condition of Cotlar and Sadosky ... finitely many auxiliary operators"). Evidence only.
# Dual form: for every eta != 0 and phi in I the matrix mu'(phi) mu'(phi)^* lies in the span of the matrices
# mu(xi) mu(xi+eta)^*, xi and xi+eta in the cone over I. The symbols are smooth but NOT analytic (bump functions),
# so that the span is not the space of all matrices and the known result for analytic symbols does not apply.
import numpy as np
rng = np.random.default_rng(2)

def bump(t, a, b):
    s = (2*t-a-b)/(b-a); out = np.zeros_like(t); i = np.abs(s) < 1
    out[i] = np.exp(-s[i]**2/(1-s[i]**2)); return out
systems = {
 'one operator, auxiliary bumps with disjoint supports': lambda t: np.array([np.ones_like(t), np.sin(t), bump(t, .1, .5), bump(t, .6, 1.1)], complex),
 'complex symbols, overlapping bumps': lambda t: np.array([np.ones_like(t), np.exp(1j*t), bump(t, .1, .7)*(1+1j*t), bump(t, .4, 1.2)+1j*bump(t, .5, .9)], complex),
 'm_1 itself a bump': lambda t: np.array([np.ones_like(t), bump(t, .2, .8), bump(t, .7, 1.3), np.cos(3*t)], complex)}
lo, hi = 0., 1.4                                             # the interval I
for name, mu, rmin in [(k, v, q) for k, v in systems.items() for q in (-1.5, 1.3)]:   # rmin = 1.3: only |xi| > 20, as in the proof
    d = lambda t, h=1e-5: (mu(t+h)-mu(t-h))/(2*h)
    worst, ranks, notall = 0., [], 0.
    for _ in range(12):
        ang = rng.uniform(0, 2*np.pi); eta = np.array([np.cos(ang), np.sin(ang)])
        n = 60000; t = rng.uniform(lo, hi, n); r = 10**rng.uniform(rmin, 2.5, n)
        x = r*np.cos(t)+eta[0]; y = r*np.sin(t)+eta[1]; s = np.arctan2(y, x); ok = (s > lo) & (s < hi); t, s, r = t[ok], s[ok], r[ok]
        a, b = mu(t), mu(s); M = np.einsum('in,jn->nij', a, b.conj()).reshape(len(t), -1)
        # large |xi|: the information is of second order in 1/|xi|; use also normalized second differences by orthogonalization
        w = 1.0; U, S, Vh = np.linalg.svd(M*w, full_matrices=False); rk = int((S > S[0]*1e-9).sum()); B = Vh[:rk]; ranks.append(rk)
        phi = np.concatenate([rng.uniform(lo+.05, hi-.05, 30), [np.clip((ang+np.pi/2-np.pi/2) % np.pi, lo+.05, hi-.05)]])   # last: eta parallel to omega(phi), eta.tau = 0
        D = d(phi)
        for k in range(len(phi)):
            v = np.outer(D[:, k], D[:, k].conj()).ravel(); nv = np.linalg.norm(v)
            if nv < 1e-9: continue
            res = np.linalg.norm(v-(v @ B.conj().T) @ B)/nv; worst = max(worst, res)
            g = rng.normal(size=16)+1j*rng.normal(size=16); notall = max(notall, np.linalg.norm(g-(g @ B.conj().T) @ B)/np.linalg.norm(g))
    print(f"{name}, |xi| > {10**rmin:.2f}: dimension of the span {min(ranks)}..{max(ranks)} of 16; largest distance of mu'mu'^* from the span {worst:.1e} (random matrix: up to {notall:.2f})")
