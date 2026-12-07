"""P7: explicit construction (greedy prefix (0,y0] + lagging comb with cells of length tau), checked
(i) in the reduced y-coordinates and (ii) directly on the plan segments [T(x),x], x in (log m, 0)."""
import numpy as np
from scipy.optimize import brentq


def params(d):
    eps = (1 - 2 / np.e) * min(1 - d, 3 * d / (8 * np.e))
    m = min(0.5, eps / (8 * d * (1 - d)))
    tau = eps / (2 * (d + eps))
    return eps, m, tau


def c0(m, d):
    y0 = y0_of(m, d)
    return 1 - np.exp(-y0) + (1 - d) * y0 / (1 - m)


def h(y, m):
    return y + np.log1p((1 - m) * np.exp(-y))


def y0_of(m, d):
    f = lambda y: (1 - d) * y - d * np.log1p((1 - m) * np.exp(-y))
    return brentq(f, 0.0, 50.0, xtol=1e-15, rtol=1e-15)


def build(m, d, tau, ymax=60.0):
    y0 = y0_of(m, d)
    ivs = [(0.0, y0)]
    j = 1
    while True:
        cj = y0 + j * tau
        if cj > ymax:
            break
        rj = d * (h(cj, m) - h(cj - tau, m))
        ivs.append((cj - rj, cj))
        j += 1
    return y0, ivs


def massB(m, ivs):
    return m * sum(np.exp(-a) - np.exp(-b) for a, b in ivs)


def meas_upto(ivs, y):
    # |B' cap (0,y]|
    a = np.array([u for u, v in ivs]); b = np.array([v for u, v in ivs])
    return np.clip(np.minimum(b, y) - a, 0, None).sum()


def check(d, m, tau, verbose=True):
    y0, ivs = build(m, d, tau)
    mB = massB(m, ivs)
    rhs = 1 - (1 - m)**d
    # constraint on a fine y grid plus all interval endpoints
    ys = np.unique(np.concatenate([np.linspace(1e-9, 60, 200001), [v for iv in ivs for v in iv]]))
    a = np.array([u for u, v in ivs]); b = np.array([v for u, v in ivs])
    cum = np.concatenate([[0.0], np.cumsum(b - a)])
    # vectorised |B' cap (0,y]|: index of last interval starting before y
    idx = np.searchsorted(a, ys, side="right") - 1
    part = np.clip(ys - a[idx], 0, b[idx] - a[idx])
    M = cum[idx] + part
    viol = np.max(M - d * h(ys, m))
    # direct check on plan segments: x in (log m, 0), T(x) = log((e^x - m)/(1-m))
    xs = np.log(m) + (np.log(1) - np.log(m)) * np.linspace(1e-12, 1 - 1e-12, 100001)
    xs = xs[xs < 0]
    Tx = np.log((np.exp(xs) - m) / (1 - m))
    # B = log m - B'  ; B cap [T(x), x] corresponds to B' cap (0, log m - T(x)]  (if T(x) < log m)
    yy = np.log(m) - Tx
    pos = yy > 0
    idx2 = np.searchsorted(a, yy[pos], side="right") - 1
    idx2 = np.maximum(idx2, 0)
    Bseg = cum[idx2] + np.clip(yy[pos] - a[idx2], 0, b[idx2] - a[idx2])
    Aseg = (xs[pos] - Tx[pos]) - Bseg
    viol2 = np.max((1 - d) * (xs[pos] - Tx[pos]) - Aseg)
    if verbose:
        print(f"d={d:.3f} m={m:.5f} tau={tau:.5f} y0={y0:.5f} #ints={len(ivs)}: mu(A)={1-mB:.8f} mu(C)^d={(1-m)**d:.8f} "
              f"gap={(1-m)**d-(1-mB):.3e} | max_y (|B'(0,y]|-d h)={viol:.2e} | max_x ((1-d)|seg|-|A cap seg|)={viol2:.2e}")
    return 1 - mB, (1 - m)**d, viol, viol2


print("explicit parameters (eps_d, m, tau) from the proof:")
for d in [0.02, 0.1, 0.3, 0.5, 0.7, 0.9, 0.98]:
    eps, m, tau = params(d)
    print(f"  d={d}: eps={eps:.5f}, c0(m)-d={c0(m,d)-d:.5f} (>= eps?), m={m:.5f}, tau={tau:.5f}")
    check(d, m, tau)

print("\nlarger violations with non-explicit parameters (evidence only):")
for d in [0.1, 0.5, 0.9]:
    best = None
    for m in [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5]:
        y0 = y0_of(m, d)
        c0 = 1 - np.exp(-y0) + (1 - d) * y0 / (1 - m)
        val = (1 - m)**d - (1 - m * c0)
        if best is None or val > best[0]:
            best = (val, m)
    m = best[1]
    check(d, m, 0.002)
