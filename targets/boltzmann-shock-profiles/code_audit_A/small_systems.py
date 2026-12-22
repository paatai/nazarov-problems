# Curated by Paata Ivanisvili
# Random small systems with a BGK term (setting of Theorem 3).  (i) Sum of the indices of all Maxwellians with flux J is 0
# (this is what the trivial index of the polytope says).  (ii) With exactly two Maxwellians the connecting orbit is computed.
import numpy as np
from scipy.optimize import linprog
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
rng = np.random.default_rng(11)

def maxw(m, phi, a0=None):                       # alpha with sum exp(alpha.phi_i) phi_i = m  (convex problem, damped Newton)
    a = np.zeros(phi.shape[1]) if a0 is None else a0.copy()
    for _ in range(300):
        w = np.exp(phi@a); g = phi.T@w-m
        if np.abs(g).max() < 1e-13*(1+np.abs(m).max()): return a
        d = np.linalg.solve((phi.T*w)@phi, -g); t = 1.; F0 = w.sum()-a@m
        while t > 1e-14:
            b = a+t*d; e = phi@b
            if e.max() < 600 and np.exp(e).sum()-b@m <= F0+1e-4*t*(g@d): break
            t /= 2
        a = a+t*d
    return a

def rests(xi, phi, J, tries=150):                # all alpha with sum xi_i exp(alpha.phi_i) phi_i = J, by many starts
    sol = []; n, m = phi.shape
    # starting points: Maxwellians of random points of the polytope
    A = (xi[:, None]*phi).T; V = []
    for _ in range(60):
        r = linprog(rng.normal(size=n), A_eq=A, b_eq=J, bounds=[(0, None)]*n, method='highs')
        if r.status == 0: V.append(r.x)
        elif r.status == 3: return None          # unbounded
    if not V: return []
    V = np.array(V)
    for _ in range(tries):
        f = rng.dirichlet(np.ones(len(V))*rng.choice([.05, .3, 1.]))@V; a = maxw(phi.T@f, phi)
        for _ in range(80):
            w = xi*np.exp(np.clip(phi@a, -700, 600)); g = phi.T@w-J; H = (phi.T*w)@phi
            if np.linalg.cond(H) > 1e14: break
            d = np.linalg.solve(H, -g); t = min(1., 2/max(1e-300, np.abs(phi@d).max())); a = a+t*d
            if np.abs(phi@d).max() < 1e-12: break
        w = xi*np.exp(np.clip(phi@a, -700, 600))
        if np.abs(phi.T@w-J).max() < 1e-9*(1+np.abs(J).max()) and not any(np.abs(phi@(a-b)).max() < 1e-6 for b in sol): sol.append(a)
    return sol

def field(xi, phi):
    st = {'a': None}
    def X(t, f):
        st['a'] = maxw(phi.T@f, phi, st['a']); return (np.exp(phi@st['a'])-f)/xi
    return X

tot, cnt, bad, conn, fail = 0, {}, 0, 0, 0
for trial in range(600):
    n = int(rng.integers(5, 8)); xi = rng.choice([-1, 1], n)*rng.uniform(.3, 3, n)
    if (xi > 0).all() or (xi < 0).all(): continue
    en = xi**2+rng.uniform(0, 3, n)*rng.integers(0, 2, n)
    phi = np.c_[np.ones(n), xi, en]
    if np.linalg.matrix_rank(phi) < 3: continue
    J = phi.T@np.exp(rng.normal(size=n)*1.5)
    R = rests(xi, phi, J)
    if not R:
        if R == []: cnt[0] = cnt.get(0, 0)+1; tot += 1
        continue
    tot += 1; cnt[len(R)] = cnt.get(len(R), 0)+1
    sg = [np.sign(np.linalg.eigvalsh((phi.T*(xi*np.exp(phi@a)))@phi)) for a in R]
    s = sum((-1)**int((x < 0).sum()) for x in sg); bad += (s != 0)
    if len(R) == 2:                               # shoot along the 1-dim. unstable or stable manifold if there is one
        X = field(xi, phi); h = lambda f: (xi*(f*np.log(f)-f)).sum(); M = [np.exp(phi@a) for a in R]
        if h(M[0]) < h(M[1]): M = M[::-1]
        B = null_space((xi[:, None]*phi).T); done = False
        for (src, dst, sign) in ((M[0], M[1], 1), (M[1], M[0], -1)):
            Jc = np.array([(X(0, src+1e-6*b)-X(0, src-1e-6*b))/2e-6 for b in B.T]).T; L = B.T@Jc; ev, W = np.linalg.eig(L); ev = ev.real*sign
            if (ev > 1e-9).sum() == 1:
                v = B@W[:, np.argmax(ev)].real; res = []
                for s0 in (1, -1):
                    f0 = src+s0*1e-4*v/np.abs(v/src).max()
                    leave = lambda t, f: f.min()-1e-9
                    leave.terminal = True
                    q = solve_ivp(lambda t, f: sign*X(t, f), (0, 400), f0, rtol=1e-9, atol=1e-11, events=leave, method='LSODA'); res.append((np.abs(q.y[:, -1]/dst-1).max(), q.y.min()))
                ok = min(r[0] for r in res) < 1e-3; conn += ok; fail += (not ok); done = True; break
print("systems with bounded polytope:", tot, "| number of Maxwellians with flux J -> number of systems:", dict(sorted(cnt.items())))
print("sum of indices different from 0:", bad)
print("two Maxwellians and a one-dimensional manifold: connecting orbit found:", conn, " not found:", fail)
