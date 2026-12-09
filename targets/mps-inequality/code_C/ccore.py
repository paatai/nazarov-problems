"""Constructor C numerical core: rho(Lambda, a) = int_I |sum_j a_j e(lambda_j t)| dt / sum_j |a_j|/j.

- smoothed objective with analytic gradients in (Re a, Im a) and in lambda (chain rule to any parametrisation);
- fixed-Lambda multi-start coefficient optimisation (L-BFGS), and joint optimisation over structured Lambda;
- final evaluation by Gauss-Legendre on panels graded toward the local minima of |f| (copied from the paper's core.py).
Run everything with OMP_NUM_THREADS<=2 and nice 10.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize

_GL = {}


def gl(M):
    if M not in _GL:
        x, w = leggauss(M)
        _GL[M] = (x / 2.0, w / 2.0)
    return _GL[M]


def comp_gl(nodes, panels):
    x, w = leggauss(nodes)
    e = np.linspace(-0.5, 0.5, panels + 1)
    t = ((e[:-1] + e[1:]) / 2)[:, None] + ((e[1:] - e[:-1]) / 2)[:, None] * x[None, :]
    ww = ((e[1:] - e[:-1]) / 2)[:, None] * w[None, :]
    return t.ravel(), ww.ravel()


def W(a):
    a = np.asarray(a)
    return float(np.sum(np.abs(a) / np.arange(1, len(a) + 1)))


def evalf(lam, a, t, chunk=4096):
    lam = np.asarray(lam, float)
    c = 0.5 * (lam.max() + lam.min())
    out = np.empty(len(t), complex)
    for s in range(0, len(t), chunk):
        out[s:s + chunk] = np.exp(2j * np.pi * np.outer(t[s:s + chunk], lam - c)) @ a
    return out


def l1_comp(lam, a, per_unit=6, nodes=24):
    lam = np.asarray(lam, float)
    panels = int(np.ceil(per_unit * (lam.max() - lam.min()))) + 16
    t, w = comp_gl(nodes, panels)
    return float(w @ np.abs(evalf(lam, a, t)))


def breakpoints(lam, a):
    from scipy.optimize import minimize_scalar
    lam = np.asarray(lam, float)
    c = 0.5 * (lam.max() + lam.min())
    K = int(64 * max(lam.max() - lam.min(), 1.0)) + 1024
    t = np.linspace(-0.5, 0.5, K + 1)
    v = np.abs(evalf(lam, a, t)) ** 2
    idx = np.where((v[1:-1] <= v[:-2]) & (v[1:-1] <= v[2:]))[0] + 1
    lc = lam - c
    f2 = lambda s: float(np.abs(np.exp(2j * np.pi * lc * s) @ a) ** 2)
    pts = [minimize_scalar(f2, bounds=(t[i - 1], t[i + 1]), method="bounded", options={"xatol": 1e-14}).x for i in idx]
    return np.unique(np.concatenate([[-0.5], pts, [0.5]]))


def l1_graded(lam, a, nodes=20, q=0.25, levels=14):
    """int_I |f| on panels graded geometrically toward every local minimum of |f| (kinks of |f| sit at zeros of f)."""
    lam = np.asarray(lam, float)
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
    return float(w @ np.abs(evalf(lam, a, t)))


def rho_exact(lam, a, graded=True):
    lam = np.asarray(lam, float)
    o = np.argsort(lam)
    lam, a = lam[o], np.asarray(a, complex)[o]
    L = l1_graded(lam, a) if graded else l1_comp(lam, a)
    return L / W(a)


def check_sep(lam, d=1.0, tol=1e-9):
    return bool(np.all(np.diff(np.sort(lam)) >= d - tol))


# ----------------------------------------------------------------------------------------------------------
# smoothed objective
# ----------------------------------------------------------------------------------------------------------
class Obj:
    """rho_eps(a, lam) = sum_k w_k sqrt(|f(t_k)|^2+eps^2) / sum_j sqrt(|a_j|^2+eps_a^2)/j  on fixed GL nodes."""

    def __init__(self, N, span_max, M=None, eps=1e-4, eps_a=1e-9):
        self.N = N
        self.M = M or int(3.0 * span_max + 256)
        self.t, self.w = gl(self.M)
        self.eps, self.eps_a = eps, eps_a
        self.jw = 1.0 / np.arange(1, N + 1)

    def val_grad(self, lam, x, y, need_lam=False):
        lam = np.asarray(lam, float)
        c = 0.5 * (lam.max() + lam.min())
        E = np.exp(2j * np.pi * np.outer(self.t, lam - c))
        a = x + 1j * y
        p = E @ a
        phi = np.sqrt(p.real ** 2 + p.imag ** 2 + self.eps ** 2)
        Phi = float(self.w @ phi)
        u = self.w * np.conj(p) / phi
        G = u @ E
        mod = np.sqrt(x ** 2 + y ** 2 + self.eps_a ** 2)
        Wv = float(np.sum(self.jw * mod))
        R = Phi / Wv
        gx = (G.real * Wv - Phi * self.jw * x / mod) / Wv ** 2
        gy = (-G.imag * Wv - Phi * self.jw * y / mod) / Wv ** 2
        if not need_lam:
            return R, gx, gy, None
        dlam = ((u * (2j * np.pi * self.t)) @ E * a).real / Wv
        return R, gx, gy, dlam


def opt_coeffs(lam, a0, obj=None, eps_seq=(1e-3, 1e-5), maxiter=4000):
    lam = np.asarray(lam, float)
    N = len(lam)
    obj = obj or Obj(N, lam.max() - lam.min())
    a = np.asarray(a0, complex).copy()
    a = a / W(a)
    for eps in eps_seq:
        obj.eps = eps * (np.sum(np.abs(a)) / np.sqrt(N))

        def fg(v):
            R, gx, gy, _ = obj.val_grad(lam, v[:N], v[N:])
            return R, np.concatenate([gx, gy])

        res = minimize(fg, np.concatenate([a.real, a.imag]), jac=True, method="L-BFGS-B",
                       options={"maxiter": maxiter, "maxfun": 2 * maxiter})
        a = res.x[:N] + 1j * res.x[N:]
        a = a / W(a)
    return a


def hardy_profile(N):
    """coefficients of G^2, G = sum_{k<n} (k+1)^{-1/2} z^k, truncated/padded to length N (rank-indexed)."""
    n = (N + 1) // 2 + 1
    x = 1.0 / np.sqrt(np.arange(1, n + 1))
    c = np.convolve(x, x)[:N]
    return c


def starts(lam, rng, nrand=2):
    N = len(lam)
    h = hardy_profile(N)
    out = [("ones", np.ones(N, complex)), ("hardy", h.astype(complex)),
           ("alt", h * (-1.0) ** np.arange(N))]
    for r in range(nrand):
        out.append(("rand%d" % r, h * np.exp(2j * np.pi * rng.random(N))))
    for r in range(nrand):
        tau = rng.uniform(-0.5, 0.5)
        out.append(("trans%d" % r, h * np.exp(2j * np.pi * tau * lam)))
    return out


def best_fixed(lam, rng=None, nrand=2, eps_seq=(1e-3, 1e-5), verbose=False, extra=()):
    rng = rng or np.random.default_rng(0)
    lam = np.sort(np.asarray(lam, float))
    obj = Obj(len(lam), lam.max() - lam.min())
    best = (np.inf, None, None)
    for name, a0 in list(starts(lam, rng, nrand)) + list(extra):
        a = opt_coeffs(lam, a0, obj, eps_seq)
        r = rho_exact(lam, a, graded=False)
        if verbose:
            print("   start %-7s rho=%.5f" % (name, r), flush=True)
        if r < best[0]:
            best = (r, a, name)
    return best


# ----------------------------------------------------------------------------------------------------------
# joint optimisation: lam = lam_of(params) with Jacobian (sparse via block labels)
# ----------------------------------------------------------------------------------------------------------
def opt_joint(lam_of, dlam_T, p0, bounds_p, a0, span_max, eps_seq=(1e-3, 1e-5), maxiter=3000, M=None):
    """lam_of(p) -> lam (sorted, rank order fixed); dlam_T(p, g) -> J^T g (gradient wrt p from gradient wrt lam)."""
    p = np.asarray(p0, float).copy()
    N = len(lam_of(p))
    obj = Obj(N, span_max, M=M)
    a = np.asarray(a0, complex).copy()
    a = a / W(a)
    P = len(p)
    for eps in eps_seq:
        obj.eps = eps * (np.sum(np.abs(a)) / np.sqrt(N))

        def fg(v):
            pp = v[:P]
            x, y = v[P:P + N], v[P + N:]
            R, gx, gy, dl = obj.val_grad(lam_of(pp), x, y, need_lam=True)
            return R, np.concatenate([dlam_T(pp, dl), gx, gy])

        v0 = np.concatenate([p, a.real, a.imag])
        bnds = list(bounds_p) + [(None, None)] * (2 * N)
        res = minimize(fg, v0, jac=True, method="L-BFGS-B", bounds=bnds,
                       options={"maxiter": maxiter, "maxfun": 2 * maxiter})
        p = res.x[:P]
        a = res.x[P:P + N] + 1j * res.x[P + N:]
        a = a / W(a)
    return p, a


# gaps parametrisation: lam_1 = 0, lam_{j+1} = lam_j + g_j
def lam_from_gaps(g):
    return np.concatenate([[0.0], np.cumsum(g)])


def gaps_T(g, dl):
    return np.cumsum(dl[::-1])[::-1][1:]


# block-twist parametrisation: lam = base + theta[label]
def make_block_param(base, labels):
    base = np.asarray(base, float)
    labels = np.asarray(labels, int)
    K = labels.max() + 1

    def lam_of(th):
        return base + th[labels]

    def dT(th, dl):
        return np.bincount(labels, weights=dl, minlength=K)

    return lam_of, dT, K


def twist_bounds_blocks(base, labels, lo=0.0, hi=1.0):
    """box bounds for block twists; separation enforced afterwards by check (junction gaps >= 2 by construction)."""
    K = int(np.max(labels)) + 1
    return [(lo, hi)] * K
