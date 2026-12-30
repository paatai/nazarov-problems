# Curated by Paata Ivanisvili
# N121, audit 3: the chain of Sections 4-9 of HIGHER_2.md on random polytopes (floating point, not a proof): G<=3/5, (5.3), (6.1)-(6.5) without the assumption M<=2G, Lemma 7.1, (7.2), (8.1), (8.2),
# (8.5), (9.4).  All "slacks" must be >= 0 up to the grid error of the sections (about 1e-5).  Usage: python3 test_h2_chain.py seed seconds
import sys, time, numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, QhullError
sys.argv = sys.argv+["1", "0"] if len(sys.argv) < 3 else sys.argv; seed, Tm = sys.argv[1], float(sys.argv[2]); sys.argv = ["x", seed, "0"]
src = open(__file__.replace("test_h2_chain", "test_d3_polytopes")).read(); exec(src[:src.index("cube = np.array")])
def upper(x, y, s):                                        # upper concave envelope of the points (x,y) at s
    o = np.lexsort((-y, x)); X, Y = x[o], y[o]; H = []
    for p in zip(X, Y):
        if H and p[0]-H[-1][0] < 1e-12: continue
        while len(H) > 1 and (H[-1][1]-H[-2][1])*(p[0]-H[-2][0]) <= (p[1]-H[-2][1])*(H[-1][0]-H[-2][0]): H.pop()
        H.append(p)
    H = np.array(H); return np.interp(s, H[:, 0], H[:, 1]), np.hypot(*np.diff(H, axis=0).T).sum()
sl = {k: 9. for k in ("G<=3/5", "(5.3)", "(6.1),(6.5)", "Lemma 7.1", "(7.2)", "(8.5)", "(9.4)")}; cnt = 0; t0 = time.time(); N = 1200
def low(k, v): sl[k] = min(sl[k], float(v))
while time.time()-t0 < Tm:
    n = rng.integers(4, 12); k = rng.integers(3); V = rng.normal(size=(n, 3))*(10**rng.uniform(-1, .2, 3) if k else 1)
    if k == 2: m = rng.integers(3, 9); t = 2*np.pi*np.arange(m)/m; e = 10**rng.uniform(-1.5, 0); V = np.vstack([[0, 0, 1.], np.c_[e*np.cos(t), e*np.sin(t), 0*t]])+rng.uniform(0, .2)*rng.normal(size=(m+1, 3))
    try: d0 = data(V)
    except (QhullError, ValueError): continue
    if d0 is None: continue
    c, cb, s_, M, V = d0; o, R = ball(V); V = (V-o)/R; c = (c-o)/R; M = M/R; G = np.linalg.norm(c)
    if G < 1e-3: continue
    v = c/G; P = V[np.linalg.norm(V, axis=1) > 1-1e-8]; r = linprog(np.zeros(len(P)), A_eq=np.vstack([P.T, np.ones(len(P))]), b_eq=[0, 0, 0, 1])
    if r.status != 0: continue
    P = P[r.x > 1e-9]; tK = -(P @ v).min(); low("G<=3/5", .6-G); low("(5.3)", 8-16*G*G-2*(1+3*tK)*G)
    r = linprog(np.r_[np.zeros(len(P)), -1], A_eq=np.vstack([np.c_[P.T, v], np.r_[np.ones(len(P)), 0]]), b_eq=[0, 0, 0, 1], method="highs-ds")
    if r.status != 0: continue
    mu, a = r.x[:-1], r.x[-1]; i = np.argsort(-mu)[:3]
    if (mu > 1e-9).sum() > 3 or len(i) < 2: continue
    p, mu = P[i], mu[i]
    if len(i) == 2: p, mu = np.vstack([p, p[:1]]), np.r_[mu[0]/2, mu[1], mu[0]/2]
    j = min(range(3), key=lambda j: np.linalg.norm(p[(j+1) % 3]-p[(j+2) % 3])); p, mu = p[[(j+1) % 3, (j+2) % 3, j]], mu[[(j+1) % 3, (j+2) % 3, j]]
    if mu[0]+mu[1] < 1e-7: continue
    q = (mu[0]*p[0]+mu[1]*p[1])/(mu[0]+mu[1]); e = q-p[2]; e /= np.linalg.norm(e); S = e @ v; C = np.sqrt(max(1-S*S, 0))
    if C < .02: continue
    f = (v-S*e)/C; B = np.array([e, f, np.cross(e, f)]); p = p @ B.T; q = B @ q; W = V @ B.T
    if p[0, 1] > p[1, 1]: p = p[[1, 0, 2]]
    if p[0, 2] < -1e-12: p[:, 2] *= -1; W[:, 2] *= -1; q[2] *= -1
    eta = a*C; chi = np.sqrt(1-eta*eta); r1, r2 = np.hypot(p[0, 1]+eta, p[0, 2]), np.hypot(p[1, 1]+eta, p[1, 2]); xi = np.arctan2(p[0, 2], -(p[0, 1]+eta)) if r1 > 1e-9 else np.arctan2(-p[1, 2], p[1, 1]+eta) if r2 > 1e-9 else 0.; nu = q[0]; x1, x2 = p[0, 0], p[1, 0]
    low("(6.1),(6.5)", 1e-7-abs(p[2, 0]+chi)-abs(p[2, 1]+eta)); low("(6.1),(6.5)", 1e-6+min(x1, x2, nu, np.pi/2-xi, xi, tK+(-chi*S-eta*C), tK-(abs(S)*max(nu, x1)+eta*C) if S < 0 else 1))
    s1, s2 = -W[:, 0].min(), W[:, 0].max(); L = s1+s2; s = -s1+L*(np.arange(N)+.5)/N; ds = L/N; phi, _ = upper(W[:, 0], W[:, 1], s); (pm, pp), glen = upper(W[:, 0], W[:, 1], np.array([-s1, s2]))
    H = ConvexHull(W); E = set()
    for T in H.simplices:
        for u, w in ((0, 1), (1, 2), (0, 2)): E.add(tuple(sorted((T[u], T[w]))))
    E = np.array(list(E)); A, D = W[E[:, 0]], W[E[:, 1]]; ar = np.zeros(N)
    for k_, x in enumerate(s):
        m = (A[:, 0]-x)*(D[:, 0]-x) < 0; t = (x-A[m, 0])/(D[m, 0]-A[m, 0]); Q = A[m, 1:]+t[:, None]*(D[m, 1:]-A[m, 1:]); z = Q-Q.mean(0); o_ = np.argsort(np.arctan2(z[:, 1], z[:, 0])); z = z[o_]; ar[k_] = .5*np.sum(z[:, 0]*np.roll(z[:, 1], -1)-z[:, 1]*np.roll(z[:, 0], -1))
    sg, X = max(nu, x1), max(x1, x2); T = S*s+2/3*C*phi-C*eta/3; lam = (ar*T).sum()/ar.sum(); ts = np.linspace(-s1, s2, 241)
    def tent(t): g = np.where(s <= t, (s+s1)/max(t+s1, 1e-12), (s2-s)/max(s2-t, 1e-12)); w = g*g; return w/(w.sum()*ds)
    val = [(tent(t)*T).sum()*ds for t in ts]; t = ts[int(np.argmax(val))]; w = tent(t); low("Lemma 7.1", max(val)-lam+2e-5); mt = (s*w).sum()*ds; br = lambda y: max(y+eta, 0)
    low("(7.2)", (phi*w).sum()*ds-(1.5/C*(G-S*mt)+eta/2-.75/L*((s2-sg)*br(pp)+(s1-chi)*br(pm)))+1e-4/C)
    co, si = np.cos(xi), np.sin(xi); Ga = max(x1+eta+r1*co, eta+.5*(r1*(1+co)+r2*(1-co))+(1-xi/np.pi)*x1+xi/np.pi*x2)
    for _ in range(4):
        gL, gR = rng.uniform(.3, 1, 2); ka = gL+gR; V_ = np.cumsum(w)*ds-w*ds/2; g = gL-ka*V_; j_ = np.sqrt(np.maximum(1-g*g, 0)).sum()*ds; mR, mL = 3*ka*(s2-sg)/4/L, 3*ka*(s1-chi)/4/L
        TR = (1-gR)*pp-mR*br(pp)+max(Ga, s2-pp); TL = (1-gL)*pm-mL*br(pm)+max(chi+eta, s1-pm); low("(8.5)", 4*M-(j_+1.5*ka/C*(G-S*mt)+.5*ka*eta+TR+TL)+3e-4/C)
        d1, d2 = 1-s1, 1-s2; t_0 = 2*(t+s1)/L-1; u = np.linspace(-1, 1, N+1); u = (u[1:]+u[:-1])/2; te = np.where(u <= t_0, (u+1)/max(t_0+1, 1e-12), (1-u)/max(1-t_0, 1e-12))**2; te /= te.sum()*2/N; g0 = gL-ka*(np.cumsum(te)-te/2)*2/N; AA = 2+np.sqrt(np.maximum(1-g0*g0, 0)).sum()*2/N+1.5*ka/C*(G-S*t_0/2)-8*G
        BL, BR = 2-gL+9*ka/8*max(S, 0)/C, 2-gR+9*ka/8*max(-S, 0)/C; F = gL*(chi+eta-1)+gR*(Ga-1)+.5*ka*eta-d1*BL-d2*BR-(mL+mR)*eta-mR*max(1-Ga, 0)-max(gL+mL-1, 0)*np.sqrt(max(1-s1*s1, 0))-max(gR+mR-1, 0)*np.sqrt(max(1-s2*s2, 0)); low("(9.4)", 4*M-8*G-AA-F+3e-4/C)
    cnt += 1
print("%d polytopes; smallest slacks:" % cnt, {k: float("%.4g" % x) for k, x in sl.items()})
