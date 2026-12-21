"""Level-2 evidence for Lemma K (blind reconstruction A2), Section 6.2.

Checks numerically:
  (1) the spectral identity  I_lin(R) := int int_{D(R)^2} J0(|x-y|) dx dy = 4 pi^2 R^2 J1(R)^2,
      so the linear term is O(R), versus int int |J0(|x-y|)| ~ R^{7/2} without cancellation;
  (2) the quadratic term  int int_{D(R)^2} J0(|x-y|)^2 dx dy ~ R^3;
  (3) for rectangles T = R*(-1,1)x(-1/2,1/2):  int_{S^1} |hat 1_T|^2 dsigma <= C R.
Evidence only. Run: nice -n 10 python3 k_spectral_l2.py > k_spectral_l2.out
"""
import numpy as np
from scipy import integrate, special


def lens_area(s, R):
    """Area of D(0,R) intersect D(z,R) for |z| = s <= 2R."""
    return 2 * R**2 * np.arccos(s / (2 * R)) - 0.5 * s * np.sqrt(max(4 * R**2 - s**2, 0.0))


def radial_double_integral(f, R):
    """int int_{D(R)^2} f(|x-y|) dx dy = int_0^{2R} f(s) A_R(s) 2 pi s ds."""
    pts = np.linspace(0, 2 * R, int(4 * R) + 2)
    total = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        val, _ = integrate.quad(lambda s: f(s) * lens_area(s, R) * 2 * np.pi * s, a, b, limit=200)
        total += val
    return total


def hat_rect_sq(t, R, al, be):
    l1, l2 = np.cos(t), np.sin(t)

    def sinc_part(L, l):
        if abs(l) < 1e-14:
            return 2 * L
        return 2 * np.sin(L * l) / l

    return (sinc_part(R * al, l1) * sinc_part(R * be, l2)) ** 2


def main():
    print("(1)+(2) discs: R, I_lin, 4pi^2R^2J1(R)^2, I_lin/R, I_abs/R^3.5, I_quad/R^3")
    for R in [5.0, 10.0, 20.0, 40.0, 80.0]:
        I_lin = radial_double_integral(lambda s: special.j0(s), R)
        pred = 4 * np.pi**2 * R**2 * special.j1(R) ** 2
        I_abs = radial_double_integral(lambda s: abs(special.j0(s)), R)
        I_quad = radial_double_integral(lambda s: special.j0(s) ** 2, R)
        print(f"{R:6.1f} {I_lin: .6e} {pred: .6e} {I_lin / R: .4f} {I_abs / R**3.5: .4f} {I_quad / R**3: .4f}")
    print("(3) rectangles R*(-1,1)x(-1/2,1/2): R, int_{S^1}|hat 1_T|^2 dsigma, ratio / R")
    for R in [10.0, 20.0, 40.0, 80.0, 160.0]:
        n = int(400 * R)
        ts = np.linspace(0, 2 * np.pi, n, endpoint=False)
        vals = np.array([hat_rect_sq(t, R, 1.0, 0.5) for t in ts])
        I = vals.sum() * (2 * np.pi / n)
        print(f"{R:6.1f} {I: .6e} {I / R: .4f}")


if __name__ == "__main__":
    main()
