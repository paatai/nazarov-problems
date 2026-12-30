# Curated by Paata Ivanisvili
# Close cases of Section 7 (best m): better ascent than thm5_hmd.py: 40 plane orbits, starts near the boundary of the simplex.
# Floating point lower bounds for h_{m,d}, no proof.
import numpy as np, sys
exec(open('thm5_hmd.py').read().split('for d in range(4, 14):')[0])
def run2(m, d, seed, K=40, steps=1500, logn=14):
    k = d-m; w = sample(m, logn, 3); rng = np.random.default_rng(seed)
    w0 = np.vstack([rng.dirichlet(np.full(m+1, .25), K//2), rng.dirichlet(np.ones(m+1), K-K//2)]); w0 = np.sort(np.maximum(w0, 1e-3), axis=1); w0 /= w0.sum(1, keepdims=True)
    c = (1-w0)/(2*np.sqrt((1-(w0**2).sum(1))/2))[:, None]*rng.uniform(.8, 1, (K, 1)); a = np.zeros_like(c); b = np.zeros_like(c); best = (0, None)
    for it in range(1, steps+1):
        T, j = T_of(c, w); I1, I0 = (T**(k+1)).mean(), (T**k).mean(); v = I1/I0
        if v > best[0]: best = (v, c.copy())
        G = (k+1)*T**k/I1-k*T**(k-1)/I0; s = j >= 0; g = np.zeros_like(c)
        for i in range(m+1): g[:, i] = np.bincount(j[s], weights=G[s]*w[s, i], minlength=K)/len(w)
        a = .9*a+.1*g; b = .999*b+.001*g*g; lr = .02*(1-it/steps)**2+2e-5
        c = np.sort(np.maximum(c+lr*(a/(1-.9**it))/(np.sqrt(b/(1-.999**it))+1e-12), 0), axis=1)[:, ::-1].copy()
    T, _ = T_of(best[1], sample(m, 18, 99)); return k/(k+1)*(T**(k+1)).mean()/(T**k).mean()
m, d = int(sys.argv[1]), int(sys.argv[2])
print('m=%d d=%d: %.5f' % (m, d, max(run2(m, d, s) for s in range(2))), flush=True)
