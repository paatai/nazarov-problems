"""Numerical core for the MPS inequality at Delta = 1.

R(lam, a) = int_{-1/2}^{1/2} |sum_j a_j e^{2 pi i lam_j t}| dt / sum_j |a_j|/j,
with lam increasing and 1-separated (j = 1..N indexes lam in increasing order).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

_GL = {}


def gl_nodes(M):
    """Gauss-Legendre nodes/weights on [-1/2, 1/2]."""
    if M not in _GL:
        x, w = leggauss(M)
        _GL[M] = (x / 2.0, w / 2.0)
    return _GL[M]


def composite_nodes(M, panels):
    """Composite Gauss-Legendre: `panels` equal panels with M nodes each on [-1/2,1/2]."""
    x, w = leggauss(M)
    edges = np.linspace(-0.5, 0.5, panels + 1)
    xs, ws = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        xs.append((a + b) / 2 + (b - a) / 2 * x)
        ws.append((b - a) / 2 * w)
    return np.concatenate(xs), np.concatenate(ws)


def default_M(lam):
    span = float(np.max(np.abs(lam))) if len(lam) else 1.0
    return int(8 * span + 200)


def evalp(lam, a, t):
    E = np.exp(2j * np.pi * np.outer(t, lam))
    return E @ a


def l1norm(lam, a, M=None, panels=None):
    lam = np.asarray(lam, float)
    a = np.asarray(a, complex)
    if panels is None:
        M = M or default_M(lam)
        t, w = gl_nodes(M)
    else:
        t, w = composite_nodes(M or 32, panels)
    return float(w @ np.abs(evalp(lam, a, t)))


def l1norm_acc(lam, a, per_unit=8, nodes=32, chunk=8192):
    """Composite GL with ~per_unit panels per unit of frequency span, evaluated in chunks.

    Use when |f| has many kinks (e.g. real-symmetric polynomials), where plain GL converges only like M^-2.
    """
    lam = np.asarray(lam, float)
    a = np.asarray(a, complex)
    lam = lam - 0.5 * (lam.max() + lam.min())
    panels = int(np.ceil(per_unit * (lam.max() - lam.min()))) + 16
    t, w = composite_nodes(nodes, panels)
    total = 0.0
    for s in range(0, len(t), chunk):
        total += float(w[s:s + chunk] @ np.abs(evalp(lam, a, t[s:s + chunk])))
    return total


def breakpoints(lam, a, chunk=8192):
    """-1/2, the local minima of |f|^2 on I (located to ~1e-11), and 1/2.

    Kinks of |f| sit at zeros of f, and near-kinks at small local minima of |f|, so every candidate is a local minimum
    of |f|^2.  The sampling step is 1/64 of the shortest period present.
    """
    from scipy.optimize import minimize_scalar
    lam = np.asarray(lam, float)
    a = np.asarray(a, complex)
    lam = lam - 0.5 * (lam.max() + lam.min())
    K = int(64 * max(lam.max() - lam.min(), 1.0)) + 1024
    t = np.linspace(-0.5, 0.5, K + 1)
    v = np.concatenate([np.abs(evalp(lam, a, t[s:s + chunk])) ** 2 for s in range(0, len(t), chunk)])
    idx = np.where((v[1:-1] <= v[:-2]) & (v[1:-1] <= v[2:]))[0] + 1
    f2 = lambda s: float(np.abs(np.exp(2j * np.pi * lam * s) @ a) ** 2)
    pts = [minimize_scalar(f2, bounds=(t[i - 1], t[i + 1]), method="bounded", options={"xatol": 1e-14}).x
           for i in idx]
    return np.unique(np.concatenate([[-0.5], pts, [0.5]]))


def l1norm_graded(lam, a, nodes=20, q=0.25, levels=14, bps=None, chunk=8192):
    """int_I |f| by Gauss-Legendre on panels graded geometrically (ratio q) toward every breakpoint.

    Each interval between consecutive breakpoints is halved, and each half is cut into the panels
    [u + h q^(k+1), u + h q^k], k < levels, and [u, u + h q^levels], where u is the breakpoint end and h the half-length.
    Comparing nodes=10 with nodes=20 gives an error estimate.
    """
    lam = np.asarray(lam, float)
    a = np.asarray(a, complex)
    c = 0.5 * (lam.max() + lam.min())
    if bps is None:
        bps = breakpoints(lam, a)
    x, wq = leggauss(nodes)
    rel = np.concatenate([[1.0], q ** np.arange(1, levels + 1), [0.0]])
    ts, ws = [], []
    for u, v in zip(bps[:-1], bps[1:]):
        h = 0.5 * (v - u)
        for end, sgn in ((u, 1.0), (v, -1.0)):
            e = end + sgn * h * rel
            lo, hi = np.minimum(e[:-1], e[1:]), np.maximum(e[:-1], e[1:])
            ts.append((0.5 * (lo + hi))[:, None] + (0.5 * (hi - lo))[:, None] * x[None, :])
            ws.append((0.5 * (hi - lo))[:, None] * wq[None, :])
    t = np.concatenate([z.ravel() for z in ts])
    w = np.concatenate([z.ravel() for z in ws])
    lam = lam - c
    total = 0.0
    for s in range(0, len(t), chunk):
        total += float(w[s:s + chunk] @ np.abs(evalp(lam, a, t[s:s + chunk])))
    return total


def mps_sum(a):
    a = np.asarray(a)
    j = np.arange(1, len(a) + 1)
    return float(np.sum(np.abs(a) / j))


def mps_sum_two_sided(a):
    a = np.asarray(a)
    N = len(a)
    j = np.arange(1, N + 1)
    return float(np.sum(np.abs(a) * np.maximum(1.0 / j, 1.0 / (N + 1 - j))))


def ratio(lam, a, M=None, panels=None):
    order = np.argsort(lam)
    lam = np.asarray(lam)[order]
    a = np.asarray(a)[order]
    return l1norm(lam, a, M, panels) / mps_sum(a)


def check_sep(lam, tol=1e-12):
    lam = np.sort(np.asarray(lam, float))
    return bool(np.all(np.diff(lam) >= 1 - tol))


# ---------------------------------------------------------------------------
# Inner problem: for fixed lam, minimise ||p||_1 / sum |a_j|/j over complex a.
# Alternating scheme: for fixed unimodular b solve the SOCP
#   min sum_k w_k |p(t_k)|  s.t.  Re sum_j conj(b_j) a_j / j = 1,
# then update b_j = a_j/|a_j|.  Each step does not increase the ratio.
# ---------------------------------------------------------------------------

def best_coeffs(lam, M=None, b0=None, iters=30, real=False, verbose=False, solver=None):
    import cvxpy as cp
    lam = np.sort(np.asarray(lam, float))
    N = len(lam)
    M = M or default_M(lam)
    t, w = gl_nodes(M)
    C = np.cos(2 * np.pi * np.outer(t, lam))
    S = np.sin(2 * np.pi * np.outer(t, lam))
    jw = 1.0 / np.arange(1, N + 1)
    if b0 is None:
        b = np.ones(N, complex)
    else:
        b = np.asarray(b0, complex)
        b = b / np.abs(b)
    x = cp.Variable(N)
    y = cp.Variable(N) if not real else None
    br = cp.Parameter(N)
    bi = cp.Parameter(N)
    if real:
        pre = C @ x
        pim = S @ x
        cons = [cp.sum(cp.multiply(jw, cp.multiply(br, x))) == 1]
    else:
        pre = C @ x - S @ y
        pim = S @ x + C @ y
        cons = [cp.sum(cp.multiply(jw, cp.multiply(br, x) + cp.multiply(bi, y))) == 1]
    obj = cp.Minimize(w @ cp.norm(cp.vstack([pre, pim]), 2, axis=0))
    prob = cp.Problem(obj, cons)
    best = (np.inf, None)
    for it in range(iters):
        if real:
            b = np.sign(b.real) + (b.real == 0)
        br.value = b.real.copy()
        bi.value = b.imag.copy()
        prob.solve(solver=solver or cp.CLARABEL)
        a = x.value + (1j * y.value if not real else 0)
        r = l1norm(lam, a, M) / mps_sum(a)
        if verbose:
            print(it, r)
        if r < best[0] - 1e-12:
            best = (r, a.copy())
        else:
            break
        nb = np.where(np.abs(a) > 1e-9 * np.max(np.abs(a)), a / np.maximum(np.abs(a), 1e-300), b)
        if np.allclose(nb, b):
            break
        b = nb
    return best


# ---------------------------------------------------------------------------
# Joint smooth optimisation over (gaps, a) with L-BFGS-B.
# lam_1 = 0, lam_{j+1} = lam_j + 1 + g_j, g_j in [0, gmax].
# ---------------------------------------------------------------------------

def lam_from_gaps(g):
    return np.concatenate([[0.0], np.cumsum(1.0 + g)])


def smooth_ratio_and_grad(params, N, t, w, eps=1e-4, eps_a=1e-8, fix_lam=None):
    if fix_lam is None:
        g = params[: N - 1]
        rest = params[N - 1:]
        lam = lam_from_gaps(g)
    else:
        lam = fix_lam
        rest = params
    x = rest[:N]
    y = rest[N: 2 * N]
    a = x + 1j * y
    E = np.exp(2j * np.pi * np.outer(t, lam))
    p = E @ a
    phi = np.sqrt(np.abs(p) ** 2 + eps ** 2)
    Phi = float(w @ phi)
    u = w * np.conj(p) / phi  # dPhi/dp = conj(p)/phi (as real-linear functional)
    G = u @ E  # sum_k u_k e_kj
    dx = G.real
    dy = -G.imag
    jw = 1.0 / np.arange(1, N + 1)
    mod = np.sqrt(x ** 2 + y ** 2 + eps_a ** 2)
    W = float(np.sum(jw * mod))
    dWx = jw * x / mod
    dWy = jw * y / mod
    R = Phi / W
    gx = (dx * W - Phi * dWx) / W ** 2
    gy = (dy * W - Phi * dWy) / W ** 2
    if fix_lam is None:
        dlam = (u @ (E * (2j * np.pi * t)[:, None]) * a).real
        dlamR = dlam / W
        # lam_i = sum_{j<i} (1+g_j): dR/dg_j = sum_{i>j} dR/dlam_i
        dg = np.cumsum(dlamR[::-1])[::-1][1:]
        grad = np.concatenate([dg, gx, gy])
    else:
        grad = np.concatenate([gx, gy])
    return R, grad


def optimize_joint(N, g0=None, a0=None, gmax=3.0, M=None, eps=1e-4, maxiter=3000, seed=None,
                   fix_lam=None, gmin=0.0):
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed)
    if fix_lam is None:
        if g0 is None:
            g0 = rng.uniform(0, 1, N - 1)
        lam0 = lam_from_gaps(g0)
    else:
        lam0 = np.asarray(fix_lam, float)
    if a0 is None:
        a0 = rng.normal(size=N) + 1j * rng.normal(size=N)
    M = M or int(8 * (lam0[-1] + gmax * N) + 200)
    t, w = gl_nodes(M)
    if fix_lam is None:
        x0 = np.concatenate([g0, a0.real, a0.imag])
        bounds = [(gmin, gmax)] * (N - 1) + [(None, None)] * (2 * N)
    else:
        x0 = np.concatenate([a0.real, a0.imag])
        bounds = None
    res = minimize(smooth_ratio_and_grad, x0, args=(N, t, w, eps, 1e-8, fix_lam), jac=True,
                   method="L-BFGS-B", bounds=bounds, options={"maxiter": maxiter, "maxfun": 4 * maxiter})
    if fix_lam is None:
        g = res.x[: N - 1]
        rest = res.x[N - 1:]
        lam = lam_from_gaps(g)
    else:
        lam = lam0
        rest = res.x
    a = rest[:N] + 1j * rest[N:]
    return lam, a, res.fun
