"""Numerical sanity checks for constructor_B.md (numerics only, no proof depends on them).

Part 1. Euler-defect lemma (Lemma B.2).  For a Lipschitz graph cone T = {y3 > g(y')} in R^3 and
Theta = id + phi with phi(0) = 0, Lip(phi) <= beta, Theta(T) = {Y3 > F(Y')}.  We compute
E_F(Y') = F(Y') - Y'.grad F(Y') through the parametrisation Y' = A(y') = y' + a(y'),
F(A(y')) = B(y') = g(y') + b(y'), and compare sup |E_F(Y')| / (beta |Y'|) with the proved constant
C(L, beta1) = 2 sqrt(1+L^2) sqrt(1+Lam^2) / (1 - beta1),  beta1 = beta sqrt(1+L^2),
Lam = (L + beta1)/(1 - beta1).  We also check the identity
E_F(Y') = (-grad F(Y'), 1) . (phi(G(y')) - D(phi o G)(y') y').

Part 2. Twisting cones (Example C.4): F(y') = r psi(theta - vartheta(r)); check
E_F = r^2 vartheta'(r) psi'(theta - vartheta(r)).
"""
import numpy as np

rng = np.random.default_rng(20261208)


def cone(name, L):
    if name == "neg_circ":      # complement of a convex circular cone, Lip = L
        return lambda z: -L * np.linalg.norm(z, axis=-1)
    if name == "cos3":          # |y'| (L/1.6) cos(3 theta)/2 ... Lip ~ L
        def g(z):
            r = np.linalg.norm(z, axis=-1)
            th = np.arctan2(z[..., 1], z[..., 0])
            return r * (L / 1.5) * 0.5 * np.cos(3 * th)
        return g
    if name == "neg_square":    # -L max(|y1|,|y2|): nonconvex polyhedral cone, Lip = L
        return lambda z: -L * np.max(np.abs(z), axis=-1)
    raise ValueError(name)


def make_phi(kind, beta):
    """phi(0) = 0 and Lip(phi) <= beta (checked analytically for each kind)."""
    if kind == "linear":
        M = rng.normal(size=(3, 3))
        M /= np.linalg.norm(M, 2)
        return lambda y: beta * y @ M.T
    if kind == "sines":
        # Jacobian = beta/sqrt(3) * (permutation times diagonal of cosines): norm <= beta
        return lambda y: (beta / np.sqrt(3)) * np.stack(
            [np.sin(y[..., 1]), np.sin(y[..., 2]), np.sin(y[..., 0])], axis=-1)
    if kind == "logspiral":
        # r (cos log r, sin log r, 0)/2.5 + (0,0,sin(3 y1)/3)/2.5 : Lip <= (sqrt2+1)/2.5 < 1
        def phi(y):
            r = np.linalg.norm(y, axis=-1)
            lr = np.log(np.maximum(r, 1e-300))
            out = np.empty_like(y)
            out[..., 0] = r * np.cos(lr)
            out[..., 1] = r * np.sin(lr)
            out[..., 2] = np.sin(3 * y[..., 0]) / 3
            return (beta / 2.5) * out
        return phi
    raise ValueError(kind)


def defect_ratio(g, phi, beta, L, n=40000, rmax=3.0):
    r = rmax * np.sqrt(rng.uniform(1e-6, 1, n))
    th = rng.uniform(0, 2 * np.pi, n)
    yp = np.stack([r * np.cos(th), r * np.sin(th)], axis=-1)

    def G(z):
        return np.concatenate([z, g(z)[..., None]], axis=-1)

    def AB(z):
        w = G(z) + phi(G(z))
        return w[..., :2], w[..., 2]

    A, B = AB(yp)
    h = 1e-7 * np.maximum(np.linalg.norm(yp, axis=-1), 1e-3)[..., None]
    DA = np.empty(yp.shape + (2,))
    gB = np.empty(yp.shape)
    Dphi = np.empty(yp.shape[:-1] + (3, 2))
    for k in range(2):
        e = np.zeros(2)
        e[k] = 1
        Ap, Bp = AB(yp + h * e)
        Am, Bm = AB(yp - h * e)
        DA[..., :, k] = (Ap - Am) / (2 * h)
        gB[..., k] = (Bp - Bm) / (2 * h[..., 0])
        Dphi[..., :, k] = (phi(G(yp + h * e)) - phi(G(yp - h * e))) / (2 * h)
    gradF = np.linalg.solve(np.swapaxes(DA, -1, -2), gB[..., None])[..., 0]
    E = B - np.sum(A * gradF, axis=-1)
    v = phi(G(yp)) - np.einsum("...ij,...j->...i", Dphi, yp)
    E2 = -np.sum(gradF * v[..., :2], axis=-1) + v[..., 2]
    # discard points too close to non-differentiability sets of g (finite differences unreliable)
    ok = np.abs(E - E2) < 1e-4 * (1 + np.linalg.norm(A, axis=-1))
    ratio = np.abs(E[ok]) / (beta * np.linalg.norm(A[ok], axis=-1))
    b1 = beta * np.sqrt(1 + L * L)
    Lam = (L + b1) / (1 - b1)
    C = 2 * np.sqrt(1 + L * L) * np.sqrt(1 + Lam * Lam) / (1 - b1)
    return ratio.max(), C, ok.mean(), np.abs(E - E2)[ok].max()


def part1():
    print("Part 1: sup |E_F(Y')|/(beta|Y'|) versus the proved constant C(L,beta1)")
    for name, L in (("neg_circ", 1.0), ("neg_circ", 3.0), ("cos3", 1.0), ("neg_square", 1.0),
                    ("neg_square", 3.0)):
        g = cone(name, L)
        for kind in ("linear", "sines", "logspiral"):
            for beta in (0.002, 0.01):
                phi = make_phi(kind, beta)
                m, C, frac, idg = defect_ratio(g, phi, beta, L)
                print(f"  cone={name:<10} L={L:<4} phi={kind:<9} beta={beta:<6} "
                      f"sup ratio={m:7.4f}  proved C={C:7.4f}  ok={m <= C}  "
                      f"(identity err {idg:.1e}, kept {frac:.3f})")


def part2():
    print("Part 2: twisting cone F = r psi(theta - vartheta(r)), E_F = r^2 vartheta' psi'")
    psi = lambda t: 0.7 * np.cos(3 * t) + 0.2 * np.sin(t)
    dpsi = lambda t: -2.1 * np.sin(3 * t) + 0.2 * np.cos(t)
    vth = lambda r: 1.0 / np.log(np.e / r)            # twist with rate r vartheta' = 1/log^2(e/r)
    dvth = lambda r: 1.0 / (r * np.log(np.e / r) ** 2)
    n = 20000
    r = np.exp(rng.uniform(np.log(1e-6), 0, n))
    th = rng.uniform(0, 2 * np.pi, n)
    F = lambda rr, tt: rr * psi(tt - vth(rr))
    hr = 1e-6 * r
    rdF = r * (F(r + hr, th) - F(r - hr, th)) / (2 * hr)
    E_num = F(r, th) - rdF
    E_formula = r ** 2 * dvth(r) * dpsi(th - vth(r))
    rel = np.abs(E_num - E_formula) / (r * (1e-12 + np.abs(dvth(r) * r)))
    print(f"  max |E_num - r^2 vartheta' psi'| / (r * r vartheta') = {rel.max():.2e}")
    print(f"  max |E_F|/(r * r|vartheta'| * max|psi'|) = "
          f"{(np.abs(E_num) / (r * r * dvth(r) * 2.3)).max():.4f} (should be <= 1)")


if __name__ == "__main__":
    part1()
    part2()
