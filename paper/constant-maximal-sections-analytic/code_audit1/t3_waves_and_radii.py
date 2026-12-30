# Curated by Paata Ivanisvili
# N110, paper audit 1. (1) Section 9: brute-force lists of representations in K for J = 6; m_ij; the full truncated cell problem (9.6) by fixed point
# iteration, and a direct test of (9.1) on lines. (2) Lemma 3.5 for d = 7..12 on extremal N(t). (3) Prop. 4.1: size of V at the best sphere for test functions.
import numpy as np, itertools, math
rng = np.random.default_rng(3)
def nuij(J, i, j, k=1): v = [0]*J; v[i] += k; v[j] -= k; return tuple(v)
J = 6; R = 7; K = {nuij(J, i, j, k): (i, j, k) for i in range(J) for j in range(i+1, J) for k in range(-R, R+1) if k}
bad = 0
for (i, j) in [(0, 1), (1, 4), (0, 5)]:
    for k in range(1, 5):
        tgt = nuij(J, i, j, k); reps = set()
        for mu in K:
            mu2 = tuple(a-b for a, b in zip(tgt, mu))
            if mu2 in K: reps.add((mu, mu2))
        exp = {(nuij(J, i, j, l), nuij(J, i, j, k-l)) for l in range(-R, R+1) if l and l != k and abs(k-l) <= R} | {p for a in range(J) if a not in (i, j) for p in [(nuij(J, i, a, k), nuij(J, a, j, k)), (nuij(J, a, j, k), nuij(J, i, a, k))]}
        bad += reps != exp
print("(1a) representations of k nu_ij in K+K differ from the paper's list in %d of 12 cases (J=6)" % bad)
# (1b) truncated system for moderate J, all nu in L with |nu| <= L
def solve(J, eta, M, Lmax, seed=0):
    r = np.random.default_rng(seed); x = np.sort(r.uniform(0, 1, J))[::-1]*3; y = r.uniform(-1, 1, J)
    base = [v for v in itertools.product(range(-Lmax, Lmax+1), repeat=J) if sum(v) == 0 and 0 < sum(map(abs, v)) <= 2*Lmax]; idx = {v: n for n, v in enumerate(base)}
    V = np.array(base); xi = np.c_[V @ x, eta*(V @ y)]; u = xi/np.linalg.norm(xi, axis=1)[:, None]; q = np.zeros(len(V)); fixed = np.zeros(len(V), bool); fam = {}
    for i in range(J):
        for j in range(i+1, J):
            for k in range(-Lmax, Lmax+1):
                if k: fam[idx[nuij(J, i, j, k)]] = (i, j, k)
            q[idx[nuij(J, i, j)]] = 1; q[idx[nuij(J, j, i)]] = -1; fixed[idx[nuij(J, i, j)]] = fixed[idx[nuij(J, j, i)]] = True
    pairs = [[(a, idx[t]) for a, mu in enumerate(base) for t in [tuple(p-s for p, s in zip(v, mu))] if t in idx] for v in base]
    pairs = [np.array(p) for p in pairs]
    B = lambda q: np.array([((u[p[:, 0]] @ u[n])*(u[p[:, 1]] @ u[n])*q[p[:, 0]]*q[p[:, 1]]).sum() if len(p) else 0. for n, p in enumerate(pairs)])
    sg = np.where((xi[:, 0] > 0) | ((xi[:, 0] == 0) & (xi[:, 1] > 0)), 1., -1.)
    for it in range(200):
        b = B(q); mij = {(i, j): -b[idx[nuij(J, i, j)]]/2 for i in range(J) for j in range(i+1, J)}; m = M*sg
        for n, (i, j, k) in fam.items(): m[n] = np.sign(k)*mij[(i, j)]
        qn = np.where(fixed, q, -b/(2*m)); e = abs(qn-q).max(); q = qn
        if e < 1e-14: break
    res = abs(B(q)+2*m*q).max(); return V, xi, u, q, m, mij, res, it, e
for J, L in ((4, 4), (5, 3)):
    V, xi, u, q, m, mij, res, it, e = solve(J, 0.05, 400., L)
    print("(1b) J=%d, |nu|<=%d (%d modes): %d iterations, last step %.0e, residual of (9.6) %.1e; m_ij in [%.3f, %.3f], -(J-2) = %d; max |q| outside +-nu_ij: %.3f" % (J, L, len(V), it, e, res, min(mij.values()), max(mij.values()), -(J-2), np.sort(abs(q))[::-1][J*(J-1)]))
# (1c) direct test of (9.1): mean over the line <v,u>=z of (d_u g - m(u))^2 for u = u_nu, from the coefficients of all parallel frequencies.
# The truncated system is solved only for |nu| <= L; sums mu+mu' outside this set are reported separately (truncation error, not a test of the paper).
def line_mean(z, uu, mu_, V, xi, u, q, inset):
    c = -(q*(u @ uu)); perp = np.array([-uu[1], uu[0]]); S = xi[:, None, :]+xi[None, :, :]; par = abs(S @ perp) < 1e-9; T = c[:, None]*c[None, :]*np.exp(1j*z*(S @ uu))*par
    lin = (c*np.exp(1j*z*(xi @ uu))*(abs(xi @ perp) < 1e-9)).sum(); return ((T*inset).sum()-2*mu_*lin+mu_**2).real, (T*~inset).sum().real
for J, L in ((4, 4), (5, 3)):
    V, xi, u, q, m, mij, res, it, e = solve(J, 0.05, 400., L); S = V[:, None, :]+V[None, :, :]; inset = abs(S).sum(-1) <= 2*L; a = b = 0
    for n in rng.choice(len(V), 14, replace=False):
        vals = np.array([line_mean(z, u[n], m[n], V, xi, u, q, inset) for z in (0., .7, 1.9, 5.3)]); a = max(a, np.ptp(vals[:, 0])/max(1, m[n]**2)); b = max(b, abs(vals[:, 1]).max())
    print("(1c) J=%d: variation of the line means in z for 14 directions u_nu: %.1e from the frequencies |nu|<=L ; terms outside the truncated set: up to %.1e" % (J, a, b))
# (2) Lemma 3.5 for d > 6, exact formulas for N and L = int N. A good point needs about N >= 2 (log N)^6 for smooth N, so N(T) = 3000 is below the threshold
# N_* of the lemma (a first run with this value found no good points); here N(T) = 1e9 and 1e12.
def ell(x): return np.log(x)**2
def good(f, t):
    N = f(t)
    if N <= 1: return False
    w = 2*ell(N)/N; return t-w >= 0 and t+w < 1 and max(f(t+w)-N, N-f(t-w)) <= N/ell(N)**2
forms = {"N0/(1-t)": (lambda t: 1/(1-t), lambda t: -np.log1p(-t)), "N0 (1-t)^-6": (lambda t: (1-t)**-6., lambda t: ((1-t)**-5.-1)/5),
         "N0 (1+1e-3/(0.51-t)^2), t<0.505": (lambda t: 1+1e-3/(.51-min(t, .505))**2, lambda t: t+1e-3*(1/(.51-min(t, .505))-1/.51)+max(t-.505, 0)*1e-3/.005**2),
         "N0 4^floor(12t)": (lambda t: 4.0**np.floor(12*t), lambda t: sum(4.0**k*min(max(t-k/12, 0), 1/12) for k in range(13)))}
print("(2) first good t <= 1/2 with N^{3-d/2} e^{2(L(t)-L(0))} >= B (T=0, h=1):")
for d in (7, 9, 12, 20):
    for N0 in (1e9, 1e12):
        out = []
        for name, (f, L) in forms.items():
            hit = next((t for t in np.linspace(0, .5, 4001) if good(lambda s: N0*f(s), t) and (3-d/2)*np.log(N0*f(t))+2*N0*L(t) >= np.log(1e4)), None); out.append("%s: %s" % (name, "t=%.4f" % hit if hit is not None else "NONE"))
        print("    d=%2d N0=%.0e  " % (d, N0) + " ; ".join(out))
