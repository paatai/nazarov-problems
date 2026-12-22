# Curated by Paata Ivanisvili
import numpy as np, itertools, sys
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
from scipy.linalg import expm
# test (B): b(Pi K) <= b(K), b = min over SL(3) of omega_3 wbar^3/|K| ; wbar = mean of h_K over the sphere
def sphere(n=6000):
    i = np.arange(n)+0.5; ph = np.arccos(1-2*i/n); th = np.pi*(1+5**0.5)*i
    return np.stack([np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)], 1)
U = sphere()
def poly(V):
    P = np.vstack([V, -V]); H = ConvexHull(P)
    vol = H.volume
    A = {}
    for s, eq in zip(H.simplices, H.equations):
        a = 0.5*np.cross(P[s[1]]-P[s[0]], P[s[2]]-P[s[0]]); ar = np.linalg.norm(a); n = eq[:3]
        i = np.argmax(np.abs(n) > 1e-9); n = n*np.sign(n[i]); k = tuple(np.round(n, 6))
        A[k] = A.get(k, 0)+ar/2
    N = np.array([np.array(k)*v for k, v in A.items()])      # half of the pairs: area vectors
    return P[H.vertices], vol, N
def zvol(N):
    m = len(N); t = 0.0
    for i in range(m):
        D = np.abs(np.cross(N[i], N)@N.T); t += D.sum()
    return 8*t/6
def zon(B):                    # zonotope sum [-b_i,b_i]: volume and facet area vectors
    A = {}
    for i, j in itertools.combinations(range(len(B)), 2):
        c = 4*np.cross(B[i], B[j]); l = np.linalg.norm(c)
        if l < 1e-12: continue
        n = c/l; q = np.argmax(np.abs(n) > 1e-9); n = n*np.sign(n[q]); k = tuple(np.round(n, 6)); A[k] = A.get(k, 0)+l
    return np.array([np.array(k)*v for k, v in A.items()])
E = [np.diag([1., -1, 0]), np.diag([0, 1., -1])]
for i, j in ((0, 1), (0, 2), (1, 2)):
    m = np.zeros((3, 3)); m[i, j] = m[j, i] = 1; E.append(m)
def minwidth(h):               # h(U) support function
    f = lambda x: h(U@expm(sum(a*b for a, b in zip(x, E)))).mean()
    best = min((minimize(f, x0, method='BFGS', options=dict(gtol=1e-7)) for x0 in (np.zeros(5),)), key=lambda r: r.fun)
    return best.fun
def ratio_poly(V):
    P, vol, N = poly(V)
    hK = lambda u: (u@P.T).max(1); hM = lambda u: np.abs(u@N.T).sum(1)
    bK = 4*np.pi/3*minwidth(hK)**3/vol; bM = 4*np.pi/3*minwidth(hM)**3/zvol(N)
    return bK, bM, zvol(N)/vol**2
def ratio_zon(B):
    N = zon(B); vol = zvol(B); hK = lambda u: np.abs(u@B.T).sum(1); hM = lambda u: np.abs(u@N.T).sum(1)
    bK = 4*np.pi/3*minwidth(hK)**3/vol; bM = 4*np.pi/3*minwidth(hM)**3/zvol(N)
    return bK, bM, zvol(N)/vol**2
if __name__ == "__main__":
    r = np.random.default_rng(int(sys.argv[1]))
    print("cube", ratio_zon(np.eye(3)), " octahedron", ratio_poly(np.eye(3)))
    for t in range(int(sys.argv[2])):
        if t % 2 == 0:
            n = r.integers(3, 12); V = r.normal(size=(n, 3)); 
            if r.random() < .5: V /= np.linalg.norm(V, axis=1, keepdims=True)
            q = ratio_poly(V); s = 'poly n=%d' % n
        else:
            n = r.integers(3, 8); B = r.normal(size=(n, 3)); B *= np.exp(r.normal(size=(n, 1)))
            q = ratio_zon(B); s = 'zon  n=%d' % n
        print("%s  b(K)=%.4f b(PiK)=%.4f  P=%.4f %s" % (s, *q, '' if q[1] <= q[0]+1e-6 else '<<<<< violated'), flush=True)
