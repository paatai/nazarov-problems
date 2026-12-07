"""Random stress test of Lemma M' for piecewise-linear convex V (closed-form x-integrals). Evidence only.

V = continuous convex piecewise linear on K (bounded, half-line or line), b with V nondecreasing on (b, hi).
LHS = int G_s(b)^delta pi(ds), RHS = (delta G^{-1/m} + 1 - delta)^{-m}; pi(ds) = s^m Z(s) ds / (Gamma(m+1) Z_mu).
The s-integral is a trapezoid rule in u = log s (smooth, fast decaying integrand); normalization error is reported.
"""
import numpy as np
from scipy.special import gammaln, logsumexp
import sys

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def h(t):
    out = np.ones_like(t)
    big = t > 1e-8
    out[big] = -np.expm1(-t[big]) / t[big]
    out[~big] = 1 - t[~big] / 2
    return out


def logh(t):
    out = -t / 2
    big = t > 1e-8
    out[big] = np.log(-np.expm1(-t[big])) - np.log(t[big])
    return out


def piece_laplace(s, p, q, Vp, Vq, slope, Vmin):
    """log of int_p^q exp(-s (V - Vmin)) dx for affine V on [p,q] (q may be inf, then slope > 0)."""
    if np.isinf(q):
        return -s * (Vp - Vmin) - np.log(s * slope)
    if np.isinf(p):
        return -s * (Vq - Vmin) - np.log(s * (-slope))
    lo = min(Vp, Vq)
    return np.log(q - p) - s * (lo - Vmin) + logh(s * abs(Vq - Vp))


def piece_power(m, p, q, Vp, Vq, slope):
    """int_p^q V^{-(m+1)} dx for affine V."""
    if np.isinf(q):
        return Vp ** (-m) / (m * slope)
    if np.isinf(p):
        return Vq ** (-m) / (m * (-slope))
    if abs(Vq - Vp) <= 1e-10 * Vp:
        return (q - p) * Vp ** (-(m + 1))
    return (q - p) * (Vp ** (-m) - Vq ** (-m)) / (m * (Vq - Vp))


def random_V(kind):
    k = rng.integers(1, 6)
    slopes = np.sort(rng.uniform(-5, 5, size=k))
    if kind == "half":
        slopes[-1] = abs(slopes[-1]) + 0.05
    if kind == "line":
        slopes[0] = -abs(slopes[0]) - 0.05
        slopes[-1] = abs(slopes[-1]) + 0.05
    lo, hi = {"bounded": (0.0, 1.0), "half": (0.0, np.inf), "line": (-np.inf, np.inf)}[kind]
    bps = np.sort(rng.uniform(0, 1, size=k - 1)) if kind == "bounded" else np.sort(rng.uniform(-1, 2, size=k - 1))
    if kind == "half":
        bps = np.sort(rng.uniform(0, 2, size=k - 1))
    if kind == "line" and k == 1:
        return None
    knots = np.concatenate([[lo], bps, [hi]])
    vals = np.zeros(len(knots))
    # V at finite knots; reference value 0 at the first finite knot
    fin = [i for i in range(len(knots)) if np.isfinite(knots[i])]
    i0 = fin[0]
    vals[i0] = 0.0
    for i in range(i0 + 1, len(knots)):
        if np.isfinite(knots[i]):
            vals[i] = vals[i - 1] + slopes[i - 1] * (knots[i] - knots[i - 1])
    for i in range(i0 - 1, -1, -1):
        if np.isfinite(knots[i]):
            vals[i] = vals[i + 1] - slopes[i] * (knots[i + 1] - knots[i])
    finite_vals = [vals[i] for i in fin]
    vmin_target = rng.uniform(0.02, 2.0)
    vals = vals - min(finite_vals) + vmin_target
    return knots, vals, slopes


def V_at(knots, vals, slopes, x):
    for i in range(len(knots) - 1):
        if knots[i] <= x <= knots[i + 1]:
            if np.isfinite(knots[i]):
                return vals[i] + slopes[i] * (x - knots[i])
            return vals[i + 1] - slopes[i] * (knots[i + 1] - x)
    raise ValueError


def evaluate(knots, vals, slopes, b, m, deltas, Nu=5000):
    # insert b as a knot
    j = np.searchsorted(knots, b)
    Vb = V_at(knots, vals, slopes, b)
    kn = np.concatenate([knots[:j], [b], knots[j:]])
    vv = np.concatenate([vals[:j], [Vb], vals[j:]])
    sl = np.insert(np.asarray(slopes, float), j - 1, slopes[j - 1])  # piece [kn[i], kn[i+1]] has slope sl[i]
    Vmin = min(vv[i] for i in range(len(kn)) if np.isfinite(kn[i]))
    Zmu = 0.0
    Tmu = 0.0
    for i in range(len(kn) - 1):
        c = piece_power(m, kn[i], kn[i + 1], vv[i], vv[i + 1], sl[i])
        Zmu += c
        if kn[i] >= b:
            Tmu += c
    G = Tmu / Zmu
    umax = np.log((80.0 + 4 * m) / Vmin) + 1.0
    u = np.linspace(-60.0, umax, Nu)
    du = u[1] - u[0]
    s = np.exp(u)
    allp = [piece_laplace(s, kn[i], kn[i + 1], vv[i], vv[i + 1], sl[i], Vmin) for i in range(len(kn) - 1)]
    rightp = [allp[i] for i in range(len(kn) - 1) if kn[i] >= b]
    logZ = logsumexp(np.vstack(allp), axis=0)
    logT = logsumexp(np.vstack(rightp), axis=0)
    logg = np.minimum(logT - logZ, 0.0)
    logw = (m + 1) * u - s * Vmin - gammaln(m + 1) - np.log(Zmu) + logZ
    wu = np.exp(logw) * du
    wu[0] *= 0.5
    wu[-1] *= 0.5
    tot = np.sum(wu)
    out = []
    for d in deltas:
        lhs = np.sum(wu * np.exp(d * logg)) / tot
        rhs = (d * G ** (-1.0 / m) + 1 - d) ** (-m)
        out.append((d, G, lhs, rhs, tot - 1))
    return out


if __name__ == "__main__":
    deltas = [0.01, 0.1, 0.5, 0.9, 0.99]
    worst = (np.inf, None)
    nfail = 0
    ntot = 0
    maxerr = 0.0
    for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
        kind = rng.choice(["bounded", "half", "line"])
        R = random_V(kind)
        if R is None:
            continue
        knots, vals, slopes = R
        fin = [i for i in range(len(knots)) if np.isfinite(knots[i])]
        xs = knots[fin]
        i_min = fin[int(np.argmin(vals[fin]))]
        xstar = knots[i_min]
        hi = knots[-1]
        top = xstar + 3.0 if np.isinf(hi) else hi
        bs = [xstar + (top - xstar) * t for t in rng.uniform(0.001, 0.999, size=3)]
        ms = [0.1, 0.25, 0.5, 1, 2, 5, 20] if kind == "bounded" else [0.5, 1, 2, 5, 20]
        for b in bs:
            if not (knots[0] < b < knots[-1]):
                continue
            for m in ms:
                for (d, G, lhs, rhs, err) in evaluate(knots, vals, slopes, b, m, deltas):
                    ntot += 1
                    maxerr = max(maxerr, abs(err))
                    rel = (lhs - rhs) / rhs
                    if rel < worst[0]:
                        worst = (rel, (kind, list(np.round(knots, 4)), list(np.round(vals, 4)),
                                       list(np.round(slopes, 4)), round(b, 4), m, d, G, lhs, rhs, err))
                    if lhs < rhs * (1 - 1e-9) - 1e-14:
                        nfail += 1
                        print("FAIL", kind, knots, vals, slopes, b, m, d, G, lhs, rhs, err, flush=True)
    print("cases", ntot, "fails", nfail, "max normalization error", maxerr)
    print("worst relative margin", worst[0])
    print("worst case", worst[1])
