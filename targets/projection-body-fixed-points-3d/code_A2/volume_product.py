# Curated by Paata Ivanisvili
import numpy as np, sys

from mean_width_ratio import poly, zon, zvol, sphere
U = sphere(60000)
r = np.random.default_rng(int(sys.argv[1])); worst = 9
def white(V):
    w, Q = np.linalg.eigh(V.T@V); return V@Q@np.diag(w**-0.5)@Q.T, np.prod(w**-0.5)
def vpol(h): return 4*np.pi/3*np.mean(h**-3)
for t in range(int(sys.argv[2])):
    if t % 3 == 0:
        n = r.integers(3, 14); V = r.normal(size=(n, 3)); P, vol, N = poly(V)
        V1, d1 = white(V); hK = np.abs(U@V1.T).max(1); vol = vol*d1
    elif t % 3 == 1:
        n = r.integers(3, 9); B = r.normal(size=(n, 3))*np.exp(r.normal(size=(n, 1))); vol = zvol(B); N = zon(B); B1, d1 = white(B); hK = np.abs(U@B1.T).sum(1); vol = vol*d1
    else:   # perturbed prism over a polygon, vertices moved slightly
        m = r.integers(2, 7); ang = np.sort(r.uniform(0, np.pi, m)); C = np.stack([np.cos(ang), np.sin(ang)], 1)*r.uniform(.8, 1.2, (m, 1)); C = np.vstack([C, -C])
        V = np.vstack([np.c_[C, np.ones(2*m)]]); V = V+r.normal(size=V.shape)*10**r.uniform(-3, -.5)
        P, vol, N = poly(V); V1, d1 = white(V); hK = np.abs(U@V1.T).max(1); vol = vol*d1
    N1, d2 = white(N); hM = np.abs(U@N1.T).sum(1)
    a, b = vol*vpol(hK), zvol(N1)*vpol(hM); worst = min(worst, b/a)
    if t < 12 or b/a < 1.0005: print("%d vp(K)=%.4f vp(PiK)=%.4f ratio %.5f" % (t % 3, a, b, b/a), flush=True)
print("minimal ratio", worst)
