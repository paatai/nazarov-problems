"""Hostile audit, two-point-bellman: independent numerics (evidence only), single core.

(a) Theorem A(i): maximise  R(f) = (E[(5/4) f_+^2 - |grad f|^2] - F_A(E f)) / E f^2  over f on {-1,1}^n (2-homogeneous,
    so sup R <= 0 is equivalent to the claimed inequality).  L-BFGS from many random / structured starts.
(b) L^1 normalisation check: min E|grad f| / E|f - Ef| over small cubes (smoothed abs), d_j f = (f - f o S_j)/2;
    BELP (as quoted by the source) says >= 2/pi = 0.6366; CLT says inf over all n <= sqrt(2/pi) = 0.7979.
(c) Theorem C(ii) sanity: for random relaxed pairs (f,G) (E[G_j|F_j] = E[d_j f|F_j], G_0 free with mean y) check
    E M(f,|G|) <= M(Ef, y) for two known (29)-supersolutions: M1 = x^2 - y^2 and M2 = Re (x+iy)^{3/2} (source Prop. 3.3).
    Also check the Theorem C(i) concatenation constraints on random pairs.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261207)


def cube(n):
    pts = ((np.arange(2 ** n)[:, None] >> np.arange(n)[None, :]) & 1) * -2 + 1  # +1 for bit 0, -1 for bit 1
    flips = [np.arange(2 ** n) ^ (1 << j) for j in range(n)]
    return pts, flips


def partials(f, flips):
    return np.stack([(f - f[F]) / 2.0 for F in flips])  # shape (n, 2^n)


# ---------------- (a) Theorem A(i) ----------------
def FA(x):
    return 3 * max(x, 0.0) ** 2 + 0.5 * min(x, 0.0) ** 2


def R_and_grad(f, flips):
    N = f.size
    P = partials(f, flips)
    g2 = (P ** 2).sum(0)
    pos = np.maximum(f, 0)
    x = f.mean()
    lhs = (1.25 * pos ** 2 - g2).mean()
    E2 = (f ** 2).mean()
    num = lhs - FA(x)
    # gradients wrt f
    dlhs = 2.5 * pos / N
    dD = np.zeros(N)
    for F in flips:
        dD += (f - f[F])
    dD /= N  # d/df of E|grad f|^2
    dlhs -= dD
    dFA = (6 * max(x, 0) + 1.0 * min(x, 0)) / N
    dnum = dlhs - dFA
    dE2 = 2 * f / N
    R = num / E2
    dR = (dnum * E2 - num * dE2) / E2 ** 2
    return -R, -dR


def theorem_A(nmax=7, starts=40):
    worst_all = -np.inf
    for n in range(1, nmax + 1):
        pts, flips = cube(n)
        best = -np.inf
        for s in range(starts):
            kind = s % 4
            if kind == 0:
                f0 = rng.standard_normal(2 ** n)
            elif kind == 1:  # mean shifted
                f0 = rng.standard_normal(2 ** n) + rng.uniform(-3, 3)
            elif kind == 2:  # sparse spike plus constant
                f0 = np.full(2 ** n, rng.uniform(-1, 1))
                f0[rng.integers(0, 2 ** n, size=max(1, 2 ** n // 8))] += rng.uniform(1, 5)
            else:  # low degree
                c = rng.standard_normal(n)
                f0 = rng.uniform(-1, 1) + pts @ c + 0.5 * rng.standard_normal() * pts[:, 0] * pts[:, min(1, n - 1)]
            res = minimize(R_and_grad, f0, args=(flips,), jac=True, method="L-BFGS-B",
                           options={"maxiter": 5000, "gtol": 1e-12, "ftol": 1e-15})
            best = max(best, -res.fun)
        worst_all = max(worst_all, best)
        print(f"(a) n={n}: sup over trials of (LHS - F_A(Ef))/E f^2 = {best:.6f}  (claimed <= 0)")
    return worst_all


# ---------------- (b) L^1 ratio ----------------
def l1_ratio(f, flips, eps):
    P = partials(f, flips)
    g = np.sqrt((P ** 2).sum(0) + eps ** 2)
    c = f - f.mean()
    a = np.sqrt(c ** 2 + eps ** 2)
    return g.mean() / a.mean()


def l1_check(nmax=6, starts=30):
    from scipy.optimize import minimize as mz
    for n in range(1, nmax + 1):
        pts, flips = cube(n)
        best = np.inf
        for s in range(starts):
            f0 = rng.standard_normal(2 ** n) if s % 2 else np.sign(pts @ rng.standard_normal(n) + 0.01)
            f = f0.copy()
            for eps in (1e-1, 1e-2, 1e-3):
                res = mz(lambda v: l1_ratio(v, flips, eps), f, method="Powell",
                         options={"maxiter": 20000, "xtol": 1e-9, "ftol": 1e-12})
                f = res.x
            best = min(best, l1_ratio(f, flips, 0.0))
        maj = None
        if n % 2 == 1:
            m = np.sign(pts.sum(1))
            maj = l1_ratio(m.astype(float), flips, 0.0)
        print(f"(b) n={n}: min E|grad f|/E|f-Ef| over trials ~ {best:.5f}"
              + (f"; majority {maj:.5f}" if maj is not None else "")
              + f"  [2/pi = {2/np.pi:.5f}, sqrt(2/pi) = {np.sqrt(2/np.pi):.5f}]")


# ---------------- (c) Theorem C sanity ----------------
def cond_exp(h, n, j):
    """E[h | F_j], F_j = sigma(x_1..x_j); coordinate i <-> bit i of the index (x_i = +1 for bit 0)."""
    if j == n:
        return h.copy()
    idx = np.arange(2 ** n)
    low = idx & ((1 << j) - 1)  # bits 0..j-1 determine x_1..x_j
    out = np.zeros_like(h)
    sums = np.bincount(low, weights=h, minlength=2 ** j)
    cnt = np.bincount(low, minlength=2 ** j)
    out = (sums / cnt)[low]
    return out


def random_relaxed(n, x, y, scale=1.0):
    pts, flips = cube(n)
    f = x + scale * rng.standard_normal(2 ** n)
    f = f - f.mean() + x
    P = partials(f, flips)
    G = [np.full(2 ** n, y) + scale * (rng.standard_normal(2 ** n) - 0)]  # G_0, mean adjusted below
    G[0] = G[0] - G[0].mean() + y
    for j in range(1, n + 1):
        h = scale * rng.standard_normal(2 ** n)
        H = h - cond_exp(h, n, j)  # orthogonal to L^2(F_j)
        G.append(P[j - 1] + H)
    return f, np.stack(G)


def check_constraints(f, G, n, tol=1e-10):
    pts, flips = cube(n)
    P = partials(f, flips)
    err = 0.0
    for j in range(1, n + 1):
        err = max(err, np.abs(cond_exp(G[j], n, j) - cond_exp(P[j - 1], n, j)).max())
    return err


def M1(x, y):
    return x ** 2 - y ** 2


def M2(x, y):
    z = (x + 1j * y) ** 1.5  # principal branch; y >= 0 so arg in [0, pi]
    return z.real


def theorem_C(trials=400, nmax=5):
    worst = {"M1": -np.inf, "M2": -np.inf}
    maxerr = 0.0
    for t in range(trials):
        n = int(rng.integers(1, nmax + 1))
        x = rng.uniform(-2, 2)
        y = abs(rng.uniform(0, 2))
        f, G = random_relaxed(n, x, y, scale=rng.uniform(0.05, 2))
        maxerr = max(maxerr, check_constraints(f, G, n))
        normG = np.sqrt((G ** 2).sum(0))
        for name, M in (("M1", M1), ("M2", M2)):
            gap = M(f, normG).mean() - M(x, y)
            worst[name] = max(worst[name], gap)
    print(f"(c) relaxed-pair constraint residual max = {maxerr:.2e}; max of E M(f,|G|) - M(Ef,EG_0): "
          f"M1 = {worst['M1']:.3e}, M2 = Re(x+iy)^1.5: {worst['M2']:.3e}  (Theorem C(ii) predicts <= 0)")
    # concatenation (Theorem C(i)) on random pairs
    cerr = 0.0
    for t in range(200):
        n = int(rng.integers(1, 4))
        x, a, b = rng.uniform(-2, 2, size=3)
        y = rng.uniform(0, 2)
        yp, ym = np.hypot(a, y + b), np.hypot(a, y - b)
        fp, Gp = random_relaxed(n, x + a, yp)
        fm, Gm = random_relaxed(n, x - a, ym)
        # big cube: first coordinate eps (bit 0), then z (bits 1..n); x_1 = +1 for bit 0 = 0
        N = 2 ** (n + 1)
        idx = np.arange(N)
        eps = np.where(idx & 1, -1, 1)
        z = idx >> 1
        f = np.where(eps == 1, fp[z], fm[z])
        G0e = np.where(eps == 1, Gp[0][z], Gm[0][z])
        ye = np.where(eps == 1, yp, ym)
        G = [G0e / ye * (y + eps * b), G0e / ye * (eps * a)]
        for i in range(1, n + 1):
            G.append(np.where(eps == 1, Gp[i][z], Gm[i][z]))
        G = np.stack(G)
        cerr = max(cerr, check_constraints(f, G, n + 1), abs(f.mean() - x), abs(G[0].mean() - y))
        nb = np.sqrt((G ** 2).sum(0))
        ns = np.where(eps == 1, np.sqrt((Gp ** 2).sum(0))[z], np.sqrt((Gm ** 2).sum(0))[z])
        cerr = max(cerr, np.abs(nb - ns).max())
    print(f"(c) concatenation: max residual over 200 random concatenations (constraints, means, |G| identity) = {cerr:.2e}")


if __name__ == "__main__":
    wa = theorem_A(nmax=7, starts=40)
    print(f"(a) overall sup = {wa:.6f}")
    l1_check(nmax=5, starts=16)
    theorem_C()
