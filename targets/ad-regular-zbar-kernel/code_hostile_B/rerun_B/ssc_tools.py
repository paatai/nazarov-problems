"""Shared tools for constructor B numerics.

IFS: list of maps (a, b, refl): S(z) = a*z + b, or a*conj(z) + b if refl; ratio |a|; sum of ratios = 1 (dimension 1).
Natural measure mu: self-similar with weights |a_j|.
"""
import numpy as np

KZ = lambda d: np.conj(d) / d**2          # K(z) = conj(z)/z^2
KC = lambda d: 1.0 / d                    # Cauchy


def apply_map(m, z):
    a, b, refl = m
    return a * (np.conj(z) if refl else z) + b


def compose(m1, m2):
    """map of S1 o S2"""
    a1, b1, r1 = m1
    a2, b2, r2 = m2
    if not r1:
        return (a1 * a2, a1 * b2 + b1, r2)
    return (a1 * np.conj(a2), a1 * np.conj(b2) + b1, not r2)


def word_map(ifs, w):
    m = (1.0 + 0j, 0j, False)
    for j in w:
        m = compose(m, ifs[j])
    return m


def fixed_point(m):
    a, b, refl = m
    if not refl:
        return b / (1 - a)
    # z = a conj(z) + b  -> solve 2x2 real system
    A = np.array([[a.real, a.imag], [a.imag, -a.real]]) - np.eye(2)
    sol = np.linalg.solve(A, -np.array([b.real, b.imag]))
    return sol[0] + 1j * sol[1]


def points(ifs, L, x0=0j):
    """level-L discretisation: points S_w(x0), |w| = L, weights r_w."""
    pts = np.array([x0], dtype=complex)
    w = np.array([1.0])
    for _ in range(L):
        new_p, new_w = [], []
        for m in ifs:
            new_p.append(apply_map(m, pts))
            new_w.append(abs(m[0]) * w)
        pts = np.concatenate(new_p)
        w = np.concatenate(new_w)
    return pts, w


def attractor_diam(ifs, L=6):
    """Upper bound for diam E: with base point x0 in E, every point of E is within rmax^L diam E of a level-L point,
    and the width over 181 sampled directions underestimates the diameter of the point set by at most cos(pi/362)."""
    p, _ = points(ifs, L, fixed_point(ifs[0]))
    th = np.linspace(0, np.pi, 181)
    proj = np.real(np.exp(-1j * th)[:, None] * p[None, :])
    rmax = max(abs(m[0]) for m in ifs)
    return float(np.max(proj.max(1) - proj.min(1))) / (np.cos(np.pi / 362) * (1 - 2 * rmax ** L))


def cm_integral(ifs, w, kernel, L, x0=None):
    """Phi(w) = int_{E minus E_w} kernel(x_w - y) dmu(y), discretised at depth L inside each piece
    E_{(w|i) j}, j != w_{i+1}.  Returns (value, rigorous discretisation bound) where the bound uses
    |k(u)-k(u')| <= Lk |u-u'| / min(|u|,|u'|)^2 with Lk = 3 (valid for K, Cauchy, and real parts thereof)."""
    xw = fixed_point(word_map(ifs, w))
    if x0 is None:
        x0 = fixed_point(ifs[0])
    D = attractor_diam(ifs)
    pts, wts = points(ifs, L, x0)
    total, err = 0j, 0.0
    for i in range(len(w)):
        pre = word_map(ifs, w[:i])
        for j in range(len(ifs)):
            if j == w[i]:
                continue
            m = compose(pre, ifs[j])
            y = apply_map(m, pts)
            r = abs(m[0])
            total += np.sum(r * wts * kernel(xw - y))
            cell = r * wts * D                     # diameters of the level-(i+1+L) cells
            dist = np.abs(xw - y) - cell
            if np.any(dist <= 0):
                return total, np.inf
            err += np.sum(r * wts * 3 * cell / dist**2)
    return total, err


def Q_value(pts, w, kernel, chunk=1500):
    """(||T1||^2 - diagonal) for the discrete measure sum w_i delta_{x_i}"""
    N = len(pts)
    tot = 0.0
    diag = 0.0
    for s in range(0, N, chunk):
        x = pts[s:s + chunk, None]
        d = x - pts[None, :]
        idx = np.arange(s, min(s + chunk, N))
        d[np.arange(len(idx)), idx] = 1.0
        k = kernel(d)
        k[np.arange(len(idx)), idx] = 0.0
        T = k @ w
        tot += np.sum(w[s:s + chunk] * np.abs(T)**2)
        diag += np.sum(w[s:s + chunk] * (np.abs(k)**2 @ (w**2)))
    return tot - diag


def J_ratio(ifs, Lmax, x0=None, kernels=(KZ, KC)):
    """energy per scale J^(L) = 3 (Q_L - Q_{L-1}) for each kernel, L = 2..Lmax; returns list of (L, N, [J_k])."""
    if x0 is None:
        x0 = fixed_point(ifs[0])
    res, prev = [], None
    for L in range(1, Lmax + 1):
        p, w = points(ifs, L, x0)
        Qs = [Q_value(p, w, k) for k in kernels]
        if prev is not None:
            res.append((L, len(p), [3 * (q - pq) for q, pq in zip(Qs, prev)]))
        prev = Qs
    return res


def richardson(seq, rho):
    """extrapolate a sequence with error ~ c rho^L (last two terms)."""
    if len(seq) < 2:
        return seq[-1]
    return seq[-1] + (seq[-1] - seq[-2]) * rho / (1 - rho)
