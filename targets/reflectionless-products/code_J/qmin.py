"""Constructor J, scratch numerics (evidence only).

Discretised version of the quantile minimisation of section 4 of constructor_J.md:
a 1-periodic configuration of point masses c_r at positions q_0 < ... < q_{n-1} < q_0 + 1,
energy E(q) = 1/2 sum_{r,s} c_r c_s Vt(q_r - q_s), Vt' = -Phi_1 (Lemma J.A).
Each s-hole of the Cantor-type scheme is one atom (weight = hole length); each interval of
the scheme is discretised into K equal point masses.  By Theorem J.3 the minimiser is the
unique k-reflectionless configuration with these weights in this order.
"""
import sys
import numpy as np
from scipy.special import zeta


def phi_reg(y, b, N=12):
    """sum_{n != 0} k(y+n) (symmetric summation) for |y| < 1; Euler-Maclaurin tail (code_I)."""
    y = np.asarray(y, dtype=float)
    s = np.zeros_like(y)
    for n in range(1, N):
        s += (n + y) ** (-b) - (n - y) ** (-b)
    P, M = N + y, N - y
    s += -(P ** (1 - b) - M ** (1 - b)) / (1 - b) + 0.5 * (P ** (-b) - M ** (-b))
    s += (b / 12) * (P ** (-b - 1) - M ** (-b - 1))
    s -= (b * (b + 1) * (b + 2) / 720) * (P ** (-b - 3) - M ** (-b - 3))
    return s


def phi(y, b):
    y = np.asarray(y, dtype=float)
    y = y - np.round(y)
    with np.errstate(divide="ignore"):
        out = np.sign(y) * np.abs(y) ** (-b) + phi_reg(y, b)
    return np.where(y == 0, 0.0, out)


def dphi(y, b):
    """Phi_1'(y) = -b [zeta(1+b, y0) + zeta(1+b, 1-y0)], y0 = y mod 1 (Lemma periodic (iii))."""
    y0 = np.mod(np.asarray(y, dtype=float), 1.0)
    return -b * (zeta(1 + b, y0) + zeta(1 + b, 1 - y0))


def int_phi_reg(z, b, N=12):
    """int_0^z phi_reg(y) dy for |z| <= 1/2 (termwise antiderivative)."""
    z = np.asarray(z, dtype=float)
    s = np.zeros_like(z)
    for n in range(1, N):
        s += ((n + z) ** (1 - b) + (n - z) ** (1 - b) - 2 * n ** (1 - b)) / (1 - b)

    def A(y):
        P, M = N + y, N - y
        return (-(P ** (2 - b) + M ** (2 - b)) / ((1 - b) * (2 - b))
                + (P ** (1 - b) + M ** (1 - b)) / (2 * (1 - b))
                - (P ** (-b) + M ** (-b)) / 12
                + b * (b + 1) * (P ** (-b - 2) + M ** (-b - 2)) / 720)
    return s + A(z) - A(np.zeros_like(z))


def Vt(z, b):
    """periodic potential, normalised Vt(0) = 0; even and 1-periodic."""
    z = np.abs(np.asarray(z, dtype=float) - np.round(z))
    return -z ** (1 - b) / (1 - b) - int_phi_reg(z, b)


def energy(q, c, b):
    D = q[:, None] - q[None, :]
    return 0.5 * np.sum(np.outer(c, c) * Vt(D, b))


def grad_hess(q, c, b):
    D = q[:, None] - q[None, :]
    F = phi(D, b)
    np.fill_diagonal(F, 0.0)
    g = -c * (F @ c)
    np.fill_diagonal(D, 0.5)
    H1 = dphi(D, b)
    np.fill_diagonal(H1, 0.0)
    H = np.outer(c, c) * H1
    H[np.diag_indices_from(H)] = -c * (H1 @ c)
    return g, H


def ordered(q):
    return np.all(np.diff(q) > 0) and q[-1] - q[0] < 1


def minimise(q, c, b, tol=1e-10, maxit=200, verbose=False):
    E = energy(q, c, b)
    for it in range(maxit):
        g, H = grad_hess(q, c, b)
        gn = np.max(np.abs(g / c))
        if verbose:
            print(f"  it {it}: E={E:.15f} max|field|={gn:.3e}", flush=True)
        if gn < tol:
            break
        d = np.zeros_like(q)
        d[1:] = np.linalg.solve(H[1:, 1:], -g[1:])
        t = 1.0
        while t > 1e-10:
            qn = q + t * d
            if ordered(qn):
                En = energy(qn, c, b)
                if En <= E + 1e-4 * t * (g @ d) or abs(En - E) <= 1e-13 * (1 + abs(E)):
                    break
            t *= 0.5
        if t <= 1e-10:
            break
        q, E = qn, En
    return q, gn


def scheme(L, theta, h1=None):
    """Periodic Cantor-type scheme on the circle [0,1): level 1 removes one hole of length h1,
    level n >= 2 removes a middle hole of length h1 * 4^{-(n-1)} from each of the 2^{n-2} intervals.
    h1 is chosen so that the limit set has measure theta (total hole length 1.5*h1 = 1 - theta).
    Returns the list of intervals [(a, b)] and holes [(a, b)] in cyclic order, starting with an interval."""
    if h1 is None:
        h1 = (1 - theta) / 1.5
    ints = [(0.0, 1.0 - h1)]
    for n in range(2, L + 1):
        h = h1 * 4.0 ** (-(n - 1))
        new = []
        for (a, bb) in ints:
            m = 0.5 * (a + bb)
            new += [(a, m - h / 2), (m + h / 2, bb)]
        ints = new
    holes = [(ints[i][1], ints[i + 1][0]) for i in range(len(ints) - 1)] + [(ints[-1][1], 1.0)]
    return ints, holes


def build(ints, holes, K):
    """point masses: K per interval (equal quantile cells), one atom per hole."""
    s, c, kind = [], [], []
    for (a, bb), (ha, hb) in zip(ints, holes):
        w = (bb - a) / K
        s += list(a + w * (np.arange(K) + 0.5)); c += [w] * K; kind += [0] * K
        s.append(0.5 * (ha + hb)); c.append(hb - ha); kind.append(1)
    return np.array(s), np.array(c), np.array(kind)


def analyse(q, c, kind, K, b):
    nI = len(q) // (K + 1)
    Q = q.reshape(nI, K + 1)
    first, last, atom = Q[:, 0], Q[:, K - 1], Q[:, K]
    nxt = np.roll(first, -1); nxt[-1] += 1.0
    gapL = atom - last
    gapR = nxt - atom
    sp_first = Q[:, 1] - Q[:, 0]
    sp_last = Q[:, K - 1] - Q[:, K - 2]
    # image length of each interval, edge-corrected by half a local spacing on each side
    img = (last - first) + 0.5 * (sp_first + sp_last)
    # field at midpoints between consecutive interval particles (discretisation residual)
    mids = 0.5 * (Q[:, :K - 1] + Q[:, 1:K]).ravel()
    Fm = np.array([np.sum(c * phi(x - q, b)) for x in mids])
    # atom isolation: gap to neighbours vs local spacing
    iso = np.minimum(gapL / sp_last, gapR / np.roll(sp_first, -1))
    w = c[kind == 0].reshape(nI, K)[:, 0]
    dens = w[:, None] / (0.5 * (Q[:, 2:K] - Q[:, 0:K - 2]))
    return dict(S_len=img.sum(), gaps=(gapL + gapR).sum(), field_mid=np.max(np.abs(Fm)),
                iso_min=iso.min(), dmin=dens.min(), dmax=dens.max(), dmid=np.median(dens[:, (K - 2) // 2]))


if __name__ == "__main__":
    b = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    theta = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
    Lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    Ks = [int(k) for k in sys.argv[4].split(",")] if len(sys.argv) > 4 else [6, 12]
    Lmin = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    print(f"beta={b} theta={theta}")
    for L in range(Lmin, Lmax + 1):
        ints, holes = scheme(L, theta)
        thL = sum(bb - a for a, bb in ints)
        for K in Ks:
            s, c, kind = build(ints, holes, K)
            q, gn = minimise(s.copy(), c, b)
            r = analyse(q, c, kind, K, b)
            print(f"L={L} n_int={len(ints)} theta_L={thL:.4f} K={K} n={len(q)} max|F| at pts={gn:.1e} "
                  f"|F| at mids={r['field_mid']:.2e} |S|~{r['S_len']:.4f} gaps={r['gaps']:.4f} "
                  f"min gap/spacing={r['iso_min']:.2f} density[min,median-mid,max]="
                  f"[{r['dmin']:.3f},{r['dmid']:.3f},{r['dmax']:.3f}]", flush=True)
