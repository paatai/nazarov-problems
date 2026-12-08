"""Sanity checks for constructor_A.md (evidence only, not proof).

(1) p_r(e) p_r(e') = p_{r/2}((e+e')/2) p_{2r}(e-e')            (Lemma 1(ii))
(2) bridge/shear identity prod p(dz)/p_t(y) = prod p(dz~)/p_t(0)  (Lemma 2(a))
(3) d=3, R = phi*phi with phi = 1_{B(0,1/2)}: exact first-order-in-beta^2 drift term
      D1(a) = int R(z) [g(z) - G^(a)(z)] dz,   G^(a)(z) = e^{(z.a-|z||a|)/2}/(4 pi |z|),
    expected D1(a) ~ |a| ||R||_1/(8 pi) as a -> 0 (heuristic rate |a|^{d-2}).
(4) Monte Carlo (common random numbers) of E[e^{b I_0}] - E[e^{b I_a}],
    I_a = int_0^T R(X_r + r a) dr, X = BM with covariance 2I in d=3.
"""
import numpy as np
from scipy import integrate

rng = np.random.default_rng(12345)
d = 3


def p(r, z):
    z = np.atleast_2d(z)
    return (2 * np.pi * r) ** (-d / 2) * np.exp(-np.sum(z * z, axis=-1) / (2 * r))


def logp(r, z):
    z = np.asarray(z, dtype=float)
    return -d / 2 * np.log(2 * np.pi * r) - np.sum(z * z) / (2 * r)


# (1)
err1 = 0.0
for _ in range(1000):
    r = rng.uniform(0.1, 5)
    e, e2 = rng.normal(size=(2, d)) * 2
    lhs = p(r, e) * p(r, e2)
    rhs = p(r / 2, (e + e2) / 2) * p(2 * r, e - e2)
    err1 = max(err1, float(abs(lhs - rhs)[0] / rhs[0]))
print("(1) max rel. error:", err1)

# (2)
err2 = 0.0
for _ in range(300):
    n = rng.integers(1, 6)
    t = rng.uniform(1, 10)
    r = np.sort(rng.uniform(0, t, n))
    y = rng.normal(size=d) * 3
    v = y / t
    zt = rng.normal(size=(n, d))
    z = zt + r[:, None] * v
    rr = np.concatenate([[0], r, [t]])
    Z = np.vstack([np.zeros(d), z, y])
    ZT = np.vstack([np.zeros(d), zt, np.zeros(d)])
    lhs = sum(logp(rr[j + 1] - rr[j], Z[j + 1] - Z[j]) for j in range(n + 1)) - logp(t, y)
    rhs = sum(logp(rr[j + 1] - rr[j], ZT[j + 1] - ZT[j]) for j in range(n + 1)) - logp(t, np.zeros(d))
    err2 = max(err2, abs(lhs - rhs) / max(1.0, abs(rhs)))
print("(2) max error of log-ratio:", err2)


# (3)
def R_rad(s):
    s = np.asarray(s, dtype=float)
    return np.where(s < 1, np.pi / 12 * (2 + s) * (1 - s) ** 2, 0.0)


normR1 = integrate.quad(lambda s: 4 * np.pi * s * s * R_rad(s), 0, 1)[0]
print("(3) ||R||_1 =", normR1, " (expected (vol B_1/2)^2 =", (4 / 3 * np.pi / 8) ** 2, ")")


def D1(a):
    f = lambda s: s * R_rad(s) * (1 - (1 - np.exp(-s * a)) / (s * a))
    return integrate.quad(f, 0, 1, limit=200)[0]


for a in [0.4, 0.2, 0.1, 0.05, 0.025, 0.0125]:
    val = D1(a)
    print(f"    a={a:7.4f}  D1(a)={val:.6e}  D1/a={val / a:.6e}  (limit ||R||_1/(8pi)={normR1 / (8 * np.pi):.6e})")

# (4)
def R_vec(x):
    s = np.sqrt(np.sum(x * x, axis=-1))
    return R_rad(s)


npaths, T, dt = 4000, 200.0, 0.01
nsteps = int(T / dt)
b = 2.0  # beta^2; Khasminskii: K <= R(0) rho^2/(2(d-2)) with R(0)=pi/6, rho=1 -> K <= 0.262; b*K <= 0.52 < 1
avals = np.array([0.0, 0.1, 0.2, 0.4, 0.8])
X = np.zeros((npaths, d))
I = np.zeros((len(avals), npaths))
for k in range(nsteps):
    X += rng.normal(size=(npaths, d)) * np.sqrt(2 * dt)
    tk = (k + 1) * dt
    for ia, a in enumerate(avals):
        shift = np.array([a * tk, 0.0, 0.0])
        I[ia] += R_vec(X + shift) * dt
F = np.exp(b * I)
base = F[0]
print(f"(4) MC: npaths={npaths}, T={T}, dt={dt}, beta^2={b}; E e^(b I_0) = {base.mean():.4f}")
for ia in range(1, len(avals)):
    diff = base - F[ia]
    m, se = diff.mean(), diff.std(ddof=1) / np.sqrt(npaths)
    print(f"    a={avals[ia]:.2f}: E[e^(bI_0)-e^(bI_a)] = {m:.5f} +- {se:.5f};  ratio to a: {m / avals[ia]:.4f}")

# (5) explicit constants of constructor_A.md section 8 for d=3, phi=1_{B(0,1/2)} (rho=1), beta^2=1, Khasminskii case
from math import gamma, sqrt, pi, exp

rho, R0 = 1.0, pi / 6
K = integrate.quad(lambda s: s * R_rad(s), 0, 1)[0]  # = int g R (sup attained at 0, R radially decreasing)
beta2 = 1.0
M, rr = 1.0, beta2 * K
mm = M / (1 - rr)
c1 = 2 * normR1 * (4 * pi) ** (-d / 2) / (d - 2)
c2 = d * 2 ** (d / 2 + 1)
ks = np.arange(1, 4000)
CA = beta2 * c1 * M**2 * np.sum(ks ** (d / 2) * rr ** (ks - 1))
CG = 2 * beta2 * c1 * M**3 * np.sum((ks + 1) ** (d / 2 + 1) * ks ** (d / 2) * rr ** (ks - 1))
CE = mm**2 * (2 * c2**2 + 64 * d * (d + 2) + 16 * rho**4)
CF = sqrt(CG + CE) + 2 * sqrt(mm * CA)
p0 = (1 + rr) / (2 * rr)
p0c = (1 + rr) / (1 - rr)
mu = lambda q: 2 ** (q / 2) * gamma((q + 1) / 2) / sqrt(pi)
cm = (mu(2 * p0c) ** (1 / (2 * p0c)) + 0.5) * (1 + exp((2 * p0c - 1) / 2))
CD = 2 * sqrt(CA) + 2**0.25 * sqrt((2 * M / (1 - rr)) ** (1 / p0) * cm)
print(f"(5) d=3, rho=1, R(0)={R0:.4f}, ||R||_1={normR1:.4f}, K={K:.4f} (bound R(0)rho^2/2={R0 / 2:.4f}), beta^2={beta2}")
print(f"    t0={4 ** ((d + 2) / (d - 2)):.0f}, varrho={rr:.4f}, m={mm:.4f}, c1={c1:.4e}, c2={c2:.3f}")
print(f"    C_A={CA:.4e}, C_G={CG:.4e}, C_E={CE:.4e}, C_F={CF:.4e}, p0={p0:.3f}, p0'={p0c:.3f}, c_p0'={cm:.3f}, C_D={CD:.4e}")
