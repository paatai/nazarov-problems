"""Hostile audit B2: numerical sanity checks of Lemma 1.2, Lemma 1.3 and the density bound in the proof of Theorem 1
(constructor_B2.md).  Evidence only.  Usage: python3 lemma_checks.py
"""
import numpy as np

rng = np.random.default_rng(20261209)


def betahat(x):
    y = np.pi * np.asarray(x, dtype=float) / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def dist(t):
    return np.abs(t - np.round(t))


# ---------------------------------------------------------------- Lemma 1.2
print("== Lemma 1.2: |psi(t)| <= min(8L, 11/(6||t||)), psi(t) = sum_{k in J} betahat((k-v)/L) e(kt)")
worst_ratio, worst_8L = 0.0, 0.0
P = 1 << 16
t = np.arange(P) / P
for trial in range(300):
    L = 2.0 ** rng.integers(3, 8)
    v = int(rng.integers(-300, 300))
    lo = int(rng.integers(-600, 600))
    if trial % 3 == 0:                       # long (approximately half-infinite) interval
        hi = lo + 40000
    else:
        hi = lo + int(rng.integers(0, 800))
    k = np.arange(lo, hi + 1)
    c = betahat((k - v) / L)
    # psi on the grid t = m/P by FFT (shift k -> k - lo)
    vec = np.zeros(P, complex)
    np.add.at(vec, (k - lo) % P, c)
    psi = np.fft.ifft(vec) * P            # sum c_k e(k t) up to the phase e(lo t)
    a = np.abs(psi)
    d = dist(t)
    m = d > 0
    worst_ratio = max(worst_ratio, float(np.max(a[m] * d[m])))
    worst_8L = max(worst_8L, float(np.max(a) / (8 * L)))
print(f"  max_t |psi(t)| ||t|| over 300 random (L, v, J): {worst_ratio:.4f}   (claimed <= 11/6 = {11 / 6:.4f}; the sharp value is <= 1/2*(1+TV)=1.69)")
print(f"  max |psi|/(8L): {worst_8L:.4f}   (claimed <= 1)")


# ---------------------------------------------------------------- Lemma 1.3
def tent_integral(L, lo, hi):
    """int_lo^hi rho_L(s) ds for an interval [lo, hi] with hi - lo < 1 (rho_L periodic tent of mass 1, half-width 1/(8L))."""
    s = np.linspace(lo, hi, 4001)
    r = sum(8 * L * np.clip(1 - 8 * L * np.abs(s + mm), 0, None) for mm in (-1, 0, 1))
    return np.trapezoid(r, s)


def shell_components(theta, L):
    """theta + S_L, S_L = [1/(2L), 1/L) u (-1/L, -1/(2L)]: the two components as (lo, hi)."""
    return [(theta + 1 / (2 * L), theta + 1 / L), (theta - 1 / L, theta - 1 / (2 * L))]


def in_Sprime(x, L):
    d = dist(x)
    return (d >= 3 / (8 * L)) & (d < 9 / (8 * L))


print("== Lemma 1.3: Pi(1_{Z x J}; v, theta) >= eta > 0  =>  0 in theta_1 + S'_a and a component of theta_2 + S_b lies in"
      " {||t2|| <= (11/(6 eta) + 1/2)/L2}")
viol = 0
checked = 0
ratios = []
for trial in range(4000):
    a, b = int(rng.integers(3, 7)), int(rng.integers(3, 9))
    L1, L2 = 2.0 ** a, 2.0 ** b
    # theta close to the axes often, so that Pi > 0 happens
    th1 = rng.uniform(-1.3, 1.3) / L1
    th2 = rng.uniform(-6, 6) / L2
    v2 = int(rng.integers(-50, 50))
    lo = int(rng.integers(-400, 0))
    hi = lo + int(rng.integers(0, 900))
    A1 = sum(tent_integral(L1, l, h) for l, h in shell_components(th1, L1))
    if A1 <= 1e-12:
        continue
    k = np.arange(lo, hi + 1)
    c = betahat((k - v2) / L2)
    A2 = 0.0
    comp_dist = []
    for l, h in shell_components(th2, L2):
        x, wts = np.polynomial.legendre.leggauss(64)
        s = (h - l) / 2 * x + (h + l) / 2
        ps = np.abs(np.exp(2j * np.pi * np.outer(s, k)) @ c)
        A2 += float(np.sum((h - l) / 2 * wts * ps))
        # max over the component of ||t2||: the component lies in the ball iff its far end is within the radius
        comp_dist.append(max(dist(np.array([l]))[0], dist(np.array([h]))[0]))
    Pi = A1 * A2
    if Pi < 1e-6:
        continue
    checked += 1
    ok_axis = bool(in_Sprime(np.array([-th1]), L1)[0])   # 0 in theta_1 + S'_a  <=>  -theta_1 in S'_a
    radius = (11 / (6 * Pi) + 0.5) / L2
    ok_seg = min(comp_dist) <= radius + 1e-12
    if not (ok_axis and ok_seg):
        viol += 1
    ratios.append(min(comp_dist) * L2 * Pi)
print(f"  cases with Pi > 1e-6: {checked}; violations: {viol}")
print(f"  max of Pi * L2 * (distance of the nearer component's far end from 0): {max(ratios):.3f}  (lemma allows 11/6 + Pi/2)")


# ---------------------------------------------------------------- Theorem 1, density bound
print("== Theorem 1: delta_{a,b}(R triangle (Z x J), v) <= (28 Lambda + 1.34) L1/L2 for the diamond (Lambda = 1)")
worst = 0.0
for N in (64, 256):
    c0 = (N - 1) / 2

    def col(x):   # integer column interval of the diamond at k1 = x  (empty if lo > hi)
        h = N - 1 - abs(x - c0)
        return int(np.ceil(c0 - h)), int(np.floor(c0 + h))

    for trial in range(400):
        a, b = int(rng.integers(3, 8)), int(rng.integers(3, 9))
        L1, L2 = 2.0 ** a, 2.0 ** b
        v1 = int(rng.integers(-N, 2 * N))
        v2 = int(rng.integers(-N, 2 * N))
        jl, jh = col(v1)
        tot = 0.0
        T = int(400 * L1)
        for j1 in range(-T, T + 1):
            x = v1 + j1
            rl, rh = col(x)
            kl = min(rl, jl) if (rl <= rh or jl <= jh) else 0
            kh = max(rh, jh) if (rl <= rh or jl <= jh) else -1
            if kl > kh:
                continue
            k2 = np.arange(kl, kh + 1)
            inR = (k2 >= rl) & (k2 <= rh)
            inJ = (k2 >= jl) & (k2 <= jh)
            sd = inR ^ inJ
            if sd.any():
                tot += betahat(np.array([j1 / L1]))[0] ** 2 * float(np.sum(betahat((k2[sd] - v2) / L2) ** 2))
        # tail |j1| > T: at most (2|j1|+2) points, betahat^2 <= A (L1/j1)^4
        tail = 2 * 42.05 * L1 ** 4 * sum((2 * j + 2) / j ** 4 for j in range(T + 1, 50 * T))
        delta = (tot + tail) / (L1 * L2)
        bound = (28 + 1.34) * L1 / L2
        worst = max(worst, delta / bound)
print(f"  max over 800 random (N, a, b, v) of delta / bound: {worst:.4f}  (must be <= 1)")
