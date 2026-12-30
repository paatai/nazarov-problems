# Curated by Paata Ivanisvili
# Hostile audit A: symbolic / numerical checks for Part B (domains of revolution) and Part C (frequency identities, exponents).
import sympy as sp
import numpy as np

print("B: explicit positive solution and the equation for F")
r, z, d, c = sp.symbols('rho z d c', positive=True)
a = (-(d - 3) + sp.sqrt((d - 3) ** 2 + 4 * c)) / 2
print("  rho^a solves the equation:", sp.simplify((sp.diff(r ** a, r, 2) + (d - 2) / r * sp.diff(r ** a, r) - c / r ** 2 * r ** a) / r ** a) == 0)
g = sp.Function('g')(r, z); lam = sp.Function('lam')(r, z)
dz = lambda f: (sp.diff(f, r) - sp.I * sp.diff(f, z)) / 2
dzb = lambda f: (sp.diff(f, r) + sp.I * sp.diff(f, z)) / 2
F = lam * dz(g); Fbar = lam * dzb(g)
eq = sp.diff(lam ** 2 * sp.diff(g, r), r) + sp.diff(lam ** 2 * sp.diff(g, z), z)
expr = sp.expand(dzb(F) + dz(lam) / lam * Fbar)
print("  d_zetabar F + (lam_zeta/lam) conj(F) = div(lam^2 grad g)/(4 lam):", sp.simplify(expr - eq / (4 * lam)) == 0)
f = sp.Function('f')(r, z); ph = r ** a; G = f / ph
lhs = sp.diff(r ** (d - 2) * ph ** 2 * sp.diff(G, r), r) + sp.diff(r ** (d - 2) * ph ** 2 * sp.diff(G, z), z)
rhs = ph * r ** (d - 2) * (sp.diff(f, r, 2) + sp.diff(f, z, 2) + (d - 2) / r * sp.diff(f, r) - c / r ** 2 * f)
print("  div(rho^(d-2) phi^2 grad(f/phi)) = phi rho^(d-2) L f:", sp.simplify(lhs - rhs) == 0)
# the variant (|x'|,|x''|): phi = rho^a r2^b
s, d1, d2, c1, c2 = sp.symbols('s d1 d2 c1 c2', positive=True)
a1 = (-(d1 - 2) + sp.sqrt((d1 - 2) ** 2 + 4 * c1)) / 2; b1 = (-(d2 - 2) + sp.sqrt((d2 - 2) ** 2 + 4 * c2)) / 2; P = r ** a1 * s ** b1
L2 = sp.diff(P, r, 2) + (d1 - 1) / r * sp.diff(P, r) - c1 / r ** 2 * P + sp.diff(P, s, 2) + (d2 - 1) / s * sp.diff(P, s) - c2 / s ** 2 * P
print("  variant (|x'|,|x''|): rho^a r^b is a positive solution:", sp.simplify(L2 / P) == 0)

print("C: Euclidean identities on w = sum a_k r^k Y_k (n = 3 and general n)")
rng = np.random.default_rng(1)
for n in (3, 5):
    k = np.arange(1, 60); A2 = 10. ** rng.uniform(-3, 0, 59)
    def fr(R):
        w = A2 * R ** (2. * k); m = (k * w).sum() / w.sum(); return m / R, ((k - m) ** 2 * w).sum() / w.sum() / R ** 2, R ** (n - 1) * w.sum()
    R = 1.3; h = 1e-5; N0, V0, I0 = fr(R); Np = (fr(R + h)[0] - fr(R - h)[0]) / (2 * h); Ip = (fr(R + h)[2] - fr(R - h)[2]) / (2 * h) / I0
    print(f"  n = {n}: N' - (2V - N/r) = {Np - (2 * V0 - N0 / R):.2e};  I'/I - (2N + (n-1)/r) = {Ip - (2 * N0 + (n - 1) / R):.2e}")
print("C: inequality (1): int V dmu + int (N - L psi')^2 dmu against (L/2) int psi'' dmu + lower order terms, weight psi = al(rho-R)+(M/2)(rho-R)^2")
for trial in range(4):
    L = 4000; k = np.arange(1, 9000); Rr = 0.3; M = 4 / Rr; al = rng.uniform(1.4, 1.6)
    # a random spectrum such that the logarithmic derivative of I^(1/2) near rho = Rr is about al*L (k ~ al*L*Rr), broad
    c0 = al * L * Rr; la = -k * np.log(Rr) - ((k - c0) / (rng.uniform(.05, .3) * c0)) ** 2 * rng.uniform(0, 200) + rng.normal(size=len(k)) * rng.uniform(0, 5)
    rho = np.linspace(.5 * Rr, 1.5 * Rr, 40001); psi = al * (rho - Rr) + M / 2 * (rho - Rr) ** 2; dpsi = al + M * (rho - Rr)
    lw = 2 * (la[None, :] + k[None, :] * np.log(rho[::20, None])); mx = lw.max(1, keepdims=True); W = np.exp(lw - mx); S = W.sum(1); m = (W * k).sum(1) / S; v = (W * k ** 2).sum(1) / S - m ** 2
    rr = rho[::20]; NN = m / rr; VV = v / rr ** 2; lJ = -2 * L * psi[::20] + mx[:, 0] + np.log(S) + 2 * np.log(rr); J = np.exp(lJ - lJ.max()); mu = J / J.sum()
    lhs = (mu * VV).sum() + (mu * (NN - L * dpsi[::20]) ** 2).sum(); dens = mu.max() / (rr[1] - rr[0])
    print(f"  max at (rho-R)/R = {(rr[J.argmax()] - Rr) / Rr:+.3f}, ends {J[0]:.1e} {J[-1]:.1e};  left side {lhs:.4g}, M*L = {M * L:.4g}, quotient {lhs / (M * L):.3f};  density of mu / sqrt(ML) = {dens / np.sqrt(M * L):.3f}")

print("C: exponents (exact rational arithmetic)")
from fractions import Fraction as Q
for n in (2, 3, 4, 5, 10):
    d = n - 1; p = Q(2 * n, n - 2) if n > 2 else None; sig = Q(n - 2, 2 * n)
    if n > 2:
        assert p == Q(2 * (d + 1), d - 1) and sig == Q(d - 1, 2 * (d + 1)) == d * (Q(1, 2) - 1 / p) - Q(1, 2)
        th = (Q(1, 2) - 1 / p) / (1 - 1 / p); assert (1 - th) / th == Q(n, 2)
    e1 = (sig + Q(1, 4)) * Q(n, 2); assert e1 == Q(3 * n - 4, 8)
    vol = 2 * e1 + Q(1, 2); Pexp = -n + vol; assert vol == Q(3 * n - 2, 4) and Pexp == -Q(n + 2, 4) and -vol - Pexp == -Q(n - 2, 2)
    print(f"  n = {n}: first bound N^-{2 * e1} = lambda^-{e1}, second bound N^-{vol + Pexp} = lambda^-{(vol + Pexp) / 2}, Mangoubi lambda^-{Q(n - 1, 2)}")

print("C: curved test (hyperbolic metric, n = 3, separation of variables): Lambda_k = R_k'/R_k against A_k = sqrt(k(k+1))/sinh r, and N' against 2V - N/r")
# log-derivative by the Riccati equation  Lam' = -Lam^2 - 2 coth(r) Lam + k(k+1)/sinh(r)^2, Lam ~ k/r at 0; integrated in x = log r for mu = r*Lam
from scipy.integrate import solve_ivp
ks = np.array([1, 5, 20, 80, 320, 1280], float)
def rhs(x, m):
    r = np.exp(x); return m - m * m - 2 * r / np.tanh(r) * m + ks * (ks + 1) * (r / np.sinh(r)) ** 2
for eps in (1.0, 0.25):                                     # radius of the sphere; eps -> 0 is the almost Euclidean case
    s = solve_ivp(rhs, (np.log(1e-3), np.log(eps * 1.001)), ks.copy(), method='LSODA', rtol=1e-10, atol=1e-10, dense_output=True)
    lam = lambda r: s.sol(np.log(r)) / r
    print(f"  r = {eps}: (Lambda_k - A_k)*r for k = 1,...,1280:", np.round((lam(eps) - np.sqrt(ks * (ks + 1)) / np.sinh(eps)) * eps, 4))
    w0 = np.array([.3, .5, .1, .6, .2, .4]); h = 1e-6 * eps   # weights a_k^2 R_k^2, normalised at r = eps; small step because of the exponents 2 Lambda_k
    def NV(r):
        L = lam(eps); w = w0 * np.exp(2 * L * (r - eps)); q = lam(r); m = (w * q).sum() / w.sum(); return m, (w * (q - m) ** 2).sum() / w.sum()
    N0, V0 = NV(eps); Np = (NV(eps + h)[0] - NV(eps - h)[0]) / (2 * h)
    print(f"       N = {N0:.3f}, V = {V0:.3f}, (N' - 2V + N/r)/(r N) = {(Np - 2 * V0 + N0 / eps) / (eps * N0):.4f}  (expected about (1/r - coth r)/r = {(1 / eps - 1 / np.tanh(eps)) / eps:.4f}, bounded)")
