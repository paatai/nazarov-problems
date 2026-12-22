# Curated by Paata Ivanisvili
"""All rows of Table 1, Theorem 5 and Lemma 7.2 on random polytopes in dimension 2, 3 (exact formulas) and 4 (directions by quasi-Monte Carlo). Evidence only.
usage: random_bodies.py d number seed"""
import sys, math, numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog, brentq
from scipy.integrate import quad
from scipy.special import gamma as Gam
d, NB, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed)
gd = Gam(d/2)/(math.sqrt(math.pi)*Gam((d+1)/2))
def Xi(g):
    e = (d+1)/d*g; return quad(lambda t: (t-g)*t**(d-2)*math.sqrt(max(0, 1-t*t)), e, 1, epsabs=1e-13)[0] - e**d/((d-1)*d*(d+1))
cd = brentq(Xi, .05, d/(d+1)-1e-9)
def Dfun(a, b):
    I = [quad(lambda t: t**j*(a*(1-t)+b*t)**(d-2), 0, 1)[0] for j in range(3)]; return I[2]/I[1]-I[1]/I[0]
Dd = max(Dfun(math.cos(x), math.sin(x)) for x in np.linspace(0, math.pi/2, 2001)) if d > 2 else 1/6
if rng is not None and d == 4:
    from scipy.stats import qmc, norm
    U = norm.ppf(np.clip(qmc.Sobol(4, seed=1).random_base2(16), 1e-12, 1-1e-12)); U /= np.linalg.norm(U, axis=1)[:, None]; U = np.vstack([U, -U])
def ball(P):                                         # smallest enclosing ball, active set / Welzl
    P = P[rng.permutation(len(P))]
    def circ(S):
        if len(S) == 0: return np.zeros(d), -1.
        A = S[1:]-S[0]
        if len(A) == 0: return S[0], 0.
        x = np.linalg.lstsq(2*A@A.T, (A*A).sum(1), rcond=None)[0]; c = S[0]+x@A; return c, np.linalg.norm(c-S[0])
    def rec(n, S):
        c, r = circ(np.array(S).reshape(-1, d))
        if len(S) == d+1: return c, r
        for i in range(n):
            if np.linalg.norm(P[i]-c) > r*(1+1e-12)+1e-14: c, r = rec(i, S+[P[i]])
        return c, r
    return rec(len(P), [])
def data(P):
    H = ConvexHull(P); V = P[H.vertices]; g0 = V.mean(0); vol = 0; g = 0; b = 0; S = 0
    for sm, eq in zip(H.simplices, H.equations):
        F = P[sm]; A = F[1:]-F[0]; ar = math.sqrt(max(0, np.linalg.det(A@A.T)))/math.factorial(d-1); h = -(eq[:-1]@g0+eq[-1]); c = F.mean(0)
        v = ar*h/d; vol += v; g = g+v*(d*c+g0)/(d+1); S += ar; b = b+ar*c
    g = g/vol; b = b/S
    N, I = np.unique(np.round(H.equations, 9), axis=0, return_index=True); E = H.equations[I]
    A_ = np.hstack([E[:, :-1], np.ones((len(E), 1))]); r = linprog([0]*d+[-1], A_ub=A_, b_ub=-E[:, -1], bounds=[(None, None)]*d+[(0, None)], method='highs'); rad = r.x[-1]
    o, R = ball(V)
    if d == 2:
        hv = V; n = len(hv); s = 0; per = 0
        for k in range(n):
            a, c, e = hv[k-1], hv[k], hv[(k+1) % n]; u, w = c-a, e-c; ang = math.atan2(u[0]*w[1]-u[1]*w[0], u@w); s = s+c*ang/(2*math.pi); per += np.linalg.norm(w)
        mw = per/math.pi
    elif d == 3:                                       # Steiner point from exterior angles, mean width from edges
        nb = {}; s = 0; M = 0
        for i, sm in enumerate(H.simplices):
            for j in range(3):
                e = tuple(sorted((sm[j], sm[(j+1) % 3]))); nb.setdefault(e, []).append(i)
        nrm = H.equations[:, :3]
        for (p, q), (i, j) in nb.items(): M += np.linalg.norm(P[p]-P[q])*math.atan2(np.linalg.norm(np.cross(nrm[i], nrm[j])), nrm[i]@nrm[j])/2
        mw = M/(2*math.pi); tot = 0
        for v in H.vertices:
            fs = [i for i, sm in enumerate(H.simplices) if v in sm]; m = nrm[fs].sum(0); m /= np.linalg.norm(m); t1 = np.cross(m, [1., .3, .2]); t1 /= np.linalg.norm(t1); t2 = np.cross(m, t1)
            fs = [nrm[i] for i in fs]; fs.sort(key=lambda z: math.atan2(z@t2, z@t1)); om = 0
            for k in range(len(fs)):
                a, c = fs[k-1], fs[k]; om += 2*math.atan2(m@np.cross(a, c), 1+m@a+a@c+c@m)
            s = s+P[v]*om/(4*math.pi); tot += om/(4*math.pi)
        assert abs(tot-1) < 1e-6, tot
    else:
        W = U@V.T; k = W.argmax(1); s = V[k].mean(0); mw = 2*W[np.arange(len(U)), k].mean()
    dv = V[:, None]-V[None]; D = np.sqrt((dv**2).sum(-1)).max(); dd = dv.reshape(-1, d)
    def gauge(z): return linprog(-z, A_ub=dd, b_ub=np.ones(len(dd)), bounds=[(None, None)]*d, method='highs')
    def inc(z):                                        # incentre that is extreme in the direction z
        q = linprog(-z, A_ub=E[:, :-1], b_ub=-E[:, -1]-rad*(1-1e-9), bounds=[(None, None)]*d, method='highs'); return q.x
    return dict(g=g, b=b, s=s, o=o, inc=inc, i=r.x[:-1]), D, mw, R, rad, gauge, V, vol, S, E
f23 = (2*d-3)/(2*d-2); one = .5 if d == 2 else 1; N_ = math.nan
T = {'gb': (Dd, Dd, Dd/gd, 2*Dd), 'gi': ((d-1)/d, (d-1)/d, (d-1)/d/gd, 2*(d-1)/d), 'bi': ((d-1)/d, (d-1)/d, (d-1)/d/gd, 2*(d-1)/d), 'io': (one, math.sqrt((d-1)/(2*d)), 1/(2*gd), 1),
     'go': ((d-1)/d, cd/2 if d == 2 else math.sqrt(d/(2*d+2))*cd, (d-1)/(2*(d+1)*gd) if d >= 4 else N_, cd), 'bo': (f23, N_, 1/(2*gd), 1-1/(2*d)), 'sg': ((d-1)/d, N_, 1/(2*gd), N_), 'sb': (f23, N_, 1/(2*gd), N_),
     'si': (one, .5 if d == 2 else N_, 1/(2*gd), 1 if d == 2 else N_), 'so': (one, 1/(2*math.pi) if d == 2 else N_, 1/(2*gd), 1/math.pi if d == 2 else N_)}
def body():
    k = rng.integers(0, 7); n = int(rng.integers(d+1, 9 if d == 4 else 16))
    P = rng.normal(size=(n, d))
    if k == 1: P /= np.linalg.norm(P, axis=1)[:, None]
    if k == 2: P = P*10.**(-rng.uniform(0, 2.2, d))
    if k == 3: P = np.vstack([P*10.**(-rng.uniform(.5, 2)), rng.normal(size=(1, d))*2])             # cones
    if k == 4: P = rng.dirichlet(np.ones(d+1)*.4, n)@rng.normal(size=(d+1, d))
    if k == 5:                                                                                       # two antipodal contact points and a cap
        P = rng.normal(size=(n, d)); P[:, 2:] *= .05; P[:, 1] = abs(P[:, 1])*3; P /= np.linalg.norm(P, axis=1)[:, None]; P = np.vstack([P, np.eye(d)[0], -np.eye(d)[0]])
    if k == 6:                                                                                       # thin double cones and wedges
        P = np.vstack([np.eye(d)[0], -np.eye(d)[0], np.hstack([np.full((n, 1), rng.uniform(.3, .98)), .15*rng.normal(size=(n, d-1))*10.**(-rng.uniform(0, 1.5, d-1))])])
    return P
def ratios(P):
    c, D, mw, R, rad, gauge, V, vol, S, E = data(P); out = {}
    for pr in T:
        X, Y = pr; best = np.zeros(4)
        cand = [(c[X], c[Y])]
        if 'i' in pr:
            Z = X if Y == 'i' else Y; z = c[Z]-c['i']; z = z/max(np.linalg.norm(z), 1e-12)
            for w in (z, -z): cand.append((c[Z], c['inc'](w)))
        for A, B in cand:
            z = A-B; l = np.linalg.norm(z)
            if l < 1e-12: continue
            q = gauge(z); best = np.maximum(best, [-q.fun if q.success else 0, l/D, l/mw, l/R])
        out[pr] = best
    G = c['g']-c['o']; con = [p for p in V if abs(np.linalg.norm(p-c['o'])-R) < 1e-9*R]; gg = np.linalg.norm(G)/R; t = -min((p-c['o'])@G for p in con)/(R*R*max(gg, 1e-12))
    ex = [((d+1)**2*gg**2+2*(1+d*t)*gg)/(d*d-1)]
    m = -9
    for _ in range(12):                                # Theorem 5(a)
        w = rng.dirichlet(np.ones(len(V))*.3); p = w@V; u = rng.normal(size=d); u /= np.linalg.norm(u); dist = (-(E[:, :-1]@p)-E[:, -1]).min()
        m = max(m, (d*(c['b']-p)@u-(d-1)*((V-p)@u).max()-d*vol/S+dist)/D)
    ex += [m, np.linalg.norm(V-c['s'], axis=1).max()*2*gd/mw]                                         # Theorem 5(b)
    return out, ex
if __name__ == '__main__':
    print("d=%d: gamma_d=%.6f, D_d=%.6f, c_d=%.6f"%(d, gd, Dd, cd)); best = {k: np.zeros(4) for k in T}; bx = np.array([-9., -9., -9.]); viol = 0; done = 0
    for t in range(NB):
        try: o, ex = ratios(body())
        except Exception as e:
            if 'QH' in str(e) or isinstance(e, (AssertionError, TypeError, ValueError)): continue
            raise
        done += 1
        for k in T:
            q = o[k]/np.array(T[k]); viol += int((q > 1+(1e-7 if d < 4 or k in ('gb', 'gi', 'bi', 'io', 'go', 'bo') else 3e-3)).any()); best[k] = np.fmax(best[k], np.nan_to_num(q))
        bx = np.maximum(bx, ex); viol += ex[0] > 1+1e-9 or ex[1] > 1e-9 or ex[2] > 1+(1e-9 if d < 4 else 3e-3)
    print("bodies %d, violations %d; largest quotient (left side)/(constant * size) for width, diameter, mean width, R (0.000: no constant claimed)"%(done, viol))
    for k in T: print("  %s, %s: "%tuple(k)+"  ".join("%.4f"%x for x in best[k]))
    print("  Lemma 7.2: %.5f (<= 1);  Theorem 5(a): %.2e (<= 0);  Theorem 5(b): %.5f (< 1)"%tuple(bx))
