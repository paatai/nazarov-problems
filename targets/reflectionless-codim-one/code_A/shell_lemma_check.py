"""Numerical sanity check of the shell lemma behind Claim 1b (evidence only, not proof).

For x uniformly distributed on the sphere S_r and y on S_rho (normalized surface measures) set

    J(r, rho) = E[(x - y) . y |x - y|^{-s-1}].

Shell lemma (constructor_A.md, Lemma C.2): for 0 < s < d-1 and all r, rho > 0,

    J(r, rho) = -(d-1-s) rho^{2-d} int_0^rho t^{d-1} F_r(t) dt < 0,
    F_r(t)    = E[|x - t e|^{-s-1}]   (x uniform on S_r, e a fixed unit vector),

and J(rho, rho) = -(1/2) E[|x - y|^{1-s}] (x, y independent uniform on S_rho).

The script evaluates J directly (one angular integral) and through the flux formula, checks the sign on a
grid, checks the diagonal identity, evaluates G(1) = int J(r, 1) dnu(r) for the homogeneous example
mu = |x|^{s-d} dx (dnu = omega_d r^{s-1} dr), and runs a control with s in (d-1, d), where the lemma is
not claimed and J indeed changes sign.
"""
import math
import warnings

from scipy import integrate

warnings.simplefilter("ignore", integrate.IntegrationWarning)
QUAD = dict(limit=1000, epsabs=1e-13, epsrel=1e-11)


def angular_density_norm(d):
    """1 / int_0^pi sin^{d-2}(theta) d theta."""
    return 1.0 / integrate.quad(lambda t: math.sin(t) ** (d - 2), 0.0, math.pi, **QUAD)[0]


def J_direct(r, rho, d, s, cd):
    def f(t):
        h2 = math.sin(t / 2.0) ** 2
        dist2 = (r - rho) ** 2 + 4.0 * r * rho * h2
        num = rho * ((r - rho) - 2.0 * r * h2)
        return num * dist2 ** (-(s + 1) / 2.0) * math.sin(t) ** (d - 2)

    if abs(r - rho) < 1e-15:
        # on the diagonal (x - y).y = -|x - y|^2 / 2 exactly; use the integrable closed form
        def g(t):
            return -0.5 * (4.0 * rho * rho * math.sin(t / 2.0) ** 2) ** ((1 - s) / 2.0) * math.sin(t) ** (d - 2)

        return cd * integrate.quad(g, 0.0, math.pi, **QUAD)[0]
    th = min(math.pi / 2, abs(r - rho) / max(r, rho))
    pts = [p for p in (th, 4 * th) if p < math.pi]
    return cd * integrate.quad(f, 0.0, math.pi, points=pts, **QUAD)[0]


def F_r(t, r, d, s, cd):
    def f(th):
        dist2 = (t - r) ** 2 + 4.0 * r * t * math.sin(th / 2.0) ** 2
        return dist2 ** (-(s + 1) / 2.0) * math.sin(th) ** (d - 2)

    th0 = min(math.pi / 2, abs(t - r) / max(r, t))
    pts = [p for p in (th0, 4 * th0) if p < math.pi]
    return cd * integrate.quad(f, 0.0, math.pi, points=pts, **QUAD)[0]


def J_flux(r, rho, d, s, cd):
    g = lambda t: t ** (d - 1) * F_r(t, r, d, s, cd)
    if r < rho:
        val = integrate.quad(g, 0.0, r, **QUAD)[0] + integrate.quad(g, r, rho, **QUAD)[0]
    else:
        val = integrate.quad(g, 0.0, rho, **QUAD)[0]
    return -(d - 1 - s) * rho ** (2 - d) * val


def J_diag_identity(rho, d, s, cd):
    g = lambda t: (4.0 * rho * rho * math.sin(t / 2.0) ** 2) ** ((1 - s) / 2.0) * math.sin(t) ** (d - 2)
    return -0.5 * cd * integrate.quad(g, 0.0, math.pi, **QUAD)[0]


def sphere_area(m):
    """H^{m-1}(S^{m-1}) for the unit sphere in R^m."""
    return 2.0 * math.pi ** (m / 2.0) / math.gamma(m / 2.0)


def G_homogeneous(d, s, cd):
    """G(1) = int_0^infty J(r, 1) omega_d r^{s-1} dr for mu = |x|^{s-d} dx."""
    f = lambda r: J_direct(r, 1.0, d, s, cd) * r ** (s - 1)
    pieces = [(0.0, 0.5), (0.5, 0.999), (0.999, 1.0), (1.0, 1.001), (1.001, 2.0), (2.0, 50.0), (50.0, math.inf)]
    tot = 0.0
    for a, b in pieces:
        tot += integrate.quad(f, a, b, limit=400, epsabs=1e-11, epsrel=1e-9)[0]
    return sphere_area(d) * tot


def main():
    radii = [0.3, 0.8, 0.97, 1.0, 1.03, 1.5, 4.0]
    cases = [(3, 0.5), (3, 1.0), (3, 1.5), (3, 1.9), (4, 0.7), (4, 1.5), (4, 2.5), (4, 2.9), (5, 3.3)]
    worst_rel = 0.0
    all_negative = True
    print("Shell lemma check: J(r,1) by direct angular integral vs flux formula")
    for d, s in cases:
        cd = angular_density_norm(d)
        row = []
        for r in radii:
            jd = J_direct(r, 1.0, d, s, cd)
            jf = J_flux(r, 1.0, d, s, cd)
            rel = abs(jd - jf) / abs(jd)
            worst_rel = max(worst_rel, rel)
            all_negative = all_negative and jd < 0 and jf < 0
            row.append(f"{jd:+.6f}")
        diag = J_diag_identity(1.0, d, s, cd)
        jd1 = J_direct(1.0, 1.0, d, s, cd)
        print(f"d={d} s={s}: J(r,1) for r in {radii} = {row};  J(1,1) closed form {diag:+.8f}")
        assert abs(diag - jd1) < 1e-8
    print(f"max relative discrepancy direct vs flux = {worst_rel:.2e}; all values negative: {all_negative}")

    print("\nHomogeneous example mu = |x|^{s-d} dx (growth r^s, rotation invariant): G(1) = int J(r,1) dnu(r)")
    for d, s in [(3, 1.5), (4, 1.5), (4, 2.5), (5, 3.5)]:
        cd = angular_density_norm(d)
        print(f"d={d} s={s}: G(1) = {G_homogeneous(d, s, cd):+.6f}  (lemma predicts < 0)")

    print("\nControl outside the claimed range (s in (d-1,d)): J(r,1) changes sign")
    for d, s in [(3, 2.5), (4, 3.5)]:
        cd = angular_density_norm(d)
        vals = [J_direct(r, 1.0, d, s, cd) for r in radii]
        print(f"d={d} s={s}: " + ", ".join(f"r={r}: {v:+.5f}" for r, v in zip(radii, vals)))


if __name__ == "__main__":
    main()
