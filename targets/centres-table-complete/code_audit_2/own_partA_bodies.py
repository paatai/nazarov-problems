# Curated by Paata Ivanisvili
# N121, audit 2, Part A: tests on polygons (floating point; not a proof).
# (1) formula (4.1) against difference quotients; D>0 for maximizing-type polygons is NOT tested, only the formula.  (2) Lemma A5: J_{G,tau}(K'') <= dual bound for random polygons K'' in the
# class K(psi) and random admissible (tau,g_r,g_l), three modes.  (3) formula (7.2) = d/dS of the dual bound with the choice of Lemma A13, against difference quotients of my own quadrature.
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(7); pi = np.pi
def hull(P):
    P = sorted(map(tuple, P)); 
    def half(P):
        H = []
        for p in P:
            while len(H) > 1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0]) <= 0: H.pop()
            H.append(p)
        return H
    a, b = half(P), half(P[::-1]); return np.array(a[:-1]+b[:-1])
def J(P, G, tau):
    Q = np.roll(P, -1, 0); cr = P[:, 0]*Q[:, 1]-P[:, 1]*Q[:, 0]; return ((P[:, 1]+Q[:, 1])*cr).sum()/6-G*cr.sum()/2-tau*np.hypot(*(Q-P).T).sum()
# (1)
err = 0; n1 = 0
while n1 < 400:
    psi = rng.uniform(.02, 1.2); chi = rng.uniform(max(-psi, psi-.4), psi); S, c = np.sin(psi), np.sin(chi); p = np.array([np.cos(psi), -S]); q = lambda x: np.array([-np.cos(x), np.sin(x)])
    X = rng.uniform(-1, 1, (rng.integers(1, 9), 2)); X = X[(np.hypot(*X.T) < 1)]; d = q(chi)-p; X = X[((X[:, 1]-p[1])*d[0]-(X[:, 0]-p[0])*d[1]) < -.02*np.hypot(*d)] if len(X) else X     # above the line pq
    if len(X) == 0 or X[:, 1].max() < max(c, -S)+.05: continue
    G, tau = rng.uniform(.34, .5), rng.uniform(0, .5); H = hull(np.vstack([p, q(chi), X])); i = np.argmin(np.hypot(*(H-q(chi)).T)); T = H[i-1]                                        # hull is counterclockwise: p, ..., T, q
    if np.hypot(*(T-p)) < 1e-9: T = H[(i+1) % len(H)]
    n = (psi-chi)/2; t = np.array([np.sin(chi), np.cos(chi)]); v = T-q(chi); qT = np.hypot(*v); z = np.arccos(t @ v/qT)
    D = np.cos(n)**2*(3*G+S-2*c)/3+tau*(np.cos(z)-np.sin(n))-.5*qT*np.sin(z)*(G-(2*c+T[1])/3); h = 1e-5; HH = lambda x: np.array([q(x) if j == i else H[j] for j in range(len(H))])
    err = max(err, abs((J(HH(chi+h), G, tau)-J(HH(chi-h), G, tau))/2/h-D)); n1 += 1
print("(1) formula (4.1): largest error of the difference quotient in %d polygons: %.1e" % (n1, err))
# (2)
def side(s, G, Y, tau, g0):
    x0 = np.sqrt(1-s*s)
    if s >= G: q, y1, E = s-G, s, 0.
    else: a = G-s; q, y1 = a/2, G+a/2; E = -3/8*a*a*x0
    if s-G >= tau: return quad(lambda y: (y-G-tau)*np.sqrt(1-y*y), s, Y)[0]-tau*s*x0+0*0, -tau*Y, "A" if True else ""
    rad = (G+tau)**2-G*G+q*q+2*g0; y2 = G+tau+np.sqrt(rad) if rad >= 0 else 9
    g = lambda y: g0 if y <= y1 else g0-.5*((y-G)**2-q*q)
    e = y2 if y1 <= y2 <= Y else Y
    if e == Y and g(Y) < -tau: return None
    v = E+g0*x0-quad(lambda y: np.sqrt(max(tau**2-g(y)**2, 0)), s, e, points=[y1] if s < y1 < e else None, limit=200)[0]
    if e < Y: v += quad(lambda y: (y-G-tau)*np.sqrt(1-y*y), e, Y)[0]; return v, -tau*Y, "C"
    return v, g(Y), "F"
worst = 9; modes = {}; m = 0
while m < 3000:
    psi = rng.uniform(0, 1.15) if rng.random() < .8 else rng.uniform(0, .05); S = np.sin(psi); G = rng.uniform(.34, .45); a = (3*G+S)/2
    if a >= 1: continue
    Y = rng.uniform(a, 1) if rng.random() < .7 else 1.; tau = rng.uniform(.02, .4); r = [side(s, G, Y, tau, -tau*rng.uniform(.02, .98)) for s in (-S, S)]
    if None in r: continue
    B = r[0][0]+r[1][0]+abs(r[0][1]-r[1][1])*np.sqrt(1-Y*Y)+2/3*S*S*np.sqrt(1-S*S)-2*tau; p = np.array([np.cos(psi), -S]); best = -9
    for _ in range(12):
        k = rng.integers(1, 30); th = rng.uniform(-psi, pi-psi, k); R = rng.uniform(.6, 1, k)**.3; X = np.c_[R*np.cos(th), R*np.sin(th)]; X = X[X[:, 1] < Y]; w = np.sqrt(max(1-Y*Y, 0))
        X = np.vstack([X, [rng.uniform(-w, w), Y], p, -p]); best = max(best, J(hull(X), G, tau))
    worst = min(worst, B-best); key = r[0][2]+r[1][2]; modes[key] = modes.get(key, 0)+1; m += 1
print("(2) Lemma A5: smallest (bound - J) over %d parameter choices x 12 polygons: %.5f ; modes %s" % (m, worst, modes))
# (2') one side, Lemma A4: concave maximization over discretised concave xi (nodes; the bound sqrt(1-y^2)), against the best and against random dual parameters.
from scipy.optimize import minimize
N = 36; gap = []; viol = 9
for it in range(60):
    S = rng.uniform(0, .85); s = -S if rng.random() < .5 else S; G = rng.uniform(.34, .45); lo = (3*G+S)/2
    if lo >= 1: continue
    Y = min(1., rng.uniform(lo, 1.1)); tau = rng.uniform(.03, .35); x0 = np.sqrt(1-s*s); y = s+(Y-s)*np.linspace(0, 1, N+1); h = y[1]-y[0]; ub = np.sqrt(np.maximum(1-y*y, 0))
    cand = [(side(s, G, Y, tau, -tau*a), a) for a in np.linspace(.01, .99, 60)]; cand = [c for c in cand if c[0]]
    if not cand: continue
    for pick in ("best", "random"):
        # dual value for a fixed end value e=xi(Y): B - g(Y) e ; compare with the maximum of Phi(xi)+g(Y) xi(Y)
        (B, gY, md), a = min(cand, key=lambda c: c[0][0]) if pick == "best" else cand[rng.integers(len(cand))]
        def F(x, gY=gY):
            d = np.diff(x)/h; r = np.sqrt(1+d*d); w = np.full(N+1, h); w[0] = w[-1] = h/2
            grad = w*(y-G); gg = -tau*d/r; grad[1:] += gg; grad[:-1] -= gg; grad[-1] += gY
            return -((w*(y-G)*x).sum()-tau*h*r.sum()+gY*x[-1]), -grad
        A = np.zeros((N-1, N+1)); 
        for i in range(N-1): A[i, i:i+3] = [-1, 2, -1]
        x = x0+(0-x0)*np.linspace(0, 1, N+1); x = np.minimum(x, ub); cons = [{"type": "ineq", "fun": lambda x: A @ x, "jac": lambda x: A}, {"type": "eq", "fun": lambda x: np.array([x[0]-x0]), "jac": lambda x: np.eye(1, N+1)}]
        r = minimize(F, x, jac=True, bounds=[(-ub[i]-1e-12, ub[i]+1e-12) for i in range(N+1)], constraints=cons, method="SLSQP", options=dict(maxiter=400, ftol=1e-11)); val = -r.fun; viol = min(viol, B-val)
        if pick == "best": gap.append(B-val)
print("(2') Lemma A4: smallest (dual bound - discretised maximum): %.5f ; with the best g_0 in the family the gap has median %.5f (discretisation error about h^2)" % (viol, np.median(gap)))
