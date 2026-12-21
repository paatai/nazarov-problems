"""Numerical illustrations on the round unit sphere S^2 (V = 0, so c = 1 in the shift P_c = P + c).

Band: alpha*T <= sqrt(l(l+1)) <= T. Normalized kernel k_T(theta) = sum_l (2l+1) P_l(cos theta) / sum_l (2l+1).
Rescaled distance D = kappa*T*theta with kappa = 4, as in constructor_A.md.

Prints:
  (1) antipodal value k_T(pi) against the exact formula (-1)^{l1}/(l1+1 -/+ l0);
  (2) the largest normalized cross-covariance entry of the 1-jets (f, grad f/sqrt(sigma1)) over D >= R;
  (3) the smallest determinant of the normalized two-point 1-jet covariance over D >= r;
  (4) the decay of the bump kernel chi(tau_l/T), tau_l = sqrt(l(l+1)+1), normalized at 0.
Evidence only; nothing in the proof depends on these numbers.
"""
import numpy as np

KAPPA = 4.0


def legendre_with_derivs(lmax, t):
    """P_l(t), P_l'(t), P_l''(t) for l = 0..lmax via the three-term and derivative recurrences."""
    n = len(t)
    P = np.zeros((lmax + 1, n))
    dP = np.zeros((lmax + 1, n))
    d2P = np.zeros((lmax + 1, n))
    P[0] = 1.0
    if lmax >= 1:
        P[1] = t
        dP[1] = 1.0
    for l in range(1, lmax):
        P[l + 1] = ((2 * l + 1) * t * P[l] - l * P[l - 1]) / (l + 1)
        dP[l + 1] = dP[l - 1] + (2 * l + 1) * P[l]
        d2P[l + 1] = d2P[l - 1] + (2 * l + 1) * dP[l]
    return P, dP, d2P


def band(alpha, T):
    l = np.arange(0, int(T) + 2)
    t = np.sqrt(l * (l + 1.0))
    sel = (t >= alpha * T) & (t <= T)
    return l[sel]


def kernel_theta(weights, ls, theta):
    """k(theta), k'(theta), k''(theta) for k = sum_l w_l (2l+1) P_l(cos theta), normalized by k(0)."""
    lmax = int(ls.max())
    t = np.cos(theta)
    P, dP, d2P = legendre_with_derivs(lmax, t)
    c = np.zeros(lmax + 1)
    c[ls] = weights * (2 * ls + 1)
    k0 = c.sum()
    s = np.sin(theta)
    k = c @ P / k0
    k1 = -(s * (c @ dP)) / k0
    k2 = (s ** 2 * (c @ d2P) - t * (c @ dP)) / k0
    return k, k1, k2


def jet_cov(k, k1, k2, theta, sigma1):
    """Covariance of (f, d1 f, d2 f) at x and y (parallel frames along the great circle), jets scaled by 1/sqrt(sigma1)."""
    s = np.sqrt(sigma1)
    with np.errstate(divide="ignore", invalid="ignore"):
        perp = np.where(np.sin(theta) > 1e-12, -k1 / np.sin(theta), -k2)
    n = len(theta)
    C = np.zeros((n, 6, 6))
    for i in range(n):
        A = np.diag([1.0, 1.0, 1.0])
        B = np.array([[k[i], k1[i] / s, 0.0],
                      [-k1[i] / s, -k2[i] / sigma1, 0.0],
                      [0.0, 0.0, perp[i] / sigma1]])
        C[i, :3, :3] = A
        C[i, 3:, 3:] = A
        C[i, :3, 3:] = B
        C[i, 3:, :3] = B.T
    return C


def smooth_bump(s, a, b):
    """C^infty bump supported in (a, b), positive inside."""
    out = np.zeros_like(s)
    inside = (s > a) & (s < b)
    x = (s[inside] - a) / (b - a)
    out[inside] = np.exp(-1.0 / x - 1.0 / (1.0 - x))
    return out


def main():
    print("# S^2 band-limited checks; kappa = 4, D = kappa*T*theta")
    for alpha in (0.0, 0.5):
        for T in (25, 50, 100, 200):
            ls = band(alpha, T)
            l0, l1 = int(ls.min()), int(ls.max())
            w = np.ones(len(ls))
            # sigma1 = -k''(0) = sum (2l+1) l(l+1)/2 / sum (2l+1)
            sigma1 = float(((2 * ls + 1) * ls * (ls + 1) / 2.0).sum() / (2 * ls + 1).sum())
            kpi, _, _ = kernel_theta(w, ls, np.array([np.pi]))
            exact = (-1) ** l1 / (l1 + 1 - l0) if (l0 - l1) % 2 == 0 else (-1) ** l1 / (l1 + 1 + l0)
            Dmax = KAPPA * T * np.pi
            D = np.concatenate([np.linspace(0.25, 50.0, 2000), np.linspace(50.0, Dmax, 3000)])
            theta = D / (KAPPA * T)
            k, k1, k2 = kernel_theta(w, ls, theta)
            C = jet_cov(k, k1, k2, theta, sigma1)
            dets = np.linalg.det(C)
            cross = np.abs(C[:, :3, 3:]).max(axis=(1, 2))
            line = [f"alpha={alpha} T={T} band l=[{l0},{l1}]",
                    f"k(pi)={kpi[0]:+.6f} exact={exact:+.6f} T*k(pi)={T * kpi[0]:+.3f}"]
            for R in (5, 20, 40, 80, 160):
                line.append(f"max|cross| D>={R}: {cross[D >= R].max():.4f}")
            for r in (0.25, 1.0, 4.0, 16.0):
                line.append(f"min det D>={r}: {dets[D >= r].min():.3e}")
            print("; ".join(line))
    print("# bump kernel chi(tau_l/T), tau_l = sqrt(l(l+1)+1), chi = smooth bump on (alpha+0.05, 0.95)")
    for alpha in (0.0, 0.5):
        for T in (50, 200):
            l = np.arange(0, T + 2)
            tau = np.sqrt(l * (l + 1.0) + 1.0)
            chi = smooth_bump(tau / T, alpha + 0.05, 0.95)
            keep = chi > 0
            ls = l[keep]
            Dmax = KAPPA * T * np.pi
            D = np.linspace(0.0, Dmax, 6000)
            theta = D / (KAPPA * T)
            b, _, _ = kernel_theta(chi[keep], ls, theta)
            out = [f"alpha={alpha} T={T}", f"b(D=2)/b(0)={b[np.searchsorted(D, 2.0)]:.3f}"]
            for R in (4, 16, 64, 128, 256):
                out.append(f"max|b| D>={R}: {np.abs(b[D >= R]).max():.2e}")
            print("; ".join(out))


if __name__ == "__main__":
    main()
