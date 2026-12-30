# Curated by Paata Ivanisvili
# N213, text P2 (constructor_P2.md): independent check by the integrator (no proof uses it).
# (1) Theorem 7: F(y) has the norms of f, -Laplace F belongs to Nf, frequencies |xi|^2 = |S|; (2) Theorem 9: the identity behind it for random a, beta, gamma with the symmetries (0), matrix valued f, n = 3, and the splitting of the kernel M;
# (3) Theorem 8: the splitting of the kernel G for random frequencies; (4) Lemma 11, symbolic; (5) Proposition 6: M_f(T) > log|f|_p - dT for f = part of cos(xi x) of level >= d in Gauss space (p = 4, d = 40).
import numpy as np, itertools, sympy as sp
rng = np.random.default_rng(8)
def kron(L): 
    M = np.eye(1)
    for A in L: M = np.kron(M, A)
    return M
n = 3; c = {S: rng.normal() + 1j * rng.normal() for S in itertools.product((0, 1), repeat=n)}; Xy = lambda y: np.array([[0, np.exp(1j * y)], [np.exp(-1j * y), 0]])
Fy = lambda y, w=lambda S: 1.: sum(w(S) * c[S] * kron([Xy(y[j]) if S[j] else np.eye(2) for j in range(n)]) for S in c); y = rng.random(n) * 6
val = np.array([sum(c[S] * np.prod([x[j] for j in range(n) if S[j]]) for S in c) for x in itertools.product((1, -1), repeat=n)]); sv = np.linalg.svd(Fy(y), compute_uv=False)
e = 1e-3; lap = sum((Fy(y + e * np.eye(n)[j]) - 2 * Fy(y) + Fy(y - e * np.eye(n)[j])) / e**2 for j in range(n)); print("(1) norms:", f"{abs(np.sort(sv) - np.sort(abs(val))).max():.1e}", " -Laplace F - F_(Nf):", f"{abs(-lap - Fy(y, lambda S: sum(S))).max():.1e}")
def sym(seed):                                             # random function of (s1,..,s4) with the two invariances of (0)
    r = {}
    def f(s):
        key = min([s, (s[3], s[2], s[1], s[0]), (s[1], s[0], s[3], s[2]), (s[2], s[3], s[0], s[1])]); return r.setdefault(key, np.random.default_rng(abs(hash((seed, key))) % 2**32).normal())
    return f
sh = lambda s: (s[1], s[2], s[3], s[0]); A0, B, G0 = sym(1), sym(2), sym(3); cc = .37
a = lambda s: (sum(s) - 2 * cc) / 2 + (A0(s) - A0(sh(s))) / 2; ga = lambda s: (G0(s) - G0(sh(s))) / 2
Sets = list(range(2**n)); pc = lambda S: bin(S).count('1'); L = 2; fh = {S: rng.normal(size=(L, L)) + 1j * rng.normal(size=(L, L)) for S in Sets}; W = lambda S, x: (-1) ** pc(S & x); fx = [sum(fh[S] * W(S, x) for S in Sets) for x in Sets]; tr4 = lambda M: np.trace(M.conj().T @ M @ M.conj().T @ M).real / L
E4 = np.mean([tr4(M) for M in fx]); Ej = sum(np.mean([tr4((fx[x] + fx[x ^ (1 << j)]) / 2) for x in Sets]) for j in range(n)); tot = 0.; split = 0.
for S1, S4, T in itertools.product(Sets, Sets, Sets):
    S2, S3 = S1 ^ T, S4 ^ T; s = tuple(map(pc, (S1, S2, S3, S4))); k = pc(S1 & S2 & S3 & S4); tt = pc(T); M = a(s) + B(sh(s)) * tt - B(s) * pc(S2 ^ S3) + (ga(s) - 1) * k; tot += M * (np.trace(fh[S1].conj().T @ fh[S2] @ fh[S3].conj().T @ fh[S4]) / L).real / 2 + M * (np.trace(fh[S1] @ fh[S2].conj().T @ fh[S3] @ fh[S4].conj().T) / L).real / 2
    dp, dq = (s[0] - s[1]) / 2, (s[3] - s[2]) / 2; ch = lambda S, i: 1 if (S >> i) & 1 else -1; Ti = [i for i in range(n) if (T >> i) & 1]
    K = a(s) + (B(sh(s)) + B(s) / 2) * tt - B(s) * sum(s) / 2 + (2 * B(s) * dp * dq / tt if tt else 0) + .5 * B(s) * sum((ch(S1, i) - 2 * dp / tt) * (ch(S4, i) - 2 * dq / tt) for i in Ti) + (2 * B(s) + ga(s) - 1) * pc(S1 & S4 & ~T); split = max(split, abs(K - M))
print("(2) Theorem 9: n E|f|^4 - sum E|E_j f|^4 - c E|f|^4 minus the mean of the two sums over M (for f and with shifted factors):", f"{abs((n - cc) * E4 - Ej - tot):.1e}", " splitting of M:", f"{split:.1e}")
w = 0.
for _ in range(2000):
    N = 3; x1, x4, eta = rng.normal(size=(3, N)); x2, x3 = x1 - eta, x4 - eta; s = [v @ v for v in (x1, x2, x3, x4)]; u = eta @ eta; v = (x2 - x3) @ (x2 - x3); S = sum(s); dp, dq = (s[0] - s[1]) / 2, (s[3] - s[2]) / 2; al, be, bp = rng.normal(size=3); z, zt = x1 - eta / 2, x4 - eta / 2; per = z @ zt - (z @ eta) * (zt @ eta) / u
    w = max(w, abs(al + bp * u - be * v - (al + (bp + be / 2) * u - be * S / 2 + 2 * be * dp * dq / u) - 2 * be * per), dp**2 - u * ((s[0] + s[1]) / 2 - u / 4) - 1e-12)
print("(3) Theorem 8, splitting of G and membership of the pairs in P_u, largest error:", f"{w:.1e}")
s1, s2, r1, r2, ep, u, th = sp.symbols('s1 s2 r1 r2 epsilon u theta', positive=True); si, de, ta = s1 + s2, (s1 - s2) / 2, (s1 - s2) / (s1 + s2); sq, dd, tq = r1 + r2, (r1 - r2) / 2, (r1 - r2) / (r1 + r2); E = ep * ta * tq / (1 - th * ta * tq)
print("(4) Lemma 11, difference of the two sides:", sp.simplify(u * E / 2 + 2 * E * de * dd / u - E * (si + sq) / 2 + 2 * ep * de * dd / u - (E * (si - u) * (sq - u) / (2 * u) + ep * (1 - th) / (2 * u) * si * sq * ta**2 * tq**2 / (1 - th * ta * tq))))
from mpmath import mp, mpf, exp, log, cos, cosh, sqrt, pi, factorial, linspace
mp.dps = 40; p, d, T, xi, beta = mpf(4), 40, mpf('0.8'), mpf(11), mpf(4); al = 1 - 2 / p; h = mpf(1) / 40; X = [h * j for j in range(-520, 521)]; g = [h * exp(-x * x / 2) / sqrt(2 * pi) for x in X]
def low(x):                                                # part of cos(xi x) of level < d: sum over even k of (-1)^{k/2} e^{-xi^2/2} xi^k H_k(x)/k!
    s = mpf(0); H0, H1 = mpf(1), x
    for k in range(d):
        Hk = H0 if k == 0 else H1
        if k % 2 == 0: s += (-1)**(k // 2) * exp(-xi**2 / 2) * xi**k * Hk / factorial(k)
        if k >= 1: H0, H1 = H1, x * H1 - k * H0
    return s
f = [cos(xi * x) - low(x) for x in X]; nf = sum(w * abs(v)**p for w, v in zip(g, f))**(1 / p); b = exp(-T) * beta; nu = sqrt((1 + exp(2 * beta**2)) / 2); cp = exp((beta**2 - b**2) / 2) / nu; val = abs(sum(w * v * (cp * cosh(b * x))**al for w, v, x in zip(g, f, X)))
print("(5) Proposition 6, p = 4, d = 40, T = 0.8: lower bound for M_f(T) - log|f|_p =", round(float(log(val / nf)), 3), " against -dT =", float(-d * T))
