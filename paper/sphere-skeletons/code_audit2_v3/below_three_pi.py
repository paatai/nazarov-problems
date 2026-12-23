# Curated by Paata Ivanisvili
# Second paper audit of version 3: test of the optional addition "alpha < 3 pi" (Question 13.4).
# Phi(zeta) = c zeta - eps zeta^3, sink s0 = 1, b = -1.  The proof uses, with rho = 4|Phi'|^2/(1+|Phi|^2)^2,
#   v_rr(b)/k = -rho(-1) + sum_{m>=1} m (-1)^m M_m + Area/(4 pi),   M_m = int_0^1 rho_m(r) r^{m+1} dr,
# where rho(r e^{i phi}) = sum_m rho_m(r) cos(m phi), and its first variation at c^2 = 3, eps = 0.
import numpy as np

x, w = np.polynomial.legendre.leggauss(120)
R, WR = 0.5 * (x + 1), 0.5 * w
NT = 512
TH = 2 * np.pi * np.arange(NT) / NT


def rho(z, c, eps):
    P, dP = c * z - eps * z ** 3, c - 3 * eps * z ** 2
    return 4 * np.abs(dP) ** 2 / (1 + np.abs(P) ** 2) ** 2


def area(c, eps):
    z = R[:, None] * np.exp(1j * TH)
    return (rho(z, c, eps) * (WR * R)[:, None]).sum() * 2 * np.pi / NT


def normal_second_derivative(c, eps, mmax=120):
    z = R[:, None] * np.exp(1j * TH)
    F = np.fft.rfft(rho(z, c, eps), axis=1).real / NT
    s = 0.0
    for m in range(1, mmax):
        s += m * (-1) ** m * (2 * F[:, m] * R ** (m + 1) * WR).sum()
    return -rho(np.array(-1.0 + 0j), c, eps) + s + area(c, eps) / (4 * np.pi)


def slope(xx, c, eps):
    """d/dx v(-x) / k from (8.7): real axis, by quadrature in coordinates centred at -x (automorphism of the disc)."""
    a = -xx
    z = R[:, None] * np.exp(1j * TH)
    T = (z + a) / (1 + a * z)
    dT = (1 - a * a) / (1 + a * z) ** 2
    q = rho(T, c, eps) * np.abs(dT) ** 2 * (WR * R)[:, None] * 2 * np.pi / NT
    # (8.8) for Phi o T, s1 = 1: Re(2 d_zeta (v o T)(0)) = (k/(2 pi)) (Re int (1/w + conj w) rho - 2 int rho)
    g = (((1 / z + z.conj()) * q).sum().real - 2 * q.sum()) / (2 * np.pi)
    return -g / (1 - a * a)


s3 = np.sqrt(3)
print("caps, v_rr(b)/k against c^2(c^2-3)/(1+c^2)^2:",
      max(abs(normal_second_derivative(c, 0.0) - c * c * (c * c - 3) / (1 + c * c) ** 2) for c in (0.7, 1.5, s3, 2.0, 2.4)))
h = 1e-4
print("first variation in eps at c^2 = 3: v_rr(b)/k:", (normal_second_derivative(s3, h) - normal_second_derivative(s3, -h)) / (2 * h), " expected sqrt(3)/4 =", s3 / 4,
      "; area:", (area(s3, h) - area(s3, -h)) / (2 * h), " expected 0")
print("first variation in c   at c^2 = 3: v_rr(b)/k:", (normal_second_derivative(s3 + h, 0) - normal_second_derivative(s3 - h, 0)) / (2 * h), " expected 3 sqrt(3)/8 =", 3 * s3 / 8,
      "; area/pi:", (area(s3 + h, 0) - area(s3 - h, 0)) / (2 * h) / np.pi, " expected sqrt(3)/2 =", s3 / 2)
for eps in (0.02, 0.05, 0.1, 0.2):
    c = s3 - eps / 2
    A, F = area(c, eps) / np.pi, normal_second_derivative(c, eps)
    xs = np.linspace(0.0, 0.98, 50)
    g = np.array([slope(t, c, eps) for t in xs])
    sg = np.where(np.sign(g[:-1]) != np.sign(g[1:]))[0]
    root = None
    if len(sg):
        lo, hi = xs[sg[-1]], xs[sg[-1] + 1]
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if slope(mid, c, eps) > 0:
                lo = mid
            else:
                hi = mid
        root = -lo
    print(f"c = sqrt(3) - {eps / 2}, eps = {eps}: area = {A:.5f} pi, v_rr(b)/k = {F:.5f}, critical point on the real axis: {root}")
