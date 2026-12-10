"""Configuration of Theorem C7 (uniform square, h = eta*(1 - c cos(pi x) + A sin(2 pi k x))).  B = far end on increasing
rays, right-aligned comb with N teeth on decreasing rays.  Checks (I_T) at interior points x of C along [x, T(x)]:
max_t [ int_0^t 1_B(x + t'(T(x)-x)) dt' - delta t ]  (positive = violation, in units of |T(x)-x|).  Evidence only.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid

eta, c, A, k = 0.01, 0.5, 0.4, 20
n = 200001
X = np.linspace(0, 1, n)
g = 1 - c * np.cos(np.pi * X) + A * np.sin(2 * np.pi * k * X)
gp = c * np.pi * np.sin(np.pi * X) + 2 * np.pi * k * A * np.cos(2 * np.pi * k * X)
H, HP = eta * g, eta * gp
s = np.trapezoid(1 - H, X)
T1 = cumulative_trapezoid(1 - H, X, initial=0.0) / s
T1 /= T1[-1]
Dt = T1 - X
R0 = H + Dt * HP
R1 = (1 - H) * H / s
INC = (R1 >= R0).astype(float)


def h(x):
    return np.interp(x, X, H)


def to_ray(y1, y2, iters=12):
    xi = y1.copy()
    lam = 1 - y2 / h(xi)
    for _ in range(iters):
        xi = y1 - lam * np.interp(xi, X, Dt)
        lam = 1 - y2 / h(xi)
    return xi, lam


ALIGN = "right"


def in_B(y1, y2, delta, N):
    inU = y2 < h(y1)
    out = np.zeros_like(y1, dtype=bool)
    if inU.any():
        xi, lam = to_ray(y1[inU], y2[inU])
        inc = np.interp(xi, X, INC) > 0.5
        frac = lam * N - np.floor(lam * N)
        comb = frac > 1 - delta if ALIGN == "right" else frac < delta
        out[inU] = np.where(inc, lam > 1 - delta, comb)
    return out


def transitions():
    sgn = np.sign(R1 - R0)
    idx = np.where(np.diff(sgn) != 0)[0]
    return X[idx]


def check(delta=0.5, N=20, nx=300, M=20000, offsets=(1e-3, 1e-2, 0.05, 0.2, 0.5, 0.9), near_transitions=False):
    rng = np.random.default_rng(3)
    if near_transitions:
        tr = transitions()
        tr = tr[(tr > 0.02) & (tr < 0.98)]
        x1s = (tr[:, None] + np.linspace(-3e-3, 3e-3, 13)[None, :]).ravel()
    else:
        x1s = rng.uniform(0.02, 0.98, nx)
    t = (np.arange(M) + 0.5) / M
    worst, nviol, ntot = 0.0, 0, 0
    worst_info = None
    viol_types = {"inc": 0, "dec": 0, "mixed": 0}
    for x1 in x1s:
        hx = h(np.array([x1]))[0]
        T1x = np.interp(x1, X, T1)
        hT = h(np.array([T1x]))[0]
        for off in offsets:
            x2 = hx + off * (1 - hx) * hT
            T2 = (x2 - hx) / (1 - hx)
            y1 = x1 + t * (T1x - x1)
            y2 = x2 + t * (T2 - x2)
            b = in_B(y1, y2, delta, N)
            cum = np.cumsum(b) / M
            excess = np.max(cum - delta * t)
            ntot += 1
            if excess > 2.0 / M:
                nviol += 1
                xs_seen = to_ray(y1[b], y2[b])[0] if b.any() else np.array([x1])
                inc_seen = np.interp(xs_seen, X, INC)
                typ = "inc" if inc_seen.min() > 0.5 else ("dec" if inc_seen.max() < 0.5 else "mixed")
                viol_types[typ] += 1
                if excess > worst:
                    worst = excess
                    worst_info = (round(x1, 4), off, typ)
    print(f"delta={delta} N={N}: {nviol}/{ntot} interior segments violate (I_T); worst excess {worst:.3e} "
          f"(units of |T(x)-x|) at (x1, offset, type) = {worst_info}; by type {viol_types}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "more":
        offs = (1e-5, 1e-4, 1e-3, 1e-2, 0.1, 0.5)
        print("near transitions between increasing and decreasing rays, right-aligned combs:")
        for d, N in ((0.5, 20), (0.2, 40), (0.8, 40)):
            check(d, N, offsets=offs, near_transitions=True)
        print("sanity check, left-aligned combs (not prefix-sparse on the boundary rays):")
        ALIGN = "left"
        check(0.5, 20, nx=100, offsets=offs)
    else:
        for d, N in ((0.5, 20), (0.5, 80), (0.2, 40), (0.8, 40)):
            check(d, N)
