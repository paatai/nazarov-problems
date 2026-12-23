# Curated by Paata Ivanisvili
# Random small systems with a BGK term (setting of Theorem 3, invariants 1, xi, energy).  J is the flux of a random Maxwellian;
# admissibility of J is decided by a linear program.  All Maxwellians with flux J are found by a scan of exp(beta*xi-kappa*en).
# (i)   Sum of the indices (-1)^(number of negative eigenvalues of sum xi_i M_i phi_i phi_i^T): the trivial index of the
#       polytope predicts 0 for admissible J.
# (ii)  Two Maxwellians, h(M-)>h(M+): dim W^u(M-)+dim W^s(M+)=dim Lambda+1 (a connecting orbit from M- to M+ is generically
#       impossible with a smaller sum).
# (iii) If one of the two manifolds is one-dimensional, the connecting orbit is computed (exact linearization, DOP853).
# usage: python3 small_systems.py [number of trials]
import sys
import numpy as np
from scipy.optimize import linprog, brentq
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
NTR = int(sys.argv[1]) if len(sys.argv) > 1 else 300
rng = np.random.default_rng(11)

def maxw(m, phi, a0):                       # alpha with sum exp(alpha.phi_i) phi_i = m (convex, damped Newton)
    a = a0.copy()
    for _ in range(200):
        w = np.exp(phi@a); g = phi.T@w-m
        if np.abs(g).max() < 1e-13*(1+np.abs(m).max()): return a
        d = np.linalg.solve((phi.T*w)@phi, -g); t = 1.; F0 = w.sum()-a@m
        while t > 1e-12:
            b = a+t*d; e = phi@b
            if e.max() < 600 and np.exp(e).sum()-b@m <= F0+1e-4*t*(g@d)+1e-15*abs(F0): break
            t /= 2
        a = a+t*d
        if np.abs(phi@d).max() < 1e-14: return a
    return a

def rests(xi, en, J, starts=400):
    j, P, E = J; A, B = P/j, E/j
    be = rng.normal(size=starts)*rng.choice([.3, 1, 4, 15], starts); ka = rng.normal(size=starts)*rng.choice([.3, 1, 4, 15], starts)
    c1, c2 = xi*(xi-A), xi*(en-B)
    def G(be, ka):
        e = be[:, None]*xi-ka[:, None]*en; w = np.exp(e-e.max(1, keepdims=True)); return w@c1, w@c2, w@(c1*xi), -(w@(c1*en)), w@(c2*xi), -(w@(c2*en)), w@xi
    for _ in range(80):
        g1, g2, a11, a12, a21, a22, _s = G(be, ka); D = a11*a22-a12*a21; D = np.where(np.abs(D) < 1e-300, 1e-300, D)
        d1, d2 = -(a22*g1-a12*g2)/D, -(-a21*g1+a11*g2)/D; q = np.maximum(1, np.hypot(d1, d2)/(.5+.2*np.hypot(be, ka)))
        be = np.clip(be+d1/q, -1e3, 1e3); ka = np.clip(ka+d2/q, -1e3, 1e3)
    g1, g2, *_r, s = G(be, ka); ok = (np.abs(g1) < 1e-11) & (np.abs(g2) < 1e-11) & (s*j > 0) & (np.hypot(be, ka) < 500) & (np.hypot(d1, d2) < 1e-6)
    sol = []
    for b, k in zip(be[ok], ka[ok]):
        if not any(np.hypot(b-p[0], k-p[1]) < 1e-5*(1+np.hypot(b, k)) for p in sol): sol.append((b, k))
    out = []
    for b, k in sol:
        e = b*xi-k*en; w = np.exp(e-e.max()); r = j/(w@xi); out.append(np.array([np.log(r)-e.max(), b, -k]))
    return out

def cold(xi, en, J, R):                      # follow the solutions of the momentum equation in kappa; finds very cold Maxwellians
    j, P, E = J; A, B = P/j, E/j; n = len(xi); out = list(R); prev = None
    def val(b, k):
        e = b*xi-k*en; w = np.exp(e-e.max()); return w@(xi*(xi-A)), w@(xi*(en-B)), w@xi
    for k in np.geomspace(1e-3, 400, 1200):
        bs = np.linspace(-1200, 1200, 24001) if k > 5 else np.linspace(-150, 150, 6001)
        e = bs[:, None]*xi-k*en; w = np.exp(e-e.max(1, keepdims=True)); v = w@(xi*(xi-A)); cur = []
        for i in np.nonzero(v[1:]*v[:-1] < 0)[0]:
            b = brentq(lambda b: val(b, k)[0], bs[i], bs[i+1], xtol=1e-13); g = val(b, k)
            if g[2]*j > 0: cur.append((b, k, g[1]))
        if prev is not None and len(prev) == len(cur):
            for (b0, k0, d0), (b1, k1, d1) in zip(prev, cur):
                if d0*d1 < 0:                   # polish with Newton in (beta, kappa)
                    bm, km = (b0+b1)/2, (k0+k1)/2
                    for _ in range(200):
                        e = bm*xi-km*en; w = np.exp(e-e.max()); c1, c2 = xi*(xi-A), xi*(en-B)
                        d = np.linalg.solve([[w@(c1*xi), -(w@(c1*en))], [w@(c2*xi), -(w@(c2*en))]], [-(w@c1), -(w@c2)]); q = max(1, np.abs(d).max()/2); bm += d[0]/q; km += d[1]/q
                        if np.abs(d).max() < 1e-12: break
                    e = bm*xi-km*en; a = np.array([np.log(j/(np.exp(e-e.max())@xi))-e.max(), bm, -km])
                    if np.abs(d).max() < 1e-9 and not any(np.hypot(a[1]-q[1], a[2]-q[2]) < 1e-3*(1+np.hypot(a[1], a[2])) for q in out): out.append(a)
        prev = cur
    return out

tot, cnt, wrong, conn, fail, inad, cnti, dimbad, two, extra, nottested = 0, {}, 0, 0, 0, 0, {}, 0, 0, 0, 0
for trial in range(NTR):
    n = int(rng.integers(5, 8)); xi = rng.choice([-1, 1], n, p=[.35, .65])*rng.uniform(.3, 3, n)
    if (xi > 0).all() or (xi < 0).all(): continue
    en = xi**2+rng.uniform(0, 3, n)*rng.integers(0, 2, n); phi = np.c_[np.ones(n), xi, en]
    if np.linalg.matrix_rank(phi) < 3: continue
    M = np.exp(rng.normal()*1.5*xi-rng.exponential()*en); J = phi.T@(xi*M)
    if J[0] <= 0: continue
    lp = linprog(np.r_[np.zeros(n), -1], A_ub=np.c_[-np.eye(n), np.ones(n)], b_ub=np.zeros(n), A_eq=np.c_[phi.T/np.abs(J).max(), np.zeros(3)], b_eq=J/np.abs(J).max(), bounds=[(0, None)]*n+[(None, 1)], method='highs')
    adm = lp.status == 0 and lp.x[-1] > 1e-9
    R = rests(xi, en, J); neg = lambda a: int((np.linalg.eigvalsh((phi.T*(xi*np.exp(phi@a)))@phi) < 0).sum())
    s = sum((-1)**neg(a) for a in R)
    if adm and s != 0: extra += 1; R = cold(xi, en, J, R); s = sum((-1)**neg(a) for a in R)
    if not adm: inad += 1; cnti[(len(R), s)] = cnti.get((len(R), s), 0)+1; continue
    tot += 1; cnt[(len(R), s)] = cnt.get((len(R), s), 0)+1; wrong += (s != 0)
    if len(R) != 2 or s != 0: continue
    two += 1; F = [np.exp(phi@a) for a in R]; h = lambda a: (xi*np.exp(phi@a)*(phi@a-1)).sum()      # no underflow in log f
    if h(R[0]) < h(R[1]): F = F[::-1]; R = R[::-1]
    dimbad += (neg(R[1])-neg(R[0]) != 1)      # dim W^u(M) = n^- - neg(M)
    if min(f.min()/f.max() for f in F) < 1e-12: nottested += 1; continue      # too cold for the integration in double precision
    B = null_space((xi[:, None]*phi).T); st = [R[0]]
    def X(t, f): st[0] = maxw(phi.T@f, phi, st[0]); return (np.exp(phi@st[0])-f)/xi
    for i0, sg in ((0, 1), (1, -1)):
        s0 = F[i0]; Pi = (s0[:, None]*phi)@np.linalg.inv((phi.T*s0)@phi)@phi.T; ev, V = np.linalg.eig(B.T@((Pi-np.eye(n))/xi[:, None])@B); ev = ev.real*sg
        if (ev > 0).sum() != 1: continue
        v = B@V[:, np.argmax(ev)].real; Tm = min(4000., 40/np.abs(ev).min()); res = []
        for d in (1, -1):
            st[0] = R[i0]; ex = lambda t, f: f.min()
            ex.terminal = True; ex.direction = -1
            q = solve_ivp(lambda t, f: sg*X(t, f), (0, Tm), s0+d*1e-5*v/np.abs(v/s0).max(), rtol=1e-9, atol=1e-13*s0.max(), events=ex, method='DOP853')
            res.append((np.abs(q.y-F[1-i0][:, None]).max(0)/np.abs(F[1]-F[0]).max()).min())
        ok = min(res) < 1e-3; conn += ok; fail += (not ok)
        if not ok: print('not found: trial', trial, 'n', n, 'distances', res, 'eigenvalues', np.sort(ev).round(5), file=sys.stderr, flush=True)
        break
print("admissible J:", tot, "| (number of Maxwellians, sum of indices): count ->", dict(sorted(cnt.items())))
print("admissible J with sum of indices different from 0:", wrong, "| second search for very cold Maxwellians needed:", extra)
print("J not admissible:", inad, "| (number, sum of indices): count ->", dict(sorted(cnti.items())))
print("two Maxwellians:", two, "| dim W^u(M-)+dim W^s(M+) different from dim Lambda+1:", dimbad)
print("one-dimensional manifold: connecting orbit found:", conn, " not found:", fail, " (not integrated because a component is below 1e-12:", nottested, "systems)")
