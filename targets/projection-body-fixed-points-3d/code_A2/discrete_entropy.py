# Curated by Paata Ivanisvili
import numpy as np, itertools, sys
# discrete versions: Q_disc = D(p||p') - 4 I(a;a'|X) ; (DI) H(a',X) - 2 H(YZ|a') - 4(H(a)-H(X))
def H(d):
    v = np.array(list(d.values())); v = v[v > 0]; return -(v*np.log(v)).sum()
def add(d, k, x): d[k] = d.get(k, 0.0)+x
def key(v, scale=1e6):
    v = v/np.linalg.norm(v); i = np.argmax(np.abs(v) > 1e-7); v = v*np.sign(v[i]); return tuple(np.round(v*scale).astype(int))
def test(W, b):
    n = len(W)
    line = {}; cen = {}
    for i, j in itertools.combinations(range(n), 2):
        c = np.cross(W[i], W[j]); k = key(c); line[i, j] = line[j, i] = k; cen[k] = c/np.linalg.norm(c)
    al = {}
    for i, j in itertools.combinations(range(n), 2):
        add(al, line[i, j], 4*b[i]*b[j]*np.linalg.norm(np.cross(W[i], W[j])))
    T = {}; tot = 0
    for t in itertools.permutations(range(n), 3):
        d = abs(np.linalg.det(W[list(t)]))
        if d > 1e-9:
            T[t] = b[t[0]]*b[t[1]]*b[t[2]]*d; tot += T[t]
    volK = 8*tot/6
    for t in T: T[t] /= tot
    ks = list(al); E = np.array([cen[k] for k in ks]); A = np.array([al[k] for k in ks])
    M = 0.0
    m = len(ks)
    for i in range(m):
        D = np.abs(np.cross(E[i], E)@E.T); M += A[i]*(A@D@A)
    volM = 8*M/6
    X, a, aX, YZ, D1 = {}, {}, {}, {}, 0.0
    for (x, y, z), q in T.items():
        a1, b1, c1 = line[y, z], line[x, z], line[x, y]
        add(X, x, q); add(a, a1, q); add(aX, (a1, x), q); add(YZ, (y, z), q)
        dp = al[a1]*al[b1]*al[c1]*abs(np.linalg.det(np.array([cen[a1], cen[b1], cen[c1]])))*8/(6*volM)
        D1 += q*np.log(q/dp)
    I = H(a)-H(X)
    hyz = H(YZ)-H(a)
    return D1-4*I, D1, I, H(aX)-2*hyz-4*I, volM/volK**2, len(ks)
r = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
best = -9; best2 = -9
for t in range(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
    n = r.integers(4, 9); mode = r.integers(0, 4)
    if mode == 0: W = r.normal(size=(n, 3))
    elif mode == 1:
        W = r.integers(-1, 2, size=(n, 3)).astype(float)
    elif mode == 2:
        W = r.integers(-2, 3, size=(n, 3)).astype(float)
    else:
        W = r.normal(size=(n, 3)); W[:-2, 2] = 0
    W = [w for w in W if np.linalg.norm(w) > 0]
    u = {}
    for w in W: u[key(w)] = w/np.linalg.norm(w)
    W = np.array(list(u.values())); n = len(W)
    if n < 4 or np.linalg.svd(W)[1][-1] < 1e-6: continue
    b = np.exp(r.normal(size=n)*r.choice([0.2, 1.0, 2.0]))
    q = test(W, b)
    flag = '' if q[0] <= 1e-9 and q[3] <= 1e-9 else '  <<<<<'
    best = max(best, q[0]); best2 = max(best2, q[3])
    print("n=%d mode=%d lines=%d Qdisc=%.4f D=%.4f I=%.4f DI=%.4f P=%.4f%s" % (n, mode, q[5], q[0], q[1], q[2], q[3], q[4], flag))
print("max Qdisc", best, " max DI", best2)
