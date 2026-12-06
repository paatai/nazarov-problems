"""Numerical sanity checks (evidence only) for the clock + dyadic-shell example of constructor_A.md, Theorem 1.

A = diag(2^{-n}), n = 0..N (truncated), x(t) = a e^{-t} e_0 + Lam * sum_{n>=1} 2^{-n} Z(2^n (t-1) + 2) e_n,
g(t) = Lam * sum_{n>=1} 2^{-n} psi(2^n (t-1) + 2) e_n, psi = standard C_c^infty bump on (0,1).
Checks: (Ax)' + x = g (finite differences), chord ratio ||g(s)-g(t)|| / ||x(s)-x(t)|| <= gamma0,
lower bound ||x(1+-h) - x(1)|| >= c h sqrt(floor(log2 1/h)), growth of ||x'(t)|| near t = 1.
"""
import numpy as np
from scipy.integrate import quad

def psi(v):
    v = np.asarray(v, dtype=float)
    out = np.zeros_like(v)
    m = (v > 0) & (v < 1)
    out[m] = np.exp(-1.0 / (v[m] * (1.0 - v[m])))
    return out

def dpsi(v):
    v = np.asarray(v, dtype=float)
    out = np.zeros_like(v)
    m = (v > 0) & (v < 1)
    w = v[m]
    out[m] = np.exp(-1.0 / (w * (1.0 - w))) * (1.0 - 2.0 * w) / (w * (1.0 - w)) ** 2
    return out

J = quad(lambda v: np.exp(v) * float(psi(np.array([v]))[0]), 0, 1, epsabs=1e-14, epsrel=1e-13)[0]
vv = np.linspace(0, 1, 200001)
M0 = psi(vv).max()
m1 = np.abs(dpsi(vv)).max()

# table of Z on [0,1]: Z(tau) = e^{-tau} int_0^tau e^v psi(v) dv
tt = np.linspace(0, 1, 200001)
integrand = np.exp(tt) * psi(tt)
cum = np.concatenate([[0.0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(tt))])
Ztab = np.exp(-tt) * cum

def Z(tau):
    tau = np.asarray(tau, dtype=float)
    out = np.zeros_like(tau)
    m1_ = (tau > 0) & (tau < 1)
    out[m1_] = np.interp(tau[m1_], tt, Ztab)
    m2 = tau >= 1
    out[m2] = J * np.exp(-tau[m2])
    return out

def dZ(tau):
    return psi(tau) - Z(tau)

N = 40
n = np.arange(1, N + 1)
alpha = 2.0 ** (-n)
gamma0 = 0.25
a = 0.5
Lam = gamma0 * a / (np.e * m1)

def comps(t):
    """returns (x0, xs) with xs[n-1] = <x(t), e_n>"""
    tau = (t - 1.0) / alpha + 2.0
    return a * np.exp(-t), Lam * alpha * Z(tau)

def gcomps(t):
    tau = (t - 1.0) / alpha + 2.0
    return Lam * alpha * psi(tau)

def dxcomps(t):
    tau = (t - 1.0) / alpha + 2.0
    return -a * np.exp(-t), Lam * dZ(tau)

print(f"J = {J:.10f}, M0 = {M0:.6e}, m1 = {m1:.6e}, M0/m1 = {M0/m1:.4f} (<= 1/2 expected)")
print(f"Lambda = {Lam:.6e}, gamma0 = {gamma0}")

# 1) equation check by central differences at a few times
rng = np.random.default_rng(1)
maxres = 0.0
for t in list(rng.uniform(0.05, 2.0, 200)) + [0.3, 0.6, 0.9, 0.99, 1.01, 1.2]:
    hh = 1e-6 * min(1.0, abs(t - 1.0) + 1e-3)
    x0p, xsp = comps(t + hh)
    x0m, xsm = comps(t - hh)
    Adx = np.concatenate([[1.0 * (x0p - x0m)], alpha * (xsp - xsm)]) / (2 * hh)
    x0, xs = comps(t)
    res = Adx + np.concatenate([[x0], xs]) - np.concatenate([[0.0], gcomps(t)])
    maxres = max(maxres, np.linalg.norm(res) / (Lam + a))
print(f"max relative residual of (Ax)'+x-g over sample times: {maxres:.2e} (finite-difference + table error)")

# 2) chord ratio on random pairs, many concentrated near t=1 and near shell edges
def X(t):
    x0, xs = comps(t)
    return np.concatenate([[x0], xs])

def Gv(t):
    return np.concatenate([[0.0], gcomps(t)])

ratios = []
pts = np.concatenate([rng.uniform(0, 3, 3000), 1 - 2.0 ** (-rng.uniform(0, 30, 3000)), 1 + 2.0 ** (-rng.uniform(0, 30, 1000))])
for _ in range(20000):
    s, t = rng.choice(pts, 2, replace=False)
    dx = np.linalg.norm(X(s) - X(t))
    if dx == 0:
        continue
    ratios.append(np.linalg.norm(Gv(s) - Gv(t)) / dx)
# pairs with t = infinity (x = 0, g = 0)
for s in pts[:3000]:
    ratios.append(np.linalg.norm(Gv(s)) / np.linalg.norm(X(s)))
print(f"max chord ratio ||g(s)-g(t)||/||x(s)-x(t)|| over {len(ratios)} pairs: {max(ratios):.4e} (bound gamma0 = {gamma0})")

# 3) lower bound for ||x(1+-h)-x(1)||
c = (1 - np.exp(-1)) * np.exp(-2) * Lam * J
print(" h        ||x(1-h)-x(1)||/h   ||x(1+h)-x(1)||/h   c*sqrt(floor(log2 1/h))")
x0_1, xs_1 = comps(1.0)
for k in [1, 2, 4, 8, 12, 16, 20, 25, 30]:
    h = 2.0 ** (-k)
    x0m, xsm = comps(1 - h)
    x0p, xsp = comps(1 + h)
    dm = np.sqrt((a * np.exp(-1) * np.expm1(h)) ** 2 + np.sum((xsm - xs_1) ** 2)) / h
    dp = np.sqrt((a * np.exp(-1) * (-np.expm1(-h))) ** 2 + np.sum((xsp - xs_1) ** 2)) / h
    print(f" 2^-{k:<3d}  {dm:.6e}       {dp:.6e}       {c*np.sqrt(np.floor(np.log2(1/h))):.6e}")

# 3b) the same for the shell part only (component e_0 removed): this is where the sqrt(log) growth lives
print(" h        ||P(x(1-h)-x(1))||/h   ||P(x(1+h)-x(1))||/h   c*sqrt(floor(log2 1/h))   ratio(left)/sqrt(floor log2 1/h)")
for k in [1, 2, 4, 8, 12, 16, 20, 25, 30, 35]:
    h = 2.0 ** (-k)
    _, xsm = comps(1 - h)
    _, xsp = comps(1 + h)
    dm = np.sqrt(np.sum((xsm - xs_1) ** 2)) / h
    dp = np.sqrt(np.sum((xsp - xs_1) ** 2)) / h
    lb = c * np.sqrt(np.floor(np.log2(1 / h)))
    print(f" 2^-{k:<3d}  {dm:.6e}          {dp:.6e}          {lb:.6e}               {dm/np.sqrt(np.floor(np.log2(1/h))):.6e}")

# 4) growth of ||x'(t)|| near 1
print(" |t-1|     ||x'(1-h)||    ||x'(1+h)||   lower bound Lam J e^-3 sqrt(log2(1/h)-1)")
for k in [2, 5, 10, 15, 20, 25, 30]:
    h = 2.0 ** (-k)
    d0, ds = dxcomps(1 - h)
    e0, es = dxcomps(1 + h)
    lb = Lam * J * np.exp(-3) * np.sqrt(max(np.log2(1 / h) - 1, 0))
    print(f" 2^-{k:<3d}   {np.sqrt(d0**2+np.sum(ds**2)):.6e}   {np.sqrt(e0**2+np.sum(es**2)):.6e}   {lb:.6e}"
          f"   (shell part only: {np.linalg.norm(ds):.6e}, {np.linalg.norm(es):.6e})")

# 5) sup norm and decay
ts = np.concatenate([np.linspace(0, 5, 5001), 1 - 2.0 ** (-np.arange(1, 40))])
norms = np.array([np.linalg.norm(X(t)) for t in ts])
print(f"sup ||x|| = {norms.max():.6f} (eps = 2a = {2*a}); max ||x(t)|| e^t = {np.max(norms*np.exp(ts)):.6f} (<= eps expected)")
