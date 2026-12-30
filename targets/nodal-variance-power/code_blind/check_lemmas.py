# Curated by Paata Ivanisvili
# Sanity checks for J3 (plane), A3, (F1)-(F3), and (beta1), (beta2), term III of A7.
import itertools, math
import numpy as np, mpmath as mp
rng = np.random.default_rng(5); mp.mp.dps = 60
def jets(x, two):
    out = []
    for j in range(64):
        t = 2*mp.pi*j/64; a, b = mp.cos(t), mp.sin(t); e = mp.expj(a*x)
        r = [e, 1j*a*e, 1j*b*e] + ([-(a*a-b*b)/2*e, -a*b*e] if two else [])
        out.append(r)
    return out
def sdet(two, h):
    A, B = jets(0, two), jets(h, False); m = len(A[0])+3
    V = [a+b for a, b in zip(A, B)]
    return mp.sqrt(mp.det(mp.matrix(m, m) + mp.matrix([[sum(mp.re(v[i]*mp.conj(v[k])) for v in V)/64 for k in range(m)] for i in range(m)])))
for two, name in ((False, '1-jet,1-jet'), (True, 'red.2-jet,1-jet')):
    v = [sdet(two, mp.mpf(h)) for h in ('0.2', '0.1', '0.05')]
    print('J3', name, 'exponents', [mp.nstr(mp.log(v[i]/v[i+1], 2), 5) for i in (0, 1)])
def clusters(nv, E, s):
    p = list(range(nv))
    def f(i):
        while p[i] != i: i = p[i]
        return i
    for (a, b), t in zip(E, s):
        if t < 0: p[f(a)] = f(b)
    return [f(i) for i in range(nv)]
worst = worst2 = 0
for trial in range(60):
    nv, l = int(rng.integers(3, 8)), int(rng.integers(3, 10)); k = int(rng.integers(1, nv+1))
    E = [tuple(int(z) for z in rng.integers(0, nv, 2)) for _ in range(l)]; T = rng.choice(nv, k, replace=False)
    S = list(itertools.product((-1, 1), repeat=l)); X = []
    for s in S:
        c = clusters(nv, E, s); term = {c[i] for i in T}
        X.append(sum(t*len({c[a], c[b]} & term) for (a, b), t in zip(E, s)))
    X = np.array(X, float); Sa = np.array(S)
    for t in (-2, -1, -.5, -.2, .2, .5, 1, 2, None):
        q = np.exp(t*X) if t is not None else rng.gamma(.3, size=len(S)); q /= q.sum()
        ent = float((q*np.log(np.maximum(q, 1e-300)*len(S))).sum()); m = 0
        Q = q.reshape((2,)*l)
        for i in range(l): m += np.abs(np.take(Q, 1, i)-np.take(Q, 0, i)).sum()
        worst = max(worst, abs((q*X).sum())/(5*math.sqrt(2*l*(k*math.log(2)+ent)))); worst2 = max(worst2, ent/(math.log(2)*m+1e-12))
print('A3 max ratio first ineq. %.3f, second %.3f (must be <= 1)' % (worst, worst2))
r = dict.fromkeys(('F1', 'F2', 'F3', 'b1', 'b2', 'III'), 0.)
for trial in range(400):
    d, N = int(rng.integers(3, 12)), int(rng.integers(3, 25)); P = rng.normal(size=(N, d))+rng.normal(size=d)*rng.choice([0, 1, 3]); P /= np.linalg.norm(P, axis=1)[:, None]
    m = 10**rng.uniform(-3, 4, N); on = rng.random(N) < .5; m[on] = rng.uniform(.4, 1.6, on.sum()); R2 = 10**rng.uniform(1, 5); y0 = int(np.argmin(on)); m[y0] = R2
    I = np.eye(d); inv = np.linalg.inv; M = lambda z: I+(P.T*np.where(np.arange(N) == z, 0, m)) @ P
    B = [inv(M(z)) for z in range(N)]; dd = np.array([P[z] @ B[z] @ P[z] for z in range(N)]); G = np.array([(m*(P @ P[z])**2).sum()-m[z] for z in range(N)]); h = [B[z] @ P[z] for z in range(N)]
    r['F1'] = max(r['F1'], max((1-dd)/G), max(1/(1+G)/dd))
    for p in np.where(on)[0]:
        if p != y0: r['F2'] = max(r['F2'], abs(P[y0] @ h[p])*2*math.sqrt(R2))
        w, U = np.linalg.eigh(B[p]); b = P @ (U*np.sqrt(w)) @ U.T; ix = np.arange(N) != p; W = rng.normal(size=(N, d)); eta = rng.normal(size=N)*m
        r['b1'] = max(r['b1'], np.linalg.norm((b[ix].T*np.sqrt(m[ix])) @ W[ix])**2/(W[ix]**2).sum())
        r['b2'] = max(r['b2'], np.linalg.norm((b[ix].T*eta[ix]) @ b[ix])**2/((eta**2/m)*(b**2).sum(1))[ix].sum())
    for y in range(N):
        s = sum((P[y] @ h[p])**2 for p in np.where(on)[0] if p != y); r['F3'] = max(r['F3'], s*(1+m[y]*dd[y])**2/min(dd[y], G[y])/(2.6**2/.4))
        if m[y] >= 1: r['III'] = max(r['III'], m[y]**4*dd[y]*min(dd[y], G[y])/(1+m[y]*dd[y])**3/(4*m[y]*G[y]))
print('ratios (must be <= 1):', {k: round(float(v), 3) for k, v in r.items()})
