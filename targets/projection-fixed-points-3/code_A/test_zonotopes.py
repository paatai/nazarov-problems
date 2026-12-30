# Curated by Paata Ivanisvili
# Exact finite sums for random zonotopes L = sum [-z_i,z_i] (see constructor_A2.md):
#  (N)  V(L,E,P2L)|L| <= V(L,L,E)|PL|      E = minimizer of V(L,L,E)
#  (S)  s(PL) <= s(L),   (W)  log P(L)/P(B) >= 3 log s(L)/w(L),   (T)  t(PL) <= t(L)
# usage: python3 test_zonotopes.py seed seconds
import sys, time
import numpy as np
from zono import minE, gen, stats, P0
rng = np.random.default_rng(int(sys.argv[1])); T = float(sys.argv[2])
hS = lambda v, S: np.sqrt(np.einsum('ij,jk,ik->i', v, S, v))
def cross(a, b): return np.cross(a[:, None], b[None]).reshape(-1, 3)
def tval(z, n):
    S = np.eye(3)
    for _ in range(5000):
        Si = np.linalg.inv(S); hn, hz = hS(n, S), hS(z, Si); M = np.einsum('i,ij,ik->jk', 1/hn, n, n)/hn.sum(); K = np.einsum('i,ij,ik->jk', 1/hz, z, z)/hz.sum()
        w, Q = np.linalg.eigh(M); A = Q @ np.diag(w**.5) @ Q.T; Ai = Q @ np.diag(w**-.5) @ Q.T; w2, Q2 = np.linalg.eigh(A @ K @ A)
        S2 = Ai @ Q2 @ np.diag(w2**.5) @ Q2.T @ Ai; S2 /= np.linalg.det(S2)**(1/3); d = np.abs(S2-S).max(); S = S2
        if d < 1e-13*np.abs(S).max(): break
    return hS(n, S).sum()*hS(z, np.linalg.inv(S)).sum()/np.abs(n @ z.T).sum()
out = []; t0 = time.time()
while time.time()-t0 < T:
    k = int(rng.integers(4, 8)); z = rng.normal(size=(k, 3))*np.exp(rng.normal(size=(k, 1))*rng.choice([0, .7, 1.5])); typ = 0
    if rng.random() < .3: z[:3] = np.eye(3); z[3:] *= 10**rng.uniform(-3, 0); typ = 1
    elif rng.random() < .3: z[1:, 2] *= 10**rng.uniform(-3, 0); typ = 2
    n = gen(z); m = gen(n); e, S = minE(n, np.ones(len(n)))
    N = np.log(hS(cross(z, m), S).sum()/np.abs(n @ m.T).sum()/2) - np.log(2*e/np.abs(n @ z.T).sum()/2)
    s0, w0, P = stats(z); s1, w1, P1 = stats(n)
    out.append((N, np.log(s1/s0), -(np.log(P/P0)-3*np.log(s0/w0)), np.log(tval(n, m)/tval(z, n)), typ, k))
o = np.array(out); print('zonotopes:', len(o), ' near a cube:', int((o[:, 4] == 1).sum()), ' near a prism:', int((o[:, 4] == 2).sum()))
for i, nm in enumerate(('(N)', '(S)', '(W)', '(T)')): print(nm, 'largest value of log(left/right): %.2e' % o[:, i].max(), ' violations (> 1e-9):', int((o[:, i] > 1e-9).sum()))
q = o[o[:, 5] == 4]; print('four generators: (N) is an identity, max |log| = %.1e' % np.abs(q[:, 0]).max())
