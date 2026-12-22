# Curated by Paata Ivanisvili
# Random small systems with a BGK term (setting of Theorem 3, invariants 1, xi, energy).  The flux J is the flux of a random
# Maxwellian; admissibility of J is decided by a linear program.  All Maxwellians with flux J are found by a scan of the
# two-parameter family exp(beta*xi-kappa*en).  (i) Sum of the indices (-1)^(number of negative eigenvalues of
# sum xi_i M_i phi_i phi_i^T): 0 is what the trivial index of the polytope predicts for admissible J.
# (ii) With exactly two Maxwellians the connecting orbit is computed when one of the invariant manifolds is one-dimensional.
import numpy as np
from scipy.optimize import linprog
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
rng = np.random.default_rng(11)

def maxw(m, phi, a0):
    a = a0.copy()
    for _ in range(200):
        w = np.exp(phi@a); g = phi.T@w-m
        if np.abs(g).max() < 1e-12*(1+np.abs(m).max()): return a
        d = np.linalg.solve((phi.T*w)@phi, -g); t = 1.; F0 = w.sum()-a@m
        while t > 1e-14:
            b = a+t*d; e = phi@b
            if e.max() < 600 and np.exp(e).sum()-b@m <= F0+1e-4*t*(g@d): break
            t /= 2
        a = a+t*d
    return a

def rests(xi, en, J, starts=3000):
    j, P, E = J; A, B = P/j, E/j; n = len(xi)
    be = rng.normal(size=starts)*rng.choice([.3, 1, 4, 15], starts); ka = rng.normal(size=starts)*rng.choice([.3, 1, 4, 15], starts)
    c1, c2 = xi*(xi-A), xi*(en-B)
    def G(be, ka):
        e = be[:, None]*xi-ka[:, None]*en; w = np.exp(e-e.max(1, keepdims=True)); return w@c1, w@c2, w@(c1*xi), -(w@(c1*en)), w@(c2*xi), -(w@(c2*en)), w@xi
    for _ in range(120):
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

tot, cnt, wrong, conn, fail, inad, cnti = 0, {}, 0, 0, 0, 0, {}
for trial in range(1500):
    n = int(rng.integers(5, 9)); xi = rng.choice([-1, 1], n, p=[.35, .65])*rng.uniform(.3, 3, n)
    if (xi > 0).all() or (xi < 0).all(): continue
    en = xi**2+rng.uniform(0, 3, n)*rng.integers(0, 2, n); phi = np.c_[np.ones(n), xi, en]
    if np.linalg.matrix_rank(phi) < 3: continue
    M = np.exp(rng.normal()*1.5*xi-rng.exponential()*en); J = phi.T@(xi*M)
    if J[0] <= 0: continue
    lp = linprog(np.r_[np.zeros(n), -1], A_ub=np.c_[-np.eye(n), np.ones(n)], b_ub=np.zeros(n), A_eq=np.c_[phi.T/np.abs(J).max(), np.zeros(3)], b_eq=J/np.abs(J).max(), bounds=[(0, None)]*n+[(None, 1)], method='highs')
    adm = lp.status == 0 and lp.x[-1] > 1e-9
    R = rests(xi, en, J)
    s = sum((-1)**int((np.linalg.eigvalsh((phi.T*(xi*np.exp(phi@a)))@phi) < 0).sum()) for a in R)
    if not adm: inad += 1; cnti[(len(R), s)] = cnti.get((len(R), s), 0)+1; continue
    tot += 1; cnt[(len(R), s)] = cnt.get((len(R), s), 0)+1; wrong += (s != 0)
    if len(R) == 2 and s == 0:
        F = [np.exp(phi@a) for a in R]; h = lambda f: (xi*(f*np.log(f)-f)).sum()
        if h(F[0]) < h(F[1]): F = F[::-1]; R = R[::-1]
        st = [R[0]]
        def X(t, f): st[0] = maxw(phi.T@f, phi, st[0]); return (np.exp(phi@st[0])-f)/xi
        B = null_space((xi[:, None]*phi).T)
        for (i0, i1, sg) in ((0, 1, 1), (1, 0, -1)):
            src, dst = F[i0], F[i1]; st[0] = R[i0]; sc = 1e-6*src.min()
            Jc = np.array([(X(0, src+sc*b)-X(0, src-sc*b))/(2*sc) for b in B.T]).T; ev, W = np.linalg.eig(B.T@Jc); ev = ev.real*sg
            if (ev > 1e-7).sum() == 1:
                v = B@W[:, np.argmax(ev)].real; res = []
                for s0 in (1, -1):
                    st[0] = R[i0]; ex = lambda t, f: (f/dst).min()-1e-7
                    ex.terminal = True
                    try: q = solve_ivp(lambda t, f: sg*X(t, f), (0, 600), src+s0*1e-4*v/np.abs(v/src).max(), rtol=1e-8, atol=1e-12*src.max(), events=ex, method='LSODA'); res.append(np.abs(q.y[:, -1]/dst-1).max())
                    except Exception: res.append(9.)
                ok = min(res) < 2e-2; conn += ok; fail += (not ok); break
print("admissible J:", tot, "| (number of Maxwellians, sum of indices): count ->", dict(sorted(cnt.items())))
print("admissible J with sum of indices different from 0:", wrong)
print("J not admissible:", inad, "| (number, sum of indices): count ->", dict(sorted(cnti.items())))
print("admissible, two Maxwellians, a one-dimensional manifold: connecting orbit found:", conn, " not found:", fail)
