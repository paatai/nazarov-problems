# Curated by Paata Ivanisvili
"""Tests for Theorem 4 of constructor_A.md (floating point, no part of a proof).  Polytopes in R^3 with exact s (external angles), b (facets), mean width (edges); circumcentre by optimisation."""
import numpy as np, mpmath as mp
from scipy.optimize import minimize
src = open(__file__.replace("theorem4_examples", "theorem3_examples")).read(); exec(src[:src.index("# 0) the function m against")])
def circ(V):                                                                     # circumcentre: least max |x-c|; any c in K with radius max|x-c| is admissible for the bounds tested here
    c = V.mean(0)
    for k in range(1, 400): j = np.argmax(((V-c)**2).sum(1)); c = c+(V[j]-c)/(k+1)
    r = np.sqrt(((V-c)**2).sum(1).max()); s = minimize(lambda x: x[3], np.r_[c, r], constraints=[{"type": "ineq", "fun": lambda x: x[3]-np.sqrt(((V-x[:3])**2).sum(1))}], method="SLSQP", options={"maxiter": 200, "ftol": 1e-13})
    c2 = s.x[:3]; r2 = np.sqrt(((V-c2)**2).sum(1).max()); return (c2, r2) if r2 < r else (c, r)
def facets(P, H):                                                                # normals, areas, centroids, distances of the triangles; mean width from the edges
    X = P[H.simplices]; N = H.equations[:, :3]; A = np.linalg.norm(np.cross(X[:, 1]-X[:, 0], X[:, 2]-X[:, 0]), axis=1)/2; ed = {}
    for i, t in enumerate(H.simplices):
        for a, b in ((0, 1), (1, 2), (0, 2)): ed.setdefault(tuple(sorted((t[a], t[b]))), []).append(i)
    w = sum(np.linalg.norm(P[k[0]]-P[k[1]])*np.arccos(np.clip(N[v[0]] @ N[v[1]], -1, 1)) for k, v in ed.items() if len(v) == 2)/(4*np.pi); return N, A, X.mean(1), w
sig = lambda d: float(.5+.5*mp.gamma(d/2)**2/mp.gamma((d-1)/2)/mp.gamma((d+1)/2)); beta = lambda d: 1-1/(2*d); g3 = .5
def Eprime(m, a): J = lambda x: mp.quad(lambda t: mp.sin(t)**(m-2), [0, x]) if x < 1.6 else mp.quad(lambda t: mp.sin(t)**(m-2), [0, mp.pi/2, x]); return (mp.sin(a)**(m-1)/(m-1)+mp.cos(a)*(J(a+mp.pi/2)-J(a)))/J(mp.pi)
hat = lambda d: max((Eprime(d, mp.mpf(k)/200), k/200) for k in range(40, 180))
if __name__ == "__main__":
    print("d: sigma_d, better bound max_{0<=alpha<=pi/2} E'_d(alpha):", [(d, round(sig(d), 4), round(float(hat(d)[0]), 4), hat(d)[1]) for d in (3, 4, 5, 6, 7, 12, 30, 100)])
    x = 1.5; ph = np.exp(-x*x/2)/np.sqrt(2*np.pi); print("phi(3/2) = %.6f, 1/phi = %.4f ; value at eta = .09: %.5f"%(ph, 1/ph, .91/(1.25*(1.5-7.723*.09))))
    mx = {}; mn = {}; up = lambda k, v: mx.__setitem__(k, max(mx.get(k, -9), v)); lo = lambda k, v: mn.__setitem__(k, min(mn.get(k, 9), v))
    for tr in range(4000):
        kind = tr%5; t = 10**rng.uniform(-3, 0)
        if kind == 0: P = rng.normal(size=(rng.integers(4, 16), 3))*np.array([1, 1, t])
        elif kind == 1: P = rng.normal(size=(rng.integers(4, 30), 3)); P = P/np.linalg.norm(P, axis=1)[:, None]*np.array([1, rng.uniform(.1, 1), t])
        elif kind == 2: j = rng.integers(3, 9); f = 2*np.pi*np.arange(j)/j; P = np.vstack([[0, 0, 0], np.c_[t*np.cos(f), t*np.sin(f), 0*f+1]])+rng.normal(size=(j+1, 3))*t*.2     # cones
        elif kind == 3: P = np.c_[rng.normal(size=(3, 2)), np.zeros(3)]; P = np.vstack([P, P+[0, 0, t]])+rng.normal(size=(6, 3))*t*.1                                             # flat prisms over triangles
        else: al = rng.uniform(.3, 1.3); f = 2*np.pi*np.arange(14)/14; P = np.vstack([[0, 0, 0], [0, 0, 1]]+[np.c_[np.sin(q)*np.cos(f), np.sin(q)*np.sin(f), 0*f+np.cos(q)] for q in (al, al/2)]+[rng.normal(size=(2, 3))*.3])
        try: H = ConvexHull(P)
        except Exception: continue
        s = s3(P, H); N, A, Ce, w = facets(P, H); S = A.sum(); b = A @ Ce/S; V = P[H.vertices]; o, R = circ(V); hK = lambda v: (V @ v).max(); D = Dia(V)
        up("|s-o|/R", np.linalg.norm(s-o)/R); up("|b-o|/R", np.linalg.norm(b-o)/R); up("2 gamma_3 |s-o|/w", 2*g3*np.linalg.norm(s-o)/w); up("2 gamma_3 |b-o|/w", 2*g3*np.linalg.norm(b-o)/w); up("R/(w/(2 gamma_3)) (Linhart, <= 1)", R*2*g3/w); up("|s-o|/(j_3 D)", np.linalg.norm(s-o)/(np.sqrt(3/8)*D)); up("|b-o|/(j_3 D)", np.linalg.norm(b-o)/(np.sqrt(3/8)*D))
        inK = (N @ o+H.equations[:, 3]).max(); up("position of o (<= 0: o in K)", inK/R)
        for k in range(6):
            v = rng.normal(size=3) if k else b-o; v = v/np.linalg.norm(v); p = rng.dirichlet(np.ones(len(V))*.3) @ V if k%2 else o; last = (((Ce-p)*N).sum(1)*(N @ v)*A).sum()/S; lo("Lemma 4.1", (2*hK(v)+p @ v+last-3*b @ v)/R)
            if k%2 == 0: up("last term with p = o, divided by R (<= 1/2)", last/R); up("projection/S (<= 1/2)", (np.maximum(N @ v, 0)*A).sum()/S)
    for k, v in mx.items(): print("largest  %-46s %.5f"%(k, v))
    print("smallest margin in Lemma 4.1: %.5f ; bounds for d = 3: sigma = %.4f, beta = %.4f"%(mn["Lemma 4.1"], sig(3), beta(3)))
