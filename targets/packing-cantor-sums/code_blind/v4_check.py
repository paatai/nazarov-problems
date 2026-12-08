"""Evidence for V4: F(r) = int_I C_{nu_b}(r) r^{-s(b)} db stays bounded as r -> 0, and lies below the explicit
constant of blind_reconstruction.md V4.2.  nu_b = mu_a * (mu_b o S_{b^m}^{-1}).

C_{nu_b}(r) is bracketed by a level-(L, L') discretisation: C_disc(r - eps) <= C <= C_disc(r + eps),
eps = a^L + b^m b^L'.  Integral over b by the midpoint rule on a grid (evidence only).
Also checks Lemma T (monotonicity of g) on random digit strings.
"""
import numpy as np


def atoms(c, n, scale=1.0):
    pts = np.zeros(1)
    for j in range(n):
        pts = np.concatenate([pts, pts + scale * (1 - c) * c ** j])
    return pts


def corr_disc(T, r):
    lo = np.searchsorted(T, T - r, side="left")
    hi = np.searchsorted(T, T + r, side="right")
    return float(np.sum(hi - lo)) / T.size ** 2


def explicit_bound(a, b1, b2, m):
    d = lambda x: np.log(2) / np.log(1 / x)
    s2 = d(a) + d(b2)
    c1 = (1 - 2 * a) / 2
    c2 = (3 - 2 * a) / (2 * (1 - 2 * b2))
    c4 = (3 - 2 * a) / ((1 - 2 * a) * (1 - 2 * b2))
    L1, L2 = np.log(1 / b1), np.log(1 / b2)
    gam = np.log(c2) + np.log(1 / c1)
    C3 = 1 / m + np.log(max(1, 3 * gam / (m * L2), 3 * L1 / L2))
    far = 2 ** m * c2 * C3 / ((1 - 2 * a) * (1 - 2 * b2) * (1 - a ** (1 - s2)))
    near = (b2 - b1) * 2 ** (m + 1) * c4 / (1 - 2 * a)
    return far + near


def lemma_T_check(b1, b2, m, trials=2000, depth=60, seed=1):
    rng = np.random.default_rng(seed)
    bs = np.linspace(b1, b2, 400)
    worst = np.inf
    for _ in range(trials):
        l = rng.integers(0, 30)
        eps = rng.choice([-1, 0, 0, 1], size=depth)
        eps[0] = rng.choice([-1, 1])
        j = np.arange(depth)
        # phi(b) = (1-b) sum eps_i b^i ; g'(b)/b^{m+l-1} = (m+l) phi + b phi'
        P = (eps[None, :] * bs[:, None] ** j[None, :]).sum(1)
        dP = (eps[None, 1:] * j[None, 1:] * bs[:, None] ** (j[None, 1:] - 1)).sum(1)
        phi = (1 - bs) * P
        dphi = -P + (1 - bs) * dP
        br = (m + l) * phi + bs * dphi
        ratio = np.min(np.sign(eps[0]) * br / ((m + l) * (1 - 2 * b2) / 2))
        worst = min(worst, ratio)
    return worst


if __name__ == "__main__":
    a, b1, b2 = 0.2, 0.15, 0.2
    m = int(np.ceil(4 / (1 - 2 * b2)))
    print(f"a={a} I=[{b1},{b2}] m={m}  s2={np.log(2)/np.log(1/a)+np.log(2)/np.log(1/b2):.4f}")
    print(f"Lemma T: min over trials of sign*bracket / ((m+l)(1-2b2)/2) = {lemma_T_check(b1, b2, m):.3f} (must be >= 1)")
    print(f"explicit bound of V4.2: {explicit_bound(a, b1, b2, m):.1f}")
    print("", flush=True)
    L, Lp = 13, 7
    nb = 16
    bgrid = b1 + (np.arange(nb) + 0.5) * (b2 - b1) / nb
    rs = [10.0 ** (-k) for k in range(1, 9)]
    F_lo = np.zeros(len(rs))
    F_hi = np.zeros(len(rs))
    XA = atoms(a, L)
    for b in bgrid:
        sb = np.log(2) / np.log(1 / a) + np.log(2) / np.log(1 / b)
        T = (XA[:, None] + atoms(b, Lp, scale=b ** m)[None, :]).ravel()
        T.sort()
        eps = a ** L + b ** m * b ** Lp
        for i, r in enumerate(rs):
            F_lo[i] += corr_disc(T, max(r - eps, 0)) * r ** (-sb) * (b2 - b1) / nb
            F_hi[i] += corr_disc(T, r + eps) * r ** (-sb) * (b2 - b1) / nb
    for i, r in enumerate(rs):
        print(f"  r=1e-{i+1}:  F(r) in [{F_lo[i]:9.4f}, {F_hi[i]:9.4f}]")
