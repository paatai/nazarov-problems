# Curated by Paata Ivanisvili
# N213, target heat-smoothing-11: independent check by the integrator (no proof uses it).
# (1) the cycle of the blind reader: pi(x) = b^|x|, odd functions, Nf(x) = (1+b)f(x)-b f(x+1)-f(x-1), levels 1+b-2 sqrt(b) cos(j pi/(M+1)), quotient of the test function; (2) smallest E f_p N f/(d E|f|^p) over a band of levels, p = 8;
# (3) Lemmas A and B (exponential sums with L terms); (4) the bound c(L) >= (p-1)cos(pi/p)/(9p^2) L^{-(1-2/p)} on the cycles; (5) positive functions on random chains; (6) arbitrary speeds on the cube: E phi(G) N G = Sum a_i E phi(f) E_i f for G(y) = f(x(y)), x_i = product of a_i signs.
import numpy as np, itertools
from scipy.optimize import minimize
rng = np.random.default_rng(7)
def cycle(b, M):
    x = np.concatenate([np.arange(1, M + 1), -np.arange(1, M + 1)]); n = 2 * M; w = np.zeros((n, n)); pi = b**np.abs(x).astype(float); ix = {v: i for i, v in enumerate(x)}
    def edge(u, v, c): w[ix[u], ix[v]] = w[ix[v], ix[u]] = c
    for k in range(1, M): edge(k, k + 1, b**(k + 1)); edge(-k, -k - 1, b**(k + 1))
    edge(1, -1, b / 2); edge(M, -M, b**(M + 1) / 2); return x, pi, (np.diag(w.sum(1)) - w) / pi[:, None]
e = q = 0.
for b, M in ((1.3, 9), (2., 12), (5., 7)):
    x, pi, N = cycle(b, M); s = np.sign(x); a = np.abs(x)
    for j in range(1, M + 1):
        th = j * np.pi / (M + 1); f = s * b**(-a / 2.) * np.sin(a * th); e = max(e, abs(N @ f - (1 + b - 2 * b**.5 * np.cos(th)) * f).max() / abs(f).max())
    m = M - 2; g = s * (a <= m); q = max(q, abs((pi * g * (N @ g)).sum() / (pi * abs(g)).sum() - (b - 1) * (b**m + 1) / (b**m - 1)))
print("(1) eigenvalue equation, largest error:", f"{e:.1e}", "  quotient of the test function, error:", f"{q:.1e}")
def least(b, M, p, lo, hi, starts=6):                     # minimum over odd f with levels in [lo, hi]; variable F(x) = b^{x/p} f(x)
    X = np.arange(1, M + 1); th = np.arange(1, M + 1) * np.pi / (M + 1); lam = 1 + b - 2 * b**.5 * np.cos(th); J = np.where((lam >= lo) & (lam <= hi))[0]
    A = b**(X / p - X / 2)[:, None] * np.sin(np.outer(X, th[J])); Q, R = np.linalg.qr(A); B = Q; LB = (A * lam[J]) @ np.linalg.pinv(R)
    def fun(c): F = B @ c; F = F / abs(F).max(); G = LB @ c / abs(B @ c).max(); return (abs(F)**(p - 2) * F * G).sum() / (abs(F)**p).sum()
    return min(minimize(fun, rng.normal(size=J.size), method="BFGS", options=dict(maxiter=400)).fun for _ in range(starts)) / lam[J].min(), J.size
print("(2) p = 8, b = 4, levels >= 1.7: ", [f"M={M}: {least(4., M, 8., 1.7, 99)[0]:.3f}" for M in (6, 10, 16)], "  band [1.7, 3.4]:", [f"M={M}: {least(4., M, 8., 1.7, 3.4)[0]:.3f}" for M in (6, 10, 16)], "(all falling with M)")
wa = wb = 0.
for _ in range(3000):
    L = int(rng.integers(1, 8)); lam = 1 + rng.exponential(size=L) * rng.choice([.1, 1, 5]); c = rng.normal(size=L) * 10.**rng.integers(0, 3, size=L); r = rng.exponential() * 3 * L; t = np.linspace(0, r, 1500); im = rng.normal(size=L) * 3
    u = lambda s: abs((c * np.exp(-np.multiply.outer(s, lam + 1j * im))).sum(-1)); wa = max(wa, u(np.array([r]))[0] / (8.**L * np.exp(-lam.min() * r / 2) * u(t).max()))
    p = rng.choice([3., 4., 8.]); psi = np.pi / p; z = np.linspace(0, 40, 3000); S = max(abs((c * np.exp(-np.multiply.outer(z * np.exp(1j * a), lam))).sum(-1)).max() for a in (psi, -psi)); T = 9 * L**(1 - 2 / p) / (lam.min() * np.cos(psi)); wb = max(wb, abs((c * np.exp(-lam * T)).sum()) / S)
print("(3) Lemma A, largest quotient of the two sides:", f"{wa:.1e}", "(<= 1)   Lemma B, largest |U(T)|/sup:", f"{wb:.1e}", "(<= 1/2)")
print("(4) quotient / bound, p = 4:", [f"L={least(b, M, 4., 1.2, 99)[1]}: {least(b, M, 4., 1.2, 99)[0] / (3 * np.cos(np.pi / 4) / 144 * least(b, M, 4., 1.2, 99)[1]**-.5):.0f}" for b, M in ((3., 6), (3., 12), (6., 12))], "(>= 1)")
w5 = 9.
for _ in range(3000):
    n = int(rng.integers(2, 7)); pi = np.exp(rng.normal(size=n)); w = np.exp(2 * rng.normal(size=(n, n))) * (rng.random((n, n)) < .7); w = w + w.T; np.fill_diagonal(w, 0); N = (np.diag(w.sum(1)) - w) / pi[:, None]; D = pi**.5; ev, U = np.linalg.eigh(D[:, None] * N / D[None]); F = np.exp(2 * rng.normal(size=n)); p = 1.05 + rng.exponential() * 4; t = rng.exponential() / max(ev[-1], 1e-9) * 3
    P = (U * np.exp(-t * ev)) @ (U.T @ (D * F)) / D; I = (pi * F**(p - 1) * (N @ F)).sum() / (pi * F**p).sum(); w5 = min(w5, np.log((pi * P**p).sum() / (pi * F**p).sum()) / p + t * p * p / (4 * (p - 1)) * I)
print("(5) positive functions: smallest log(|P_tF|/|F|)+t p^2/(4(p-1)) I_p:", f"{w5:.1e}", "(>= 0)")
e6 = 0.
for a in ((1, 2, 3), (2, 2, 1), (3, 1, 2)):
    m = sum(a); Y = np.array(list(itertools.product([1, -1], repeat=m))); cu = np.cumsum((0,) + a); V = np.stack([Y[:, cu[i]:cu[i + 1]].prod(1) for i in range(3)], 1); co = rng.normal(size=8); key = lambda v: ((v[:, 0] < 0) * 4 + (v[:, 1] < 0) * 2 + (v[:, 2] < 0)); f = lambda v: co[key(v)]; ph = lambda u: abs(u)**2.5 * np.sign(u)
    G = f(V); NG = sum((G - f(np.where(np.array([cu[i] <= k < cu[i + 1] for i in range(3)]), -V, V))) / 2 for k in range(m)); X = np.array(list(itertools.product([1, -1], repeat=3))); r = sum(a[i] * (ph(f(X)) * (f(X) - f(X * np.where(np.arange(3) == i, -1, 1))) / 2).mean() for i in range(3)); e6 = max(e6, abs((ph(G) * NG).mean() - r))
print("(6) arbitrary speeds, largest error of the identity:", f"{e6:.1e}")
