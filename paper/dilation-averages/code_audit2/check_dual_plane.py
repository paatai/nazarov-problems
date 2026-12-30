# Curated by Paata Ivanisvili
# Theorems 1.2 and 1.4 in the plane, K = [0,1]^2 with the normalized area. Evidence only.
# (A) Linear program: maximize int g dw over functions g that are constant on the cells of an n x n grid, 0 <= g <= 1, g = 0 on C,
#     int g dmu_J <= delta for all segments J from grid points of C to grid points of K (constraints are generated one after another).
#     Theorem 1.2 says that the value of the continuous problem is at most 1 - (delta |C|^(1/2) + 1 - delta)^2.
# (B) Step 2 of the proof of Theorem 1.4: the sets G_{j,theta} for an admissible g, largest mu_J(G) over many segments.
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
rng = np.random.default_rng(2)
def row(x, y, n):                                  # lengths (as fractions) of the segment [x,y] in the cells
    d = y - x; ts = [0., 1.]
    for i in (0, 1):
        if abs(d[i]) > 1e-14: k = np.arange(n + 1)/n; t = (k - x[i])/d[i]; ts += list(t[(t > 0) & (t < 1)])
    t = np.unique(ts); m = x + ((t[1:] + t[:-1])/2)[:, None]*d; c = np.clip((m*n).astype(int), 0, n - 1); r = np.zeros(n*n); np.add.at(r, c[:, 0]*n + c[:, 1], np.diff(t)); return r
def lp(C, delta, n):                               # C: boolean n x n array of closed cells
    e = np.pad(C, 1); corner = e[:-1, :-1] | e[1:, :-1] | e[:-1, 1:] | e[1:, 1:]; X = np.argwhere(corner)/n; Y = np.argwhere(np.ones((n + 1, n + 1), bool))/n
    J = [(x, y) for x in X for y in Y if (x != y).any()]; A = csr_matrix(np.array([row(np.clip(x, 1e-9, 1 - 1e-9), np.clip(y, 1e-9, 1 - 1e-9), n) for x, y in J]))
    use = list(rng.choice(len(J), min(200, len(J)), replace=False)); ub = np.where(C.ravel(), 0., 1.); w = np.full(n*n, 1/n**2)
    for it in range(200):
        s = linprog(-w, A_ub=A[use], b_ub=np.full(len(use), delta), bounds=np.c_[np.zeros(n*n), ub], method='highs'); v = A @ s.x - delta; new = np.argsort(-v)[:150]; new = [q for q in new if v[q] > 1e-6]
        if not new: break
        use += new
    lam = -s.ineqlin.marginals; L = delta*lam.sum() + np.maximum(w - A[use].T @ lam, 0)[~C.ravel()].sum()
    return -s.fun, L, len(J)
n = 12; g = (np.arange(n) + .5)/n; XX, YY = np.meshgrid(g, g, indexing='ij')
sets = {'corner square (equality case)': (XX < .5) & (YY < .5), 'centred square (equality case)': (abs(XX - .5) < .25) & (abs(YY - .5) < .25), 'strip': XX < .25, 'cross': (abs(XX - .5) < .09) | (abs(YY - .5) < .09),
        'two corners': ((XX < .25) & (YY < .25)) | ((XX > .75) & (YY > .75)), 'frame': (np.minimum(np.minimum(XX, 1 - XX), np.minimum(YY, 1 - YY)) < .09), 'random cells': rng.random((n, n)) < .08}
print('(A) n = %d;  value of the linear program | Lambda_w(m) of the dual solution | bound of Theorem 1.2' % n)
for name, C in sets.items():
    for delta in (.25, .6):
        v, L, N = lp(C, delta, n); b = 1 - (delta*C.mean()**.5 + 1 - delta)**2; print('  %-32s delta %.2f: %.4f | %.4f | %.4f   (%d segments)%s' % (name, delta, v, L, b, N, '' if v <= b + .03 else '   <-- larger'))
print('(B) C = disc of radius s = 0.3 about 0, K = unit disc, g = smooth step from |x| = u to u + 0.05, u = 1 - delta + delta s, eps = 0.1')
s = .3
for delta in (.3, .7):
    u = 1 - delta + delta*s; G = lambda x: .9*np.clip((np.linalg.norm(x, axis=-1) - u)/.05, 0, 1); t = (np.arange(40000) + .5)/40000
    for j in (1e2, 1e3, 1e4, 1e5):
        worst = 0
        for _ in range(500):
            th = rng.random(); a, c = rng.random(2)*2*np.pi; x = s*np.sqrt(rng.random())*np.array([np.cos(a), np.sin(a)]) if rng.random() < .5 else s*np.array([np.cos(a), np.sin(a)]); y = np.array([np.cos(c), np.sin(c)]) if rng.random() < .5 else x/max(np.linalg.norm(x), 1e-9)
            z = x + t[:, None]*(y - x); worst = max(worst, (np.mod(j*(z**2).sum(1) + th, 1) < G(z)).mean())
        q = rng.normal(size=(200000, 2)); q = q/np.linalg.norm(q, axis=1)[:, None]*np.sqrt(rng.random(200000))[:, None]
        print('  delta %.1f j %.0e: largest mu_J(G) / delta = %.4f;  w(G) = %.4f, (1-eps) int g dw = %.4f' % (delta, j, worst/delta, (np.mod(j*(q**2).sum(1) + .37, 1) < G(q)).mean(), G(q).mean()))
