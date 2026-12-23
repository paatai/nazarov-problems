"""Audit B: random-walk estimates (R1)-(R6), (4.1)-(4.3) and the ratio in Lemma B7 of constructor_A4.md, with exact Bessel formulas (d=3)."""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
d = 3


def lI(nu, z):                      # log(e^{-z} I_nu(z)); uniform (Debye) expansion for large order, scipy otherwise
    nu = np.asarray(nu, float); out = np.empty_like(nu)
    v = ive(nu, z); ok = v > 1e-280
    out[ok] = np.log(v[ok])
    b = ~ok
    if b.any():
        n = np.maximum(nu[b], 1e-9); x = z / n; r = np.sqrt(1 + x * x); eta = r + np.log(x / (1 + r)); p = 1 / r
        u1 = (3 * p - 5 * p**3) / 24; u2 = (81 * p**2 - 462 * p**4 + 385 * p**6) / 1152
        u3 = (30375 * p**3 - 369603 * p**5 + 765765 * p**7 - 425425 * p**9) / 414720
        out[b] = n * eta - .5 * np.log(2 * np.pi * n * r) + np.log1p(u1 / n + u2 / n**2 + u3 / n**3) - z
    return out


def lq(t, k, lam=0.0):              # log of the 1D transition function q^lam_t(k): rates e^{+-lam}/(2d)
    k = np.atleast_1d(np.asarray(k, float))
    r = lI(np.abs(k), t / d) + lam * k - t * (np.cosh(lam) - 1) / d
    return r if len(r) > 1 else float(r[0])


vel = lambda lam: np.sinh(lam) / d
sig = lambda lam: np.cosh(lam) / d
Lam = lambda v: np.arcsinh(d * v)
H1 = lambda lam: (np.cosh(lam) - 1) / d

# (R1)-(R3) uniformly in lambda and t
R1 = R2 = R3 = 0; low = 1e9
for lam in (0, .3, 1, 2, 3.5, 5):
    for t in (1, 2, 5, 20, 100, 1000):
        v, s = vel(lam), sig(lam); m = v * t; K = int(60 + 12 * np.sqrt(s * t) + 3 * s * t if s * t < 50 else 12 * np.sqrt(s * t) + 60)
        k = np.arange(int(np.floor(m)) - K, int(np.ceil(m)) + K + 1); q = np.exp(lq(t, k, lam)); j = k - m
        assert abs(q.sum() - 1) < 1e-8, (lam, t, q.sum())
        R1 = max(R1, (q * np.sqrt(1 + s * t)).max())
        if s * t >= 1 / d: R2 = max(R2, (np.abs(q - np.exp(-j**2 / (2 * s * t)) / np.sqrt(2 * np.pi * s * t)) * s * t).max())
        ex = np.exp(-np.minimum(j**2 / (8 * s * t), np.abs(j) / 2))
        R3 = max(R3, (q * np.sqrt(1 + s * t) / ex).max())
        w = np.abs(j) <= np.sqrt(s * t)
        if w.any(): low = min(low, (q[w] * np.sqrt(s * t)).min())
print(f'(R1) sup q sqrt(1+sig t) = {R1:.3f}; (R2) sup |error| sig t = {R2:.3f}; (R3) sup ratio with exponent min(j^2/8sig t,|j|/2) = {R3:.3f}; lower bound at |j|<=sqrt(sig t): {low:.3f}')

# (R4): collision probability of two tilted walks, G_lambda <= G
u = lambda r, l: np.prod([ive(0, 2 * sig(x) * r) for x in l])
G = quad(lambda r: u(r, (0, 0, 0)), 0, 50, limit=300)[0] + quad(lambda r: u(r, (0, 0, 0)), 50, np.inf, limit=300)[0]
out = []
for l in [(0, 0, 0), (.5, 0, 0), (1, 1, 1), (3, 0, 0), (3, 3, 3)]:
    g = quad(lambda r: u(r, l), 0, 50, limit=300)[0] + quad(lambda r: u(r, l), 50, np.inf, limit=300)[0]
    # independent check: simulation-free formula via the difference walk with rates 2 sig_i, E(time at 0) = int prod e^{-2sig r}I_0(2sig r)
    out.append((l, round(g, 5)))
print('(R4) G_lambda for d=3:', out, ' beta_{L2} = 1/sqrt(G) =', round(G**-.5, 4), ' (Watson/2 =', round(1.5163860591 / 2, 5), ')')

# (R5) and (4.2)
w5 = 0
for t in (.7, 3, 40):
    for k in range(1, 60):
        e = 1e-5 * t; D = (lq(t + e, k) - lq(t - e, k)) / (2 * e)
        w5 = max(w5, k / t - 1 / d - D, D - k / t, lq(t, k - 1) - lq(t, k) - np.log(1 + 2 * d * k / t), lq(t, k + 1) - lq(t, k))
print(f'(R5) largest violation: {w5:.1e}')
for (t, tp, y) in [(0, 1, 2), (-1, .5, -3), (1, 4, 1)]:
    c = 0
    for T in (50, 500, 5000):
        n = np.unique(np.concatenate([np.arange(0, 200), np.geomspace(1, 60 * T, 300).astype(int)])); V = n / T
        r = lq(T + t, y + n) - lq(T + tp, n) + .5 * (tp - t) * V - abs(y) * np.log(1 + 2 * d * V * 1.2) - (tp - t) / d
        c = max(c, r.max())
    print(f'(4.2) t={t}, t\'={tp}, y={y}: sup over T, v of the log of (left side/right side without constant) = {c:.3f}')

# (4.3) and the ratio q_z(w)/q_{j-1}(w) of Lemma B7: size of the error compared with the claimed order
rng = np.random.default_rng(1)
for T in (1e3, 1e4, 1e5):
    m43 = mB7 = 0
    for _ in range(4000):
        lam = rng.uniform(-1.5, 1.5); v = vel(lam); T2 = 0.0
        z = -round(v * T + rng.normal() * np.sqrt(T)); vz = -z / T; y = int(rng.integers(-4, 5)); tp = rng.uniform(-2, 2)
        l = Lam(vz)
        e = lq(T + tp, y - z) - lq(T, -z) + l * y - H1(l) * tp
        m43 = max(m43, abs(e) / (abs(tp) / T + (abs(y) + abs(vz * tp))**2 / T + T**-.5))
        L2 = T; L1 = T**.75; te = rng.uniform(-1, 1); ye = int(rng.integers(-3, 4))
        zz = round(ye - v * (L2 + te) + rng.normal() * np.sqrt(L2)); w = round(ye - v * (L1 + te) + rng.normal() * np.sqrt(L1))
        ze = zz - ye + v * (L2 + te); om = w - ye + v * (L1 + te)
        r = lq(L2 - L1, w - zz) + lq(L1 + te, ye - w) - lq(L2 + te, ye - zz) - lq(L1 + te, ye - w, lam)
        mB7 = max(mB7, abs(r) / (L1 / L2 + abs(ze * om) / L2 + (ze**2) * L1 / L2**2 + om**2 / L2 + L2**-.5))
    print(f'T={T:.0e}: (4.3) sup |error|/claimed order = {m43:.2f};  Lemma B7 sup |log ratio|/claimed order = {mB7:.2f}')

# (R6): bridge at an intermediate time against p^lambda, lambda = lambda(v0)
c = 0
for v0 in (0, .2, 1, 5):
    for T1 in (50, 400, 3000):
        for fr in (.02, .1, .5):
            T2 = max(1., fr * T1); tp = T2 / 20 * .9; T = T1 + tp; D = round(v0 * T); l = Lam(D / T)
            x = np.arange(-int(3 * abs(v0) * T2 + 60), int(3 * abs(v0) * T2 + 60))
            r = lq(T1 - T2, D - x, l) - lq(T, D, l)
            c = max(c, np.exp(r.max()))
print(f'(R6) sup P(bridge at x)/p^lambda = {c:.2f}  (1D factor)')
