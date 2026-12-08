# Hostile audit, N077: direct simulation (evidence only) of X_r = int Delta h(z/r) (log|F^(z)| + gamma/2) dm(z) for
# h = (1-|z|^2)_+^3/12 (Delta h = (1-s)(3s-1), G = 1). Checks Var X_r / r^2 against the exact V_r/r^2 (eta_budget.py),
# extensivity of kappa_3, kappa_4, and the ratio log E e^{lambda X_r} / (lambda^2 Var/2) at moderate lambda.
# Midpoint rule on a grid of spacing 0.1 (discretization changes X_r slightly; ratios use the empirical variance of the same variable).
# Single-threaded; run: OMP_NUM_THREADS=1 python3 gef_sim.py
import math
import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(2026)
EG = 0.5772156649015329
exact = {2: 0.13877, 3: 0.23235, 5: 0.31901, 8: float("nan"), 10: 0.37261}


def basis(z, nterms):
    n = np.arange(nterms)[:, None]
    logmod = n * np.log(np.abs(z)[None, :] + 1e-300) - 0.5 * gammaln(n + 1) - 0.5 * np.abs(z)[None, :] ** 2
    return np.exp(logmod + 1j * n * np.angle(z)[None, :])


def simulate(r, nsamp, hgrid=0.1, batch=250):
    m = int(math.ceil(r / hgrid))
    c = (np.arange(-m, m) + 0.5) * hgrid
    X, Y = np.meshgrid(c, c, indexing="ij")
    z = (X + 1j * Y).ravel()
    s = np.abs(z) ** 2 / r**2
    keep = s < 1
    z, s = z[keep], s[keep]
    wts = (1 - s) * (3 * s - 1) * hgrid**2
    nterms = int((r + 8) ** 2) + 10
    B = basis(z, nterms)
    out = []
    for _ in range(nsamp // batch):
        zeta = (rng.standard_normal((batch, nterms)) + 1j * rng.standard_normal((batch, nterms))) / math.sqrt(2)
        Fh = zeta @ B
        out.append((np.log(np.abs(Fh)) + EG / 2) @ wts)
    return np.concatenate(out)


def cumulants(x):
    m = x.mean()
    d = x - m
    k2 = np.mean(d**2)
    k3 = np.mean(d**3)
    k4 = np.mean(d**4) - 3 * k2**2
    return m, k2, k3, k4


if __name__ == "__main__":
    import sys
    runs = [(2, 100000), (3, 100000), (5, 40000)] if len(sys.argv) == 1 else [tuple(map(int, a.split(":"))) for a in sys.argv[1:]]
    for r, ns in runs:
        x = simulate(r, ns, batch=100 if r >= 8 else 250)
        m, k2, k3, k4 = cumulants(x)
        groups = np.array_split(x, 10)
        cg = np.array([cumulants(g) for g in groups])
        se = cg.std(0, ddof=1) / math.sqrt(10)
        print("r=%d N=%d: mean=%+.4f(%.4f)  Var/r^2=%.4f(%.4f) [exact V_r/r^2=%.4f]  k3/r^2=%+.4f(%.4f)  k4/r^2=%+.4f(%.4f)"
              % (r, ns, m, se[0], k2 / r**2, se[1] / r**2, exact[r], k3 / r**2, se[2] / r**2, k4 / r**2, se[3] / r**2))
        for lam in [0.1, 0.2, 0.4]:
            f = lambda v: np.log(np.mean(np.exp(lam * (v - v.mean())))) / (lam**2 * np.var(v) / 2)
            rat = f(x)
            rs = np.array([f(g) for g in groups])
            print("     lambda=%.1f: log E e^{lambda(X-EX)} / (lambda^2 Var/2) = %.4f (se %.4f)   [lambda^2 Var/2 = %.3f]"
                  % (lam, rat, rs.std(ddof=1) / math.sqrt(10), lam**2 * k2 / 2))
