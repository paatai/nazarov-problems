"""Hostile audit: adversarial (optimizer-driven) search for counterexamples to Lemma M' (constructor_A §5). Evidence only.

Lemma M'. m > 0, V > 0 convex on K = (alpha, beta), int_K V^{-(m+1)} < inf, b in K with V nondecreasing on (b, beta).
nu_s ~ e^{-sV} on K, G_s = nu_s((b, beta)), pi(ds) = s^m Z(s) ds / (Gamma(m+1) Z_mu), Z(s) = int_K e^{-sV},
G = int G_s pi(ds) = mu((b, beta)), mu ~ V^{-(m+1)}.  Claim: LHS := int G_s^delta pi(ds) >= RHS := (delta G^{-1/m} + 1 - delta)^{-m}.

Independent implementation (not derived from code_A): V is continuous convex piecewise linear, b = 0 is a knot; the
x-integrals are in closed form; the s-integral is a trapezoid rule in u = log s on an adaptive range, in log space.
Objective: rel = (LHS - RHS) / (1 - RHS) (scale-free; 0 at the model V = 1 + x/m on (0, inf)).
Usage: python3 attack_M2.py SEED NSTARTS
"""
import sys
import numpy as np
from scipy.special import gammaln, logsumexp
from scipy.optimize import minimize

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
NSTARTS = int(sys.argv[2]) if len(sys.argv) > 2 else 40


def log_piece_exp(s, p, q, Vp, Vq):
    """log int_p^q exp(-s V) dx for affine V on [p, q]; p = -inf or q = inf allowed (then V -> inf there)."""
    if np.isinf(q):
        sl = Vq  # convention: Vq holds the slope when q = inf
        return -s * Vp - np.log(s * sl)
    if np.isinf(p):
        sl = Vp  # convention: Vp holds |slope| when p = -inf
        return -s * Vq - np.log(s * sl)
    lo, hi = min(Vp, Vq), max(Vp, Vq)
    d = hi - lo
    t = s * d
    out = np.log(q - p) - s * lo
    big = t > 1e-12
    out = out + np.where(big, np.log(-np.expm1(-np.where(big, t, 1.0))) - np.log(np.where(big, t, 1.0)), -t / 2)
    return out


def piece_pow(m, p, q, Vp, Vq):
    if np.isinf(q):
        return Vp ** (-m) / (m * Vq)
    if np.isinf(p):
        return Vq ** (-m) / (m * Vp)
    if abs(Vq - Vp) <= 1e-12 * Vp:
        return (q - p) * Vp ** (-(m + 1))
    return (q - p) * (Vp ** (-m) - Vq ** (-m)) / (m * (Vq - Vp))


def build(theta, nl, nr, left_inf, right_inf):
    """Decode parameters into pieces [(p, q, Vp, Vq, is_right)], with b = 0 a knot.
    Right of 0: slopes c_1 <= c_2 <= ..., c_1 >= 0 (V nondecreasing). Left of 0: slopes d_1 >= d_2 >= ... going left,
    d_1 <= c_1 (convexity at 0); V(0) = exp(theta[0])."""
    k = 0
    v0 = np.exp(theta[k]); k += 1
    c = []
    cur = np.exp(theta[k]) - 1e-9 if theta[k] > -30 else 0.0; k += 1
    cur = max(cur, 0.0)
    c.append(cur)
    for _ in range(nr - 1):
        cur = cur + np.exp(theta[k]); k += 1
        c.append(cur)
    rlen = []
    for _ in range(nr - (1 if right_inf else 0)):
        rlen.append(np.exp(theta[k])); k += 1
    d = []
    cur = c[0] - np.exp(theta[k]) * (1 + abs(c[0])); k += 1
    d.append(cur)
    for _ in range(nl - 1):
        cur = cur - np.exp(theta[k]); k += 1
        d.append(cur)
    llen = []
    for _ in range(nl - (1 if left_inf else 0)):
        llen.append(np.exp(theta[k])); k += 1
    pieces = []
    x, V = 0.0, v0
    for i in range(nr):
        if i == nr - 1 and right_inf:
            if c[i] <= 0:
                return None
            pieces.append((x, np.inf, V, c[i], True))
        else:
            x2, V2 = x + rlen[i], V + c[i] * rlen[i]
            pieces.append((x, x2, V, V2, True))
            x, V = x2, V2
    x, V = 0.0, v0
    for i in range(nl):
        if i == nl - 1 and left_inf:
            if d[i] >= 0:
                return None
            pieces.append((-np.inf, x, -d[i], V, False))
        else:
            x2, V2 = x - llen[i], V - d[i] * llen[i]
            if V2 <= 1e-9:
                return None
            pieces.append((x2, x, V2, V, False))
            x, V = x2, V2
    return pieces


def evaluate(pieces, m, delta, npts=6000):
    """Returns (1 - LHS, 1 - RHS, G, normalization error); both defects computed without cancellation."""
    Tmu = sum(piece_pow(m, p, q, Vp, Vq) for (p, q, Vp, Vq, r) in pieces if r)
    Lmu = sum(piece_pow(m, p, q, Vp, Vq) for (p, q, Vp, Vq, r) in pieces if not r)
    Zmu = Tmu + Lmu
    G = Tmu / Zmu
    logG = np.log1p(-Lmu / Zmu)
    fin = [Vp for (p, q, Vp, Vq, r) in pieces if np.isfinite(p)] + [Vq for (p, q, Vp, Vq, r) in pieces if np.isfinite(q)]
    Vmin = min(fin)
    umax = np.log((60.0 + 3 * m) / Vmin) + 2.0
    umin = -(50.0 / min(m, 1.0)) - 5.0
    u = np.linspace(umin, umax, npts)
    du = u[1] - u[0]
    s = np.exp(u)
    lp = [log_piece_exp(s, p, q, Vp, Vq) for (p, q, Vp, Vq, r) in pieces]
    lT = logsumexp(np.vstack([lp[i] for i in range(len(pieces)) if pieces[i][4]]), axis=0)
    lL = logsumexp(np.vstack([lp[i] for i in range(len(pieces)) if not pieces[i][4]]), axis=0)
    lZ = np.logaddexp(lT, lL)
    lg = -np.log1p(np.exp(lL - lT))  # log G_s
    lw = (m + 1) * u + lZ - gammaln(m + 1) - np.log(Zmu)
    w = np.exp(lw) * du
    w[0] *= 0.5
    w[-1] *= 0.5
    norm = w.sum()
    one_minus_lhs = np.sum(w * (-np.expm1(delta * lg))) / norm
    one_minus_rhs = -np.expm1(-m * np.log1p(delta * np.expm1(-logG / m)))
    return one_minus_lhs, one_minus_rhs, G, norm - 1.0


def objective(theta, cfg):
    nl, nr, left_inf, right_inf = cfg[:4]
    m = np.exp(theta[-2])
    delta = 1 / (1 + np.exp(-theta[-1]))
    if not (0.05 <= m <= 50 and 0.005 <= delta <= 0.995):
        return 10.0
    pcs = build(theta[:-2], nl, nr, left_inf, right_inf)
    if pcs is None:
        return 10.0
    try:
        dl, dr, G, err = evaluate(pcs, m, delta, npts=4000)
    except (FloatingPointError, ValueError, ZeroDivisionError):
        return 10.0
    if not np.isfinite(dl) or abs(err) > 1e-7 or not (1e-9 < G < 1 - 1e-9) or dr < 1e-6:
        return 10.0
    return 1.0 - dl / dr


def nparams(cfg):
    nl, nr, left_inf, right_inf = cfg[:4]
    return 1 + nr + (nr - (1 if right_inf else 0)) + nl + (nl - (1 if left_inf else 0)) + 2


if __name__ == "__main__":
    np.seterr(all="ignore")
    best = (np.inf, None)
    cfgs = [(nl, nr, li, ri) for nl in (1, 2, 3) for nr in (1, 2, 3) for li in (False, True) for ri in (False, True)]
    results = []
    for it in range(NSTARTS):
        cfg = cfgs[rng.integers(len(cfgs))]
        th0 = rng.normal(0, 1.5, size=nparams(cfg))
        th0[-2] = rng.uniform(np.log(0.1), np.log(20))
        th0[-1] = rng.normal(0, 2)
        f0 = objective(th0, cfg)
        if f0 >= 10:
            continue
        res = minimize(objective, th0, args=(cfg,), method="Nelder-Mead",
                       options={"maxiter": 3000, "maxfev": 3000, "xatol": 1e-7, "fatol": 1e-11})
        results.append((res.fun, cfg))
        if res.fun < best[0]:
            best = (res.fun, (cfg, res.x.copy()))
        print(f"start {it:3d} cfg={cfg} rel0={f0:+.3e} -> rel={res.fun:+.4e}", flush=True)
    fun, (cfg, th) = best
    pcs = build(th[:-2], *cfg)
    m = np.exp(th[-2]); delta = 1 / (1 + np.exp(-th[-1]))
    dl, dr, G, err = evaluate(pcs, m, delta, npts=40000)
    print("BEST rel", fun, "cfg", cfg, "m", m, "delta", delta)
    print("  pieces (p, q, V(p) or |slope|, V(q) or slope, right-of-b):")
    for pc in pcs:
        print("   ", tuple(float(np.round(v, 6)) if isinstance(v, float) else v for v in pc))
    print(f"  fine grid: 1-LHS={dl:.15e} 1-RHS={dr:.15e} G={G:.6e} norm_err={err:.2e} rel={1 - dl / dr:+.4e}")
    print("number of starts with rel < -1e-6:", sum(1 for r in results if r[0] < -1e-6), "of", len(results))
