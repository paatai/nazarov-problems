# Curated by Paata Ivanisvili
# Monte Carlo test of the identity (8.3): E[N(f) Z] = delta p0 int EP_x[eps_x sum_q w_q P(x,q) H_{m-1}(v(q))] dx, Z = sum_q w_q H_m(v(q)), for small n.
import sys, numpy as np
from numpy.polynomial import legendre as Lg
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull
n, m, delta, S = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); rng = np.random.default_rng(int(sys.argv[5]))
V = 5000; k = np.arange(V)+.5; ph = np.arccos(1-2*k/V); th = np.pi*(1+5**.5)*k; X = np.c_[np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)]
T = ConvexHull(X).simplices; E = np.unique(np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [0, 2]]]), 1), axis=0)
c0 = np.zeros(n+1); c0[n] = 1; P0 = lambda t: Lg.legval(t, c0); P1 = lambda t: Lg.legval(t, Lg.legder(c0)); P2 = lambda t: Lg.legval(t, Lg.legder(c0, 2)) if n > 1 else 0*t
eta = rng.normal(size=(2*n+1, 3)); eta /= np.linalg.norm(eta, axis=1)[:, None]; K = P0(eta @ eta.T); C = np.linalg.cholesky(np.linalg.inv(K))
KX = P0(X @ eta.T); DX = P1(X @ eta.T)
def N(vals):                                   # number of nodal components = number of nodal domains - 1
    s = vals > 0; e = E[s[E[:, 0]] == s[E[:, 1]]]; return connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(V, V)), directed=False)[0]-1
def tang(xi): a = np.cross(xi, [1, 0, 0] if abs(xi[0]) < .8 else [0, 1, 0]); a /= np.linalg.norm(a); return np.c_[a, np.cross(xi, a)]
def jet(c, xi):                                # value, gradient, Hessian in units 1/n
    t = eta @ xi; B = tang(xi); h = eta @ B; return P0(t) @ c, (P1(t)*c) @ h/n, ((h*(P2(t)*c)[:, None]).T @ h-np.eye(2)*((t*P1(t)) @ c))/n**2, B
nb = [[] for _ in range(V)]
for a, b in E: nb[a].append(b); nb[b].append(a)
L = max(map(len, nb)); NB = np.array([x+[x[0]]*(L-len(x)) for x in nb])
def crit(c, lim):                              # critical points with |value| < lim
    G = (DX*c) @ eta; G -= (G*X).sum(1)[:, None]*X; g = (G**2).sum(1)/n**2; cand = np.where((g <= g[NB].min(1)) & (np.abs(KX @ c) < lim+.35))[0]; out = []
    for i in cand:
        xi = X[i]
        for _ in range(12):
            f, gr, H, B = jet(c, xi); st = np.linalg.solve(H, gr); st *= min(1, .3/np.linalg.norm(st)); xi = xi-B @ st/n; xi /= np.linalg.norm(xi)
        if np.linalg.norm(jet(c, xi)[1]) < 1e-9 and abs(jet(c, xi)[0]) < lim and all(np.linalg.norm(xi-y) > 1e-5 for y in out): out.append(xi)
    return out
H = lambda j, y: {0: 1+0*y, 1: y, 2: y*y-1, 3: y**3-3*y, 4: y**4-6*y*y+3, 5: y**5-10*y**3+15*y}[j]
def eps(c, xi, t=.02): a = (KX @ c)-jet(c, xi)[0]*0; k = P0(X @ xi); return (N(a+t*k)-N(a-t*k))/2
def weights(cu, qs):                           # bounded weight: type of q for u-u(q)P_q (a function of u only)
    return [eps(cu-(jet(cu, q)[0])*(np.linalg.solve(K, P0(eta @ q))), q) for q in qs]
al = (1-delta**2)**.5; A = []; Bb = []
x = np.array([0, 0, 1.]); 
Bx = tang(x); t = eta @ x; J = np.c_[P0(t), (P1(t)[:, None]*(eta @ Bx))/n]            # functionals f(x), grad f(x) on coefficients c
Sig = J.T @ C @ C.T @ J; Gx = C @ C.T @ J @ np.linalg.inv(Sig); p0 = (2*np.pi)**-1.5/np.sqrt(np.linalg.det(Sig))
for it in range(S):
    cu, cv = C @ rng.normal(size=2*n+1), C @ rng.normal(size=2*n+1); qs = crit(cu, delta)
    if qs: w = weights(cu, qs); vq = np.array([jet(cv, q)[0] for q in qs]); A.append(N(KX @ (al*cu+delta*cv))*np.dot(w, H(m, vq)))
    else: A.append(0.)
    cf, cg = C @ rng.normal(size=2*n+1), C @ rng.normal(size=2*n+1); cf = cf-Gx @ (J.T @ cf); cu, cv = al*cf-delta*cg, delta*cf+al*cg; qs = crit(cu, delta); D = abs(np.linalg.det(jet(cf, x)[2]))
    if qs: w = weights(cu, qs); vq = np.array([jet(cv, q)[0] for q in qs]); Bb.append(D*eps(cf, x)*np.dot(np.array(w)*P0(np.array(qs) @ x), H(m-1, vq)))
    else: Bb.append(0.)
fac = delta*p0*4*np.pi*n*n; A, Bb = np.array(A), np.array(Bb)*fac
print("n %d m %d delta %.2f: left %.3f +- %.3f   right %.3f +- %.3f" % (n, m, delta, A.mean(), A.std()/S**.5, Bb.mean(), Bb.std()/S**.5), flush=True)
