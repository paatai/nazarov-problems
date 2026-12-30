# Curated by Paata Ivanisvili
# Independent test (hostile audit) of Lemma 5.3: complex packets for an operator h^{ij}d_i d_j + b^j d_j + K^2 beta^2 in R^3
# with variable coefficients, a phase psi with margin mu in (J), and Kmu^3 = K^{eps0}.
# The Taylor equations are solved by least squares on homogeneous polynomials (not with the right inverse of Lemma 5.2).
# Dense coefficient vectors, product tables; one core.
import itertools, math, sys
import numpy as np
n = 3
L = int(sys.argv[1]) if len(sys.argv) > 1 else 8
J1 = int(sys.argv[2]) if len(sys.argv) > 2 else 3
DEG = L
mon = [m for d in range(DEG+1) for m in itertools.product(range(d, -1, -1), repeat=n) if sum(m) == d]
ix = {m: i for i, m in enumerate(mon)}; M = len(mon); degs = np.array([sum(m) for m in mon]); arr = np.array(mon)
I, J, T = [], [], []
for i, a in enumerate(mon):
    for j, b in enumerate(mon):
        if degs[i]+degs[j] <= DEG: I.append(i); J.append(j); T.append(ix[tuple(x+y for x, y in zip(a, b))])
I, J, T = map(np.array, (I, J, T))
def mul(f, g): return np.bincount(T, (f[I]*g[J]).real, M)+1j*np.bincount(T, (f[I]*g[J]).imag, M)
Dm = []
for i in range(n):
    A = np.zeros((M, M))
    for c, a in enumerate(mon):
        if a[i]: k = list(a); k[i] -= 1; A[ix[tuple(k)], c] = a[i]
    Dm.append(A)
sel = [np.where(degs == d)[0] for d in range(DEG+1)]
def ev(f, X):
    out = np.zeros(X.shape[0], complex)
    for c, a in zip(f, arr):
        if c != 0: out += c*np.prod(X**a, axis=1)
    return out
def unit(*a): r = np.zeros(M, complex); r[ix[a]] = 1; return r
one = unit(0, 0, 0); xs = [unit(*[int(i == k) for k in range(n)]) for i in range(n)]
def rp(rng, d0, d1, size): return np.where((degs >= d0) & (degs <= min(d1, DEG)), size*rng.uniform(-1, 1, M), 0).astype(complex)
def quad(Q): return sum(Q[i, j]/2*mul(xs[i], xs[j]) for i in range(n) for j in range(n))
def transport(p, rhs, m):             # homogeneous solution of degree m+1 of p.dT = rhs_m
    A = sum(p[i]*Dm[i] for i in range(n))[np.ix_(sel[m], sel[m+1])]
    x, *_ = np.linalg.lstsq(A, rhs[sel[m]], rcond=None)
    assert np.linalg.norm(A @ x-rhs[sel[m]]) < 1e-8*(1+np.linalg.norm(rhs[sel[m]]))
    r = np.zeros(M, complex); r[sel[m+1]] = x; return r
r0 = np.random.default_rng(11); hinv = {}
for i in range(n):
    for j in range(i, n): hinv[i, j] = hinv[j, i] = rp(r0, 2, 4, 0.15)+(one if i == j else 0)
b = [rp(r0, 0, 3, 0.3) for _ in range(n)]
def Lap(f):
    r = 0
    for i in range(n):
        fi = Dm[i] @ f; r = r+mul(b[i], fi)
        for j in range(n): r = r+mul(hinv[i, j], Dm[j] @ fi)
    return r
def packet(e, w, a, beta, H):
    q = math.sqrt(a*a+beta**2); p = a*e+1j*q*w
    m = a*a*e @ H @ e+q*q*w @ H @ w; U = H-m/(a*a+q*q)*np.eye(n)
    idx = [(i, j) for i in range(n) for j in range(i, n)]; A = []; y = []
    for vec, rhs in ((e, -(q/a)*U @ w), (w, (a/q)*U @ e)):
        for r in range(n):
            A.append([(vec[j] if i == r else 0)+(vec[i] if (j == r and i != j) else 0) for i, j in idx]); y.append(rhs[r])
    x, *_ = np.linalg.lstsq(np.array(A), np.array(y), rcond=None); D = np.zeros((n, n))
    for c, (i, j) in enumerate(idx): D[i, j] = D[j, i] = x[c]
    Q = U+1j*D; assert np.linalg.norm(Q @ p) < 1e-9
    S = sum(p[i]*xs[i] for i in range(n))+quad(Q)
    for m_ in range(2, L):
        g = [Dm[i] @ S for i in range(n)]
        E = beta**2*one+sum(mul(hinv[i, j], mul(g[i], g[j])) for i in range(n) for j in range(n))
        S = S+transport(2*p, -E, m_)
    g = [Dm[i] @ S for i in range(n)]; LS = Lap(S)
    cf = [sum(2*mul(hinv[i, j], g[i]) for i in range(n)) for j in range(n)]
    Tr = lambda f: mul(LS, f)+sum(mul(cf[j], Dm[j] @ f) for j in range(n))
    Vs = []
    for i in range(J1+1):
        V = one.copy() if i == 0 else 0*one; src = Lap(Vs[-1]) if i else 0*one
        for m_ in range(L): V = V+transport(2*p, -(Tr(V)+src), m_)
        Vs.append(V)
    return p, Q, S, Vs
def residual(S, V, beta, K, X):       # e^{-KS}(Op+K^2 beta^2)(e^{KS}V), no truncation (the coefficients are polynomials)
    Sg = [Dm[i] @ S for i in range(n)]; Vg = [Dm[i] @ V for i in range(n)]
    s1 = [ev(q, X) for q in Sg]; v1 = [ev(q, X) for q in Vg]; v0 = ev(V, X); out = K**2*beta**2*v0
    for i in range(n):
        out = out+ev(b[i], X)*(K*s1[i]*v0+v1[i])
        for j in range(n):
            out = out+ev(hinv[i, j], X)*(K**2*s1[i]*s1[j]*v0+2*K*s1[i]*v1[j]+K*ev(Dm[j] @ Sg[i], X)*v0+ev(Dm[j] @ Vg[i], X))
    return out
# pairs (K, mu): slopes in K for mu = 1, then scaling in mu for K = 10^6 (rounding: K^2*1e-15 << residual); radius min(12/sqrt(K mu), 0.05 mu)
PAIRS = [(1e5, 1.0), (10**5.5, 1.0), (1e6, 1.0), (1e6, 0.7), (1e6, 0.4)]
print('L=%d J1=%d' % (L, J1), flush=True); last = None
for K, mu in PAIRS:
    rng = np.random.default_rng(5)
    O, _ = np.linalg.qr(rng.normal(size=(n, n))); e, v, e3 = O.T
    beta = rng.uniform(0, 2); H = rng.normal(size=(n, n)); H = (H+H.T)/2; H /= np.linalg.norm(H, 2)
    H = H+(mu-(e @ H @ e+(1+beta**2)*v @ H @ v))/(2+beta**2)*np.eye(n)
    psi = sum(e[i]*xs[i] for i in range(n))+quad(H)+rp(rng, 3, 5, 0.3)
    dK = math.sqrt(mu/K); eta = 0.05*mu
    worst = sup = mQ = 0; gap = 1e9; rows = []
    for (w, a) in ((v, 1.0), ((v+eta*e3)/math.sqrt(1+eta**2), 1.0), (v, 1+dK)):
        p, Q, S, Vs = packet(e, w, a, beta, H)
        mQ = max(mQ, np.linalg.norm(Q, 2)); gap = min(gap, np.linalg.eigvalsh(H-Q.real)[0]/mu)
        V = sum(q*K**(-i) for i, q in enumerate(Vs))
        X = rng.normal(size=(1500, n)); X /= np.linalg.norm(X, axis=1)[:, None]
        X = X*(rng.uniform(0, 1, 1500)*min(12/math.sqrt(K*mu), 0.05*mu))[:, None]
        damp = np.exp(K*(ev(S, X)-ev(psi, X)).real)
        sup = max(sup, damp.max()); worst = max(worst, (np.abs(residual(S, V, beta, K, X))*damp).max())
        jet = np.concatenate([[1], p]); rows += [jet.real, jet.imag]
    smin = np.linalg.svd(np.array(rows))[1][-1]
    print('  K=%.1e mu=%.2f |Q|<=%.2f gap/mu=%.3f sup|e^{K(S-psi)}|=%.2f residual=%.2e  residual/(K^2(K mu)^{-L/2}+K^{-J1})=%.2e  smin/(mu/K)^.5=%.3f'
          % (K, mu, mQ, gap, sup, worst, worst/(K**2*(K*mu)**(-L/2)+K**(-J1)), smin/dK), flush=True)
