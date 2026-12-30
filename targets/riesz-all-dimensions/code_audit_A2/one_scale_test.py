# Curated by Paata Ivanisvili
# Hostile audit of constructor_A2.md, Theorem 1: test on measures whose Gaussian force vanishes at ONE scale only
# (the constructor's test used lattices, which have no force at any scale).
# Line, period T, atoms x_1<x_2<x_3 with weights w>0 solving M w=0, M_ij=sum_m (x_i-x_j+mT)exp(-(x_i-x_j+mT)^2/2)
# (M is antisymmetric, so for 3 atoms w=(M_23,-M_13,M_12) up to a factor).
# Checked: force at the scale 1 and at another scale; s_1<=1 (Lemma 4); n I_n -> 1/2 (Step 2, rank 1);
# sum_{n<=N} I_n <= log(e(N)/e(1)) (inequality (1) of the common form).
import numpy as np
rng = np.random.default_rng(5)
m = np.arange(-60, 61)
def K(u, T, rho=1.0): v = u+m*T; return np.sum(v*np.exp(-v*v/(2*rho)))
def run(T, x, N=300):
    x = np.array(x); w = np.array([K(x[1]-x[2], T), -K(x[0]-x[2], T), K(x[0]-x[1], T)]); w = w/w.sum()
    if w.min() <= 0: return None
    force = lambda rho: max(abs(sum(w[j]*K(x[i]-x[j], T, rho) for j in range(3))) for i in range(3))
    P = int(np.ceil(40*np.sqrt(N)/T/2)); pos = np.concatenate([x+j*T for j in range(-P, P+1)]); W = np.tile(w, 2*P+1)
    G = np.exp(-(pos[:, None]-pos[None, :])**2/2); F = G @ W
    c = 3*P+np.arange(3); q = w*F[c]; q = q/q.sum()                      # law of the starting atom under Q
    D = pos[None, :]-pos[c][:, None]; s1 = np.sum(q[:, None]*G[c]*W*D**2/F[c][:, None])
    tr = G*W[None, :]/F[:, None]                                         # transition matrix
    e = lambda n: np.sum(w[:, None]*np.exp(-D**2/(2*n))*W)
    H = []; mu = np.zeros((3, len(pos))); mu[np.arange(3), c] = 1
    for n in range(1, N+1):
        mu = mu @ tr; d = mu/W[None, :]
        H.append(-np.sum(q[:, None]*np.where(mu > 1e-290, mu*np.log(np.maximum(d, 1e-300)), 0)))
    H = np.array(H); I = np.diff(H)
    return w, force(1.0), force(0.3), s1, [(n, n*I[n-2]) for n in (10, 50, 100, N)], (H[-1]-H[0], np.log(e(N)/e(1)))
for T, x in [(4.0, [0, 1.1, 2.3]), (5.0, [0, 0.6, 2.8]), (6.0, [0, 0.4, 3.1]), (3.0, [0, 1.3, 1.9]), (7.0, [0, 3.3, 3.9])]:
    r = run(T, x)
    if r is None: print(T, x, 'weights not positive'); continue
    w, f1, f2, s1, nI, (up, bd) = r
    print('T=%.1f x=%s w=%s force(1)=%.1e force(0.3)=%.1e s1=%.5f  nI_n: %s  sum I=%.4f <= log e(N)/e(1)=%.4f' %
          (T, x, np.round(w, 4), f1, f2, s1, ', '.join('%d: %.4f' % t for t in nI), up, bd))
