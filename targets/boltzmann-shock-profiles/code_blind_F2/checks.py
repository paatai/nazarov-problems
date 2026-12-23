# Curated by Paata Ivanisvili
# Numerical sanity checks for blind_reconstruction_F2.md (evidence only, no step of the proofs depends on them).
import numpy as np
rng = np.random.default_rng(1)

def vel(n, scale):
    v = rng.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1)[:, None] * (scale * rng.random(n) ** rng.choice([0.2, 1, 3]))[:, None]

# 1. Lemma 1: B <= b 1_{a>=R/2} - (R/4) 1_{a>=2R, b<R}; B computed exactly from the uniform law of |v'|^2
def avg_plus(E, om, R):
    # mean over t uniform on [-1,1] of (E(1+om t)/2-R)_+ + (E(1-om t)/2-R)_+
    lo, hi = E * (1 - om) / 2, E * (1 + om) / 2
    F = lambda r: 0.5 * np.maximum(r - R, 0) ** 2
    d = np.maximum(hi - lo, 1e-300)
    return 2 * np.where(hi - lo > 1e-12 * E, (F(hi) - F(lo)) / d, np.maximum(E / 2 - R, 0))
worst = -np.inf
for _ in range(200):
    n = 20000
    v, w = vel(n, 10 ** rng.uniform(-1, 1.5)), vel(n, 10 ** rng.uniform(-1, 1.5))
    a, b = (v ** 2).sum(1), (w ** 2).sum(1)
    sw = a < b
    v[sw], w[sw] = w[sw].copy(), v[sw].copy()
    a, b = (v ** 2).sum(1), (w ** 2).sum(1)
    E = a + b
    om = np.minimum(np.linalg.norm(v + w, axis=1) * np.linalg.norm(v - w, axis=1) / E, 1)
    R = 10 ** rng.uniform(-1, 2)
    B = avg_plus(E, om, R) - np.maximum(a - R, 0) - np.maximum(b - R, 0)
    bound = b * (a >= R / 2) - (R / 4) * ((a >= 2 * R) & (b < R))
    worst = max(worst, ((B - bound) / (E + R)).max())
print('Lemma 1, max of (B - bound)/(E+R):', worst)

# 2. kernel lemma (2.5) with Phi(r) = r^s: ratio of the two sides
sig = rng.normal(size=(200000, 3)); sig /= np.linalg.norm(sig, axis=1)[:, None]
worst = 0
for _ in range(300):
    v, w = vel(1, 10 ** rng.uniform(-1, 1))[0], vel(1, 10 ** rng.uniform(-1, 1))[0]
    s, t = rng.uniform(2, 12), 10 ** rng.uniform(-4, -0.01)
    vp = (v + w) / 2 + np.linalg.norm(v - w) * sig / 2
    r = np.linalg.norm(vp, axis=1); c = vp[:, 0] / r
    h = np.where(c > 0, np.exp(-t / (2 * np.maximum(c, 1e-300))) / np.maximum(c, 1e-300), 0)
    left = np.linalg.norm(v - w) * (r ** (s - 1) * h).mean()
    worst = max(worst, left / ((v @ v + w @ w) ** (s / 2) * (1 + np.log(1 / t))))
print('kernel lemma, max ratio:', worst)

# 3. Rankine-Hugoniot relations in the units a = P = j = 1
for um in np.linspace(0.63, 0.999, 5):
    up = 1.25 - um
    E = [u * u + 5 * u * (1 - u) for u in (um, up)]
    print('u-=%.3f  E-=%.6f E+=%.6f  E-1=(4u-1)(1-u): %.6f' % (um, E[0], E[1], (4 * um - 1) * (1 - um)))

# 4. Lemma 4 on an example: cold bulk of density rho plus a fast component; Monte Carlo for X and Y
def example(rho, n=400000):
    # f = (rho-1) N(0, 1/rho) + N((1,0,0), 0.2); region A of Lemma 4 with r0 = 1/2
    def sample(m):
        fast = rng.random(m) < 1 / rho
        return np.where(fast[:, None], np.array([1., 0, 0]) + np.sqrt(0.2) * rng.normal(size=(m, 3)), rng.normal(size=(m, 3)) / np.sqrt(rho))
    v, w = sample(n), sample(n)
    s = rng.normal(size=(n, 3)); s /= np.linalg.norm(s, axis=1)[:, None]
    g = np.linalg.norm(v - w, axis=1)
    vp, wp = (v + w) / 2 + g[:, None] * s / 2, (v + w) / 2 - g[:, None] * s / 2
    N = lambda x: np.linalg.norm(x, axis=1)
    r0 = 0.5
    X = rho ** 2 * (g * ((N(v) >= r0) & (N(w) <= r0 / 4) & (N(vp) >= r0 / 4) & (N(wp) >= r0 / 4))).mean()
    Y = rho ** 2 * (g * ((N(vp) >= r0) & (N(wp) <= r0 / 4) & (N(v) >= r0 / 4) & (N(w) >= r0 / 4))).mean()
    return X, Y
for rho in (10, 100, 1000):
    X, Y = example(rho)
    print('rho %5d  X/rho %.3f  Y %.3f' % (rho, X / rho, Y))
