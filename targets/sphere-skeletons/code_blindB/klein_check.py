"""Check the Klein-model description: fold point c*(w) = (kW + W')/(1+k) and
Omega cap chamber = {c(w,nu): w in O0, |w|/(1+|w|^2) < nu < 1/2} (evidence only)."""
import numpy as np
from core import crit_w

NP = np.array([0.0, 0.0, 1.0])

def s2(w):
    r2 = abs(w) ** 2
    return np.array([2 * w.real, 2 * w.imag, r2 - 1]) / (r2 + 1)

def klein_to_uhs(X):
    P = X / (1 + np.sqrt(1 - X @ X))            # Poincare ball
    I = NP + 2 * (P - NP) / ((P - NP) @ (P - NP))
    return complex(I[0], I[1]), -I[2]

def c_of(w, nu):
    r = abs(w); A = 2 * r / (1 + r * r); B = 2 * r * r / (1 + r ** 4)
    mu = nu * A / B; lam = mu / (1 + mu)
    return (1 - lam) * s2(w) + lam * s2(1 / w ** 2)

def in_chamber(X):
    return X[1] > 0 and np.sin(np.pi / 3) * X[0] - np.cos(np.pi / 3) * X[1] > 0 and X[2] < 0

rng = np.random.default_rng(3)
bad = 0; maxdev = 0
for _ in range(3000):
    r = 1 + np.exp(rng.uniform(-6, 3)); th = rng.uniform(0, np.pi / 3); w = r * np.exp(1j * th)
    nu = rng.uniform(r / (1 + r * r), 0.5)
    X = c_of(w, nu)
    zc, t = klein_to_uhs(X)
    cw = crit_w(zc, t)
    M = sum(1 for (_, m) in cw if m < 1)
    # w must be a critical point with |G'| = 2 nu
    d = min(abs(u - w) / abs(w) for (u, _) in cw) if cw else 9
    mw = [m for (u, m) in cw if abs(u - w) / abs(w) < 1e-6]
    if not in_chamber(X) or M != 2 or d > 1e-6:
        bad += 1
    elif mw:
        maxdev = max(maxdev, abs(mw[0] - 2 * nu))
print('forward check: bad =', bad, ' max | |G\'(w)| - 2 nu | =', maxdev)

# converse: random chamber points with M = 2 -> O0 maximum has nu in (nu3, 1/2)
bad = 0; n2 = 0
for _ in range(20000):
    X = rng.normal(size=3); X *= rng.uniform() ** (1 / 3) / np.linalg.norm(X)
    if not in_chamber(X):
        continue
    zc, t = klein_to_uhs(X)
    cw = crit_w(zc, t)
    mx = [u for (u, m) in cw if m < 1]
    if len(mx) == 2:
        n2 += 1
        o0 = [u for u in mx if abs(u) > 1 and 0 < np.angle(u) < np.pi / 3]
        i0 = [u for u in mx if abs(u) < 1 and 0 < np.angle(u) < np.pi / 3]
        if len(o0) != 1 or len(i0) != 1:
            bad += 1
print('converse: chamber points with M=2:', n2, ' violations of (one max in I0, one in O0):', bad)
