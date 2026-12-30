# Curated by Paata Ivanisvili
"""Theorem 2(a), "only if": remove the pairs V_eta = {|x-x0|<eta, |z-z0|<eta} around ONE extremal
needle from the full family C x K and test the set A^eps = A_0 \\ U_eps(w0) of the constructor.

For a line that meets U_eps and C (parameter s, direction from x to z) put
   c2 = last point of C before U_eps, a2 = last point of A_0, k2 = last point of K.
F(x,z) = mes([x,z]\\A^eps) - delta|x-z| increases with s_x (slope delta) and is piecewise linear in s_z,
so its maximum over the pairs of the line is at (c2,k2) (or at the end of U_eps, where F<0 for small eps);
if (c2,k2) lies in V_eta, x is moved back or z is moved back until the pair has left V_eta.
So the test is a two-parameter search (direction, offset).  Condition (1) on the family <=> sup F <= 0.
"""
import numpy as np

INF = 1e9


class Family:
    """r convex on K, K={r<=r1}, C={r<=r0}; r = INF outside the domain."""

    def __init__(self, name, r, r0, r1, x0, z0, L, dens):
        self.name, self.r, self.r0, self.r1 = name, r, r0, r1
        self.x0, self.z0, self.L, self.dens = np.array(x0, float), np.array(z0, float), L, dens


def disc_centre(s=0.5):
    r = lambda x, y: np.hypot(x, y)
    return Family("(E+) disc, p centre, kappa=1/2", r, s, 1.0, (s, 0), (1, 0), 4.0, lambda x, y: 1 / np.pi + 0 * x)


def disc_boundary(s=0.5, th=1.0):
    # K = unit disc, p=(-1,0); gauge of K-p: |u|^2/(2 u_x) for u = w-p
    def r(x, y):
        ux = x + 1.0
        with np.errstate(divide="ignore", invalid="ignore"):
            v = (ux * ux + y * y) / (2 * ux)
        return np.where(ux > 0, v, np.where((ux == 0) & (y == 0), 0.0, INF))
    e = np.array([np.cos(th), np.sin(th)])
    p = np.array([-1.0, 0.0])
    # kappa=1/3: density c*(x+1)^(1/kappa-2) = c (x+1)
    return Family("(E+) disc, p on the boundary, kappa=1/3", r, s, 1.0, p + s * (e - p), e, 4.0,
                  lambda x, y: (x + 1) / np.pi)


def exp_family(a=1.0, w=0.3):
    r = lambda x, y: np.where(np.abs(x) <= 1, y + x * x, INF)
    c = 1 / 1.4936482656248540  # int_{-1}^1 exp(-x^2)dx
    return Family("(E0) psi=w^2, kappa=0", r, -a, 0.0, (w, -w * w - a), (w, -w * w), 60.0, lambda x, y: c * np.exp(y))


def cone_family(S=2.0, v=0.3):
    # kappa=-1, alpha(v)=2-v^2 on [-1,1], H = 2t - x^2/t
    def r(x, y):
        with np.errstate(divide="ignore", invalid="ignore"):
            h = 2 * y - x * x / y
        return np.where((y > 0) & (np.abs(x) <= y), -h, INF)
    al = 2 - v * v
    # density c t^{1/kappa-n} = c t^{-3}; sigma = c alpha(v) dv  => c = 1/int alpha = 1/(4-2/3)
    c = 1 / (4 - 2 / 3)
    return Family("(E-) alpha=2-v^2, kappa=-1", r, -S, -1.0, (S / al * v, S / al), (v / al, 1 / al), 80.0,
                  lambda x, y: c * y ** -3.0)


def bis(f, lo, hi, it=46):
    """f(lo)<=0 < f(hi) (vectorised), monotone sign change; returns the crossing."""
    lo, hi = lo.copy(), hi.copy()
    for _ in range(it):
        m = 0.5 * (lo + hi)
        ok = f(m) <= 0
        lo = np.where(ok, m, lo)
        hi = np.where(ok, hi, m)
    return lo


def sup_F(F, delta, eps, eta, psi, off):
    """vector of F for the lines with direction psi and signed offset off from w0."""
    rd = delta * F.r0 + (1 - delta) * F.r1
    w0 = F.x0 + (1 - delta) * (F.z0 - F.x0)
    dx, dy = np.cos(psi), np.sin(psi)
    qx, qy = w0[0] - off * dy, w0[1] + off * dx
    R = lambda s: F.r(qx + s * dx, qy + s * dy)
    # q itself may stick out of K; the lines that matter pass near w0, an interior point of K
    # minimise r on [-L,0]
    lo, hi = np.full_like(psi, -F.L), np.zeros_like(psi)
    for _ in range(62):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        f1, f2 = R(m1), R(m2)
        # outside the domain (INF) on the far side: move towards 0
        left = (f1 < f2) & (f1 < INF / 2) | (f2 >= INF / 2) & (f1 < INF / 2)
        hi = np.where(left, m2, hi)
        lo = np.where(left, lo, m1)
    smin = 0.5 * (lo + hi)
    good = R(smin) <= F.r0
    # c2 = last point with r<=r0 when going from smin to 0
    c2 = bis(lambda s: R(s) - F.r0, smin, np.zeros_like(psi))
    k2 = bis(lambda s: R(s) - F.r1, np.zeros_like(psi), np.full_like(psi, F.L))
    bounded = R(np.full_like(psi, F.L)) > F.r1
    good &= bounded
    a2 = bis(lambda s: R(s) - rd, c2, k2)
    a2 = np.where(R(k2) <= rd, k2, a2)
    h = np.sqrt(np.maximum(eps * eps - off * off, 0.0))
    u1, u2 = -h, h
    inU = np.maximum(0.0, np.minimum(u2, a2) - np.maximum(u1, c2))
    val = (k2 - a2) + inU - delta * (k2 - c2)
    # exclusion of V_eta
    X = np.stack([qx + c2 * dx, qy + c2 * dy])
    Z = np.stack([qx + k2 * dx, qy + k2 * dy])
    dX, dZ = X - F.x0[:, None], Z - F.z0[:, None]
    inV = (np.hypot(*dX) < eta) & (np.hypot(*dZ) < eta)
    d = np.stack([dx, dy])
    bX = (dX * d).sum(0)
    sh1 = bX + np.sqrt(np.maximum(bX ** 2 + eta ** 2 - (dX ** 2).sum(0), 0))   # shift of x backwards
    bZ = (dZ * d).sum(0)
    sh2 = bZ + np.sqrt(np.maximum(bZ ** 2 + eta ** 2 - (dZ ** 2).sum(0), 0))   # shift of z backwards
    F1 = val - delta * sh1
    F2 = val - (1 - delta) * np.minimum(sh2, k2 - a2) + delta * np.maximum(0, sh2 - (k2 - a2))
    val = np.where(inV, np.maximum(F1, F2), val)
    val = np.where(good, val, -INF)
    return val


def sup_over_lines(F, delta, eps, eta, npsi, noff, zoom=3):
    ps = np.linspace(0, 2 * np.pi, npsi, endpoint=False)
    of = np.linspace(-eps, eps, noff) if eps > 0 else np.zeros(1)
    P, O = np.meshgrid(ps, of, indexing="ij")
    v = sup_F(F, delta, eps, eta, P.ravel(), O.ravel())
    best = v.max()
    idx = np.argsort(v)[-12:]
    dp, do = 2 * np.pi / npsi, (2 * eps / (noff - 1) if eps > 0 else 0)
    cand = [(P.ravel()[i], O.ravel()[i]) for i in idx]
    for _ in range(zoom):
        new = []
        for (p0, o0) in cand:
            pp = p0 + np.linspace(-dp, dp, 25)
            oo = np.clip(o0 + np.linspace(-do, do, 9), -eps, eps) if eps > 0 else np.zeros(1)
            A, B = np.meshgrid(pp, oo, indexing="ij")
            vv = sup_F(F, delta, eps, eta, A.ravel(), B.ravel())
            j = int(np.argmax(vv))
            new.append((vv[j], A.ravel()[j], B.ravel()[j]))
        new.sort(reverse=True)
        best = max(best, new[0][0])
        cand = [(t[1], t[2]) for t in new[:4]]
        dp, do = dp / 8, do / 3
    return best


def loss(F, delta, eps, n=500):
    rd = delta * F.r0 + (1 - delta) * F.r1
    w0 = F.x0 + (1 - delta) * (F.z0 - F.x0)
    g = (np.arange(n) + 0.5) / n * 2 * eps - eps
    X, Y = np.meshgrid(w0[0] + g, w0[1] + g, indexing="ij")
    ins = ((X - w0[0]) ** 2 + (Y - w0[1]) ** 2 < eps ** 2) & (F.r(X, Y) <= rd)
    return float((F.dens(X, Y) * ins).sum() * (2 * eps / n) ** 2)


if __name__ == "__main__":
    for delta in (0.4, 0.7):
        for F in (disc_centre(), disc_boundary(), exp_family(), cone_family()):
            f0 = sup_over_lines(F, delta, 0.0, 0.0, 8000, 1)
            print(f"\n{F.name}, delta={delta}:  sup of F for A_0 itself = {f0:+.2e} (must be 0, at the needle)")
            for eta in (0.2, 0.1, 0.05):
                lo, hi = 0.0, 0.1
                for _ in range(14):
                    m = 0.5 * (lo + hi)
                    if sup_over_lines(F, delta, m, eta, 720, 9, zoom=2) <= 0:
                        lo = m
                    else:
                        hi = m
                e = 0.8 * lo
                chk = sup_over_lines(F, delta, e, eta, 4000, 25, zoom=3)
                full = sup_over_lines(F, delta, e, 0.0, 2000, 15, zoom=3)
                print(f"  eta={eta:5.2f}: largest eps ~ {lo:.3e} (eps/eta^2={lo/eta**2:.3f}); with eps={e:.3e}: "
                      f"sup F on the family = {chk:+.2e} (<=0), on C x K = {full:+.2e} (>0), "
                      f"mu(A^eps)-b = -{loss(F, delta, e):.2e}")
