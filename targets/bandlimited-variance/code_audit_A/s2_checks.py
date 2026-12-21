"""Independent checks on the round S^2 (audit of constructor_A.md), V = 0, kappa = 4.

Band: alpha^2 T^2 <= l(l+1) <= T^2, K(x,y) = (4 pi)^{-1} sum_{l0<=l<=l1} (2l+1) P_l(x.y).
Method (independent of code_A): 1-jet covariances by central finite differences of K composed with the
exponential maps of S^2 in R^3 (orthonormal frames, parallel along the meridian), Legendre polynomials by the
three-term recurrence on all needed arguments at once.

(i)   Remark 7.2: exact rational check of sum (2l+1)(-1)^l / sum (2l+1) against the two-case formula, all
      0 <= l0 <= l1 <= 300; and numerical K(x,-x)/K(x,x) for the actual bands.
(ii)  local limit: k_T(D/(kappa T)) vs the annulus kernel, D <= 4.
(iii) far decorrelation: max |entry| of Cov(J(N), J(Y))/K(N,N) over rescaled distance D >= R (J = (f, grad_u f)),
      including the antipode; and det Cov / det(Var)^2 at D = 2, 4, 16 against the annulus limit field
      (D = 1, where the ratio is 4e-12, is below the accuracy of finite differences; see torus_checks.py).
(iv)  negative control: one degree (l0 = l1): K(x,-x)/K(x,x) = (-1)^l, no decorrelation.
"""
from fractions import Fraction
import numpy as np
from scipy.special import j1

KAPPA = 4.0


def band(T, alpha):
    l1 = int(np.floor(np.sqrt(T * T + 0.25) - 0.5))
    while (l1 + 1) * (l1 + 2) <= T * T:
        l1 += 1
    while l1 * (l1 + 1) > T * T:
        l1 -= 1
    l0 = int(np.ceil(np.sqrt((alpha * T) ** 2 + 0.25) - 0.5))
    while l0 > 0 and (l0 - 1) * l0 >= (alpha * T) ** 2:
        l0 -= 1
    while l0 * (l0 + 1) < (alpha * T) ** 2:
        l0 += 1
    return l0, l1


def kernel(t, l0, l1):
    """(4 pi)^{-1} sum_{l=l0}^{l1} (2l+1) P_l(t), t array."""
    t = np.clip(t, -1.0, 1.0)
    p_prev, p = np.ones_like(t), t.copy()
    acc = np.zeros_like(t)
    if l0 == 0:
        acc += 1.0
    if l0 <= 1 <= l1:
        acc += 3.0 * t
    for l in range(1, l1):
        p_prev, p = p, ((2 * l + 1) * t * p - l * p_prev) / (l + 1)
        if l + 1 >= l0:
            acc += (2 * l + 3) * p
    return acc / (4 * np.pi)


def expmap(p, e1, e2, a):
    """a: (..., 2) -> points on S^2."""
    r = np.linalg.norm(a, axis=-1, keepdims=True)
    v = a[..., :1] * e1 + a[..., 1:] * e2
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.where(r > 0, np.sin(r) / np.where(r > 0, r, 1.0), 1.0)
    return np.cos(r) * p + s * v


def jet_cov_s2(thetas, l0, l1, T):
    s = KAPPA * T
    h = 1e-3 / s
    N = np.array([0.0, 0.0, 1.0])
    e1, e2 = np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])
    offs = [np.zeros(2), np.array([h, 0]), np.array([-h, 0]), np.array([0, h]), np.array([0, -h])]
    xs = np.stack([expmap(N, e1, e2, o) for o in offs])  # (5,3)
    th = thetas[:, None]
    Y = np.concatenate([np.sin(th), np.zeros_like(th), np.cos(th)], 1)
    f1 = np.concatenate([np.cos(th), np.zeros_like(th), -np.sin(th)], 1)
    f2 = np.tile(e2, (len(thetas), 1))
    ys = []
    for o in offs:
        r = np.linalg.norm(o)
        if r == 0:
            ys.append(Y)
        else:
            v = o[0] * f1 + o[1] * f2
            ys.append(np.cos(r) * Y + np.sin(r) / r * v)
    ys = np.stack(ys)  # (5, n, 3)
    dots = np.einsum("ak,bnk->abn", xs, ys)
    G = kernel(dots, l0, l1)  # G[a,b,n]
    K0 = kernel(np.array([1.0]), l0, l1)[0]
    # index map: 0 centre, 1 +x1, 2 -x1, 3 +x2, 4 -x2 ; derivative wrt rescaled u: d/du = (1/s) d/da
    def d1(i_plus, i_minus, side):
        if side == "a":
            return (G[i_plus, 0] - G[i_minus, 0]) / (2 * h) / s
        return (G[0, i_plus] - G[0, i_minus]) / (2 * h) / s
    def d2(ia, ib):
        (pa, ma), (pb, mb) = ia, ib
        return (G[pa, pb] - G[pa, mb] - G[ma, pb] + G[ma, mb]) / (4 * h * h) / s ** 2
    idx = [(1, 2), (3, 4)]
    B = np.zeros((len(thetas), 3, 3))
    B[:, 0, 0] = G[0, 0]
    for j in range(2):
        B[:, 0, j + 1] = d1(*idx[j], "b")
        B[:, j + 1, 0] = d1(*idx[j], "a")
        for i in range(2):
            B[:, i + 1, j + 1] = d2(idx[i], idx[j])
    return B / K0


def var_jet(l0, l1, T):
    B = jet_cov_s2(np.array([0.0]), l0, l1, T)[0]
    return B


def annulus_kernel(D, alpha):
    a, bb = alpha / KAPPA, 1.0 / KAPPA
    D = np.maximum(D, 1e-12)
    return (bb * j1(bb * D) - a * j1(a * D)) / D / ((bb ** 2 - a ** 2) / 2)


def limit_det_ratio(D, alpha):
    """det Cov(J(0),J(z)) / det(Var J)^2 for the annulus limit field in R^2, |z| = D (50-digit arithmetic)."""
    import mpmath as mp
    mp.mp.dps = 50
    a, bb = mp.mpf(alpha) / KAPPA, mp.mpf(1) / KAPPA
    k = lambda x: (bb * mp.besselj(1, bb * x) - a * mp.besselj(1, a * x)) / x / ((bb ** 2 - a ** 2) / 2)
    D = mp.mpf(D)
    k0, k1, k2 = k(D), mp.diff(k, D), mp.diff(k, D, 2)
    sig1 = ((bb ** 4 - a ** 4) / 8) / ((bb ** 2 - a ** 2) / 2)
    M4 = mp.matrix([[1, 0, k0, k1], [0, sig1, -k1, -k2], [k0, -k1, 1, 0], [k1, -k2, 0, sig1]])
    return float(mp.det(M4) * (sig1 ** 2 - (k1 / D) ** 2) / sig1 ** 4)


def main():
    print("(i) exact check of the Remark 7.2 identity for all 0 <= l0 <= l1 <= 300:")
    bad = 0
    for l1 in range(0, 301):
        alt = Fraction(0)
        tot = Fraction(0)
        for l in range(l1, -1, -1):
            alt += (-1) ** l * (2 * l + 1)
            tot += 2 * l + 1
            l0 = l
            lhs = alt / tot
            rhs = Fraction((-1) ** l1, l1 + 1 - l0) if (l0 - l1) % 2 == 0 else Fraction((-1) ** l1, l1 + 1 + l0)
            if lhs != rhs:
                bad += 1
    print(f"    mismatches: {bad}")
    for alpha in (0.0, 0.5):
        print(f"\n=== alpha = {alpha} ===")
        for T in (25, 50, 100, 200):
            l0, l1 = band(T, alpha)
            anti = kernel(np.array([-1.0]), l0, l1)[0] / kernel(np.array([1.0]), l0, l1)[0]
            formula = ((-1) ** l1) / (l1 + 1 - l0) if (l1 - l0) % 2 == 0 else ((-1) ** l1) / (l1 + 1 + l0)
            s = KAPPA * T
            D = np.linspace(0.0, 4.0, 81)
            kt = kernel(np.cos(D / s), l0, l1) / kernel(np.array([1.0]), l0, l1)[0]
            err = np.abs(kt - annulus_kernel(D, alpha)).max()
            thetas = np.concatenate([np.arange(0.25, np.pi * s, 0.5) / s, [np.pi]])
            B = jet_cov_s2(thetas, l0, l1, T)
            A = var_jet(l0, l1, T)
            Dres = s * thetas
            maxent = np.abs(B).max(axis=(1, 2))
            far = " ".join(f"R={R}:{maxent[Dres >= R].max():.3f}" for R in (10, 20, 40, 80, 160, 320)
                           if (Dres >= R).any())
            Dx = np.array([2.0, 4.0, 16.0])
            Bx = jet_cov_s2(Dx / s, l0, l1, T)
            Ainv = np.linalg.inv(A)
            S = A[None] - np.transpose(Bx, (0, 2, 1)) @ Ainv[None] @ Bx
            dets = np.linalg.det(S) / np.linalg.det(A)
            dl = " ".join(f"D={D:.0f}:{v:.3e} (limit {limit_det_ratio(D, alpha):.3e})" for D, v in zip(Dx, dets))
            print(f"  T={T:3d} band l={l0}..{l1}: K(x,-x)/K(x,x)={anti:+.6f} formula={formula:+.6f}  "
                  f"(ii) max|k_T-k| D<=4: {err:.4f}")
            print(f"         (iii) max entry over D>=R: {far}; at antipode: {maxent[-1]:.4f} (T*that={T*maxent[-1]:.3f})")
            print(f"               det ratio at exact D (finite differences, ~1e-6 relative accuracy): {dl}")
    print("\n(iv) negative control: one degree l (monochromatic): K(x,-x)/K(x,x)")
    for l in (25, 50, 100, 200, 201):
        v = kernel(np.array([-1.0]), l, l)[0] / kernel(np.array([1.0]), l, l)[0]
        print(f"  l={l}: {v:+.6f}")


if __name__ == "__main__":
    main()
