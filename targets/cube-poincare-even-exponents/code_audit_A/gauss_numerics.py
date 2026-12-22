# Curated by Paata Ivanisvili
"""Independent numerical tests for Part I (evidence only, floating point).
1. Proposition 3.2 from the definitions: for many bounded continuous g, compare  int g^q - m^q - int b^q  with  int P(g,m,b,x),
   and record the minimum of P along the curve and the largest ratio (|m|^q + int|b|^q)/int|g|^q for q = 3, 4, 6, 8.
2. The minimum of  R_p = int|phi'|^p / (int|phi|^p - |int phi|^p)  over ALL phi (not only odd or monotone): piecewise linear phi,
   L-BFGS on slopes and constant, many starts.  p = 1.10, 1.12, 8/7, 1.2.  (Upper bounds; the accuracy of the minimiser is about 10^-3.)
3. The odd critical function by shooting for the Euler-Lagrange equation (independent of 2).
"""
import json, os, sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize, brentq
from scipy.integrate import solve_ivp
from scipy.special import erfc, erfcx, ndtr

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "code_A")
rng = np.random.default_rng(20261221)
print("Curated by Paata Ivanisvili\nOutput of gauss_numerics.py")

# ---------- 1
def load(q):
    d = json.load(open(os.path.join(DATA, f"certificate_q{q}.json")))
    from fractions import Fraction as Fr
    return [(k, l, float(Fr(c))) for k, l, c in d["s"]]

xg, wg = leggauss(12)
edges = np.linspace(-10, 10, 1601)
hh = (edges[1] - edges[0]) / 2
X = ((edges[:-1] + edges[1:]) / 2)[:, None] + hh * xg[None, :]
W = hh * wg[None, :] * np.exp(-X * X / 2) / np.sqrt(2 * np.pi)
rho = lambda t: np.exp(-t * t / 2) / np.sqrt(2 * np.pi)

def B(gf):
    """m and b = Bg at the nodes; the inner integrals are computed with a second Gauss rule on each subinterval"""
    G = gf(X)
    tot = W.sum()
    m = (G * W).sum() / tot
    cell = ((G - m) * W).sum(axis=1)
    right = np.concatenate([np.cumsum(cell[::-1])[::-1], [0.0]])       # int_{edge_i}^{10}
    left = np.concatenate([[0.0], np.cumsum(cell)])
    b = np.zeros_like(X)
    for j in range(len(xg)):
        a = X[:, j]
        # x >= 0: int_x^{edge_{i+1}} + right ; x<0: -(left + int_{edge_i}^x)
        L = edges[1:] - a
        tt = a[:, None] + L[:, None] * (xg[None, :] + 1) / 2
        r = ((gf(tt) - m) * rho(tt) * wg[None, :]).sum(1) * L / 2 + right[1:]
        L2 = a - edges[:-1]
        t2 = edges[:-1][:, None] + L2[:, None] * (xg[None, :] + 1) / 2
        l = -(((gf(t2) - m) * rho(t2) * wg[None, :]).sum(1) * L2 / 2 + left[:-1])
        b[:, j] = np.where(a >= 0, r, l) / rho(a)
    return G, m, b

def P_float(q, terms, g, m, b, x):
    w = 1 + x * x
    N = sum(c * b**k * x**l * m**(q - k) for k, l, c in terms)
    Nb = sum(c * k * b**(k - 1) * x**l * m**(q - k) for k, l, c in terms)
    Nx = sum(c * b**k * (l * x**(l - 1) if l else 0) * m**(q - k) for k, l, c in terms)
    return g**q - b**q - m**q + Nb / w * (g - m - x * b) - (Nx / w - 2 * x * N / w**2) + x * N / w

def random_g():
    kind = rng.integers(0, 6)
    a = rng.standard_normal(6)
    if kind == 0:
        c = a * 2.0 ** -np.arange(6); s = rng.uniform(0.3, 4)
        return lambda t: np.tanh(s * np.polyval(c, t / 2)) + 0 * t
    if kind == 1:
        lo, hi = -rng.uniform(0.1, 6), rng.uniform(0.1, 6); k = rng.uniform(0.2, 3)
        return lambda t: np.clip(k * t + a[0], lo, hi)
    if kind == 2:
        th = rng.uniform(0.05, 0.9)
        return lambda t: np.sign(t - a[0]) * np.minimum(np.abs(t - a[0]), 4) ** th
    if kind == 3:
        f = rng.uniform(0.5, 6)
        return lambda t: np.sin(f * t + a[0]) + a[1]
    if kind == 4:
        e = 10 ** rng.uniform(-3, 0)
        return lambda t: 1 + e * np.clip(t + a[0] * (t * t - 1), -5, 5)
    s = rng.uniform(0.05, 1)
    return lambda t: np.exp(-((t - a[0]) / s) ** 2 / 2) * np.sign(a[1]) + 0.3 * a[2]

sel = np.abs(X) <= 7.0
for q in (6, 8):
    terms = load(q)
    err = 0; mn = np.inf; ratio = 0; rat2 = {3: 0, 4: 0, 5: 0, 7: 0, q: 0}
    for it in range(300):
        gf = random_g()
        G, m, b = B(gf)
        b = np.where(sel, b, 0 * b)
        w = np.where(sel, W, 0)
        I1 = ((G**q - m**q - b**q) * w).sum()
        PP = P_float(q, terms, G, m, b, X)
        I2 = (PP * w).sum()
        nrm = (np.abs(G)**q * w).sum()
        err = max(err, abs(I1 - I2) / nrm)
        mn = min(mn, (PP[sel]).min() / nrm)
        for qq in rat2:
            rat2[qq] = max(rat2[qq], (abs(m)**qq + (np.abs(b)**qq * w).sum()) / (np.abs(G)**qq * w).sum())
    print(f"1. q={q}: 300 bounded continuous g (some with kinks and cusps, which limits the quadrature; smooth g: extras_check.py):",
          f"max |int(g^q-m^q-b^q) - int P|/int|g|^q = {err:.1e}; min of P/int|g|^q on the curves = {mn:.1e};",
          "largest ratios:", {k: round(float(v), 6) for k, v in rat2.items()}, flush=True)

# ---------- 2
def setup(ncell, R):
    # cells finer near the origin are not needed; uniform grid, tails: slopes 0 outside [-R,R]
    e = np.linspace(-R, R, ncell + 1)
    x4, w4 = leggauss(5)
    h = e[1] - e[0]
    XX = e[:-1, None] + h * (x4[None, :] + 1) / 2
    WW = h / 2 * w4[None, :] * rho(XX)
    cell = ndtr(e[1:]) - ndtr(e[:-1])
    return e, XX, WW * (cell / WW.sum(1))[:, None], cell, ndtr(-R), h

def ratio_and_grad(z, p, S):
    e, XX, WW, cell, tail, h = S
    s, c = z[:-1], z[-1]
    n = len(s)
    left = c + h * np.concatenate([[0.0], np.cumsum(s)])          # values at the nodes
    d = XX - e[:-1, None]
    F = left[:-1, None] + s[:, None] * d
    eps = 1e-300
    Fp = np.sign(F) * np.abs(F + eps) ** (p - 1)
    I = (np.abs(F) ** p * WW).sum() + tail * (abs(left[0]) ** p + abs(left[-1]) ** p)
    m = (F * WW).sum() + tail * (left[0] + left[-1])
    D = I - abs(m) ** p
    N = (np.abs(s) ** p * cell).sum()
    # gradients
    A = Fp * WW * p
    a0 = A.sum(1)
    m0 = WW.sum(1)
    tl = p * tail * np.sign(left[0]) * abs(left[0]) ** (p - 1)
    tr = p * tail * np.sign(left[-1]) * abs(left[-1]) ** (p - 1)
    sufa = np.concatenate([np.cumsum(a0[::-1])[::-1][1:], [0.0]]) + tr
    sufm = np.concatenate([np.cumsum(m0[::-1])[::-1][1:], [0.0]]) + tail
    gI_s = (A * d).sum(1) + h * sufa
    gm_s = (WW * d).sum(1) + h * sufm
    gI_c = a0.sum() + tl + tr
    gm_c = 1.0
    mp = p * np.sign(m) * abs(m) ** (p - 1)
    gD = np.append(gI_s - mp * gm_s, gI_c - mp * gm_c)
    gN = np.append(p * np.sign(s) * np.abs(s) ** (p - 1) * cell, 0.0)
    r = N / D
    return r, (gN - r * gD) / D

def minimise(p, ncell=240, R=6.0, starts=14):
    S = setup(ncell, R)
    e = S[0]; mid = (e[1:] + e[:-1]) / 2
    best = []
    for t in range(starts):
        a = rng.standard_normal(8)
        if t < 5:
            s = np.exp(-(mid - 0.4 * t * (t % 2)) ** 2 / (0.6 + t)) + 1e-3; c = -s.sum() * S[5] / 2 + 0.3 * (t % 3) * a[0]
        elif t < 9:
            s = np.exp(np.polyval(a[:3] * [0.1, 0.5, 1], mid) - mid**2 / 8); s /= s.max(); c = -s.sum() * S[5] * rng.uniform(0, 1)
        else:
            s = np.polyval(a[:4] * [0.05, 0.2, 0.5, 1], mid) * np.exp(-mid**2 / 8); c = a[5]
        z = np.append(s, c)
        f = lambda y: ratio_and_grad(y, p, S)
        for _ in range(3):
            o = minimize(f, z, jac=True, method="L-BFGS-B", options=dict(maxiter=4000, maxfun=8000, maxcor=30, ftol=1e-15, gtol=1e-11))
            z = o.x / max(np.abs(o.x[:-1]).max(), 1e-9)
        s, c = z[:-1], z[-1]
        left = c + S[5] * np.concatenate([[0.0], np.cumsum(s)])
        best.append((o.fun, left[0], left[-1], (s.min() if s.sum() > 0 else (-s).min())))
    best.sort()
    return best

for p in (1.10, 1.12, 8 / 7, 1.2):
    b = minimise(p)
    f, l, r, mi = b[0]
    print(f"2. p={p:.5f}: min R_p found = {f:.6f} (phi(-inf)={l:+.4f}, phi(+inf)={r:+.4f}, min slope/max slope {mi:+.1e}); 5 best: "
          + ", ".join(f"{t[0]:.5f}" for t in b[:5]), flush=True)

# ---------- 3
def shoot(p):
    """odd critical function: (|phi'|^{p-1} rho)' = -lam phi^{p-1} rho on (0,inf), phi(0)=0, phi'(0)=1; find lam with flux -> 0 at infinity.
    u = phi'^{p-1} rho (flux), y' = (phi, u, int phi'^p rho, int phi^p rho)"""
    def end(lam, full=False):
        def f(x, y):
            u = max(y[1], 0.0)
            h = (u / rho(x)) ** (1 / (p - 1))
            return [h, -lam * max(y[0], 0) ** (p - 1) * rho(x), h**p * rho(x), max(y[0], 0) ** p * rho(x)]
        ev = lambda x, y: y[1]
        ev.terminal = True
        s = solve_ivp(f, (0, 7.5), [0, rho(0), 0, 0], rtol=1e-10, atol=1e-14, events=ev, method="LSODA", max_step=0.02)
        return s
    # flux vanishes at finite x if lam too large; blows up phi if too small
    lo, hi = 0.3, 3.0
    for _ in range(60):
        mid = (lo + hi) / 2
        s = end(mid)
        if s.t_events[0].size:
            hi = mid
        else:
            lo = mid
    s = end(hi)
    phi, u, A, Bb = s.y[:, -1]
    xe = s.t[-1]
    Bb += phi ** p * ndtr(-xe)
    return hi, A / Bb, xe

for p in (1.10, 1.11, 1.1156, 1.12, 8 / 7, 1.2, 4 / 3):
    lam, r, xe = shoot(p)
    print(f"3. p={p:.5f}: eigenvalue lam={lam:.6f}, R_p of the odd critical function = {r:.6f} (flux zero at x={xe:.2f})")
