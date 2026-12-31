# Curated by Paata Ivanisvili
# N213, text LARGEP: independent check by the integrator (no proof uses it). R = |f|^{p/2-1} f, A+- = max(+-f,0)^{(p-1)/2}, P_s = exp(-sN), T_d = no Walsh terms of degree < d.
# (1) Lemma 3 in the form of the blind reader; (2) |H(z)| <= E|f|^p in the sector |arg z| <= arccos(1/p); (3) smallest p Q(f)/d^{1-1/p} found, Q = E|f|^{p-2} f Nf / E|f|^p (claim: >= 2/17); (4) smallest 24 p Q(f)/d for p >= log d (claim: >= 1);
# (5) the same for functions with values in R^2 (issue F3 of the hostile audit).
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(11)
def walsh(n):
    X = np.array([[1 - 2 * ((k >> i) & 1) for i in range(n)] for k in range(2**n)]); W = np.array([X[:, [i for i in range(n) if (S >> i) & 1]].prod(1) for S in range(2**n)], float); return W, np.array([bin(S).count('1') for S in range(2**n)])
C = {n: walsh(n) for n in range(1, 7)}
lo = 9.; up = 0.
for _ in range(20000):
    n = int(rng.integers(1, 7)); W, lev = C[n]; p = 2 + rng.exponential() * 6; f = rng.normal(size=2**n) * np.exp(rng.normal(size=2**n) * rng.choice([0, 1])); f /= (abs(f)**p).mean()**(1 / p)
    A = [np.maximum(e * f, 0)**((p - 1) / 2) for e in (1, -1)]; R = np.sign(f) * abs(f)**(p / 2); s = rng.exponential() * rng.choice([.1, 1]); w = np.exp(-s * lev); P = lambda g: ((W @ g / 2**n) * w) @ W
    lo = min(lo, (f * (P(A[0])**2 - P(A[1])**2)).mean() - (R * R).mean() + 3 * (R * (R - P(R))).mean())
    th = np.arccos(1 / p) * rng.choice([1, 1, rng.random()]); z = rng.exponential() * np.exp(1j * th); w = np.exp(-z * lev); up = max(up, abs((f * (P(A[0])**2 - P(A[1])**2)).mean()))
print("(1) smallest value of E f[(P A+)^2-(P A-)^2] - E R^2 + 3 E R(1-P)R:", f"{lo:.1e}", "(>= 0)   (2) largest |H(z)|/E|f|^p in the sector:", round(up, 6), "(<= 1)")
def Q(c, W, lev, p):                                     # c: coefficients, one row for each component
    f = c @ W; a = np.sqrt((f**2).sum(0)); m = a.max(); f = f / m; a = a / m; return (a**(p - 2) * (f * ((c / m * lev) @ W)).sum(0)).mean() / (a**p).mean()
def smallest(comp):
    b3 = b4 = 99.
    for n in range(1, 6):
        W, lev = C[n]
        for d in range(1, n + 1):
            idx = np.where(lev >= d)[0]
            for p in (2., 2.5, 4., 8., 30.):
                def q(z): c = np.zeros((comp, 2**n)); c[:, idx] = z.reshape(comp, -1); return Q(c, W, lev, p)
                v = min(minimize(q, rng.normal(size=comp * idx.size) * np.exp(rng.normal(size=comp * idx.size)), method="L-BFGS-B", options=dict(maxiter=300)).fun for _ in range(4))
                b3 = min(b3, p * v / d**(1 - 1 / p)); b4 = min(b4, 24 * p * v / d) if p >= np.log(d) else b4
    return round(float(b3), 4), round(float(b4), 3)
print("(3) smallest p Q/d^(1-1/p), real f, n <= 5:", (a := smallest(1))[0], "(claim: >= %.4f)" % (2 / 17), "  (4) smallest 24 p Q/d for p >= log d:", a[1], "(claim: >= 1)")
print("(5) the two numbers for values in R^2:", smallest(2))
