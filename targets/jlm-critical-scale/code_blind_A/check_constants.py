# Curated by Paata Ivanisvili
"""Deterministic checks of constants used in blind_reconstruction_A.md.

(1) det(exp(-(i-j)^2/(2q^2)))_{n x n} = prod_{k<n} (1-exp(-k/q^2))^(n-k), and
    -log det <= n pi^2 q^2 / 6.
(2) sigma^2 = lim Var(Phi_T)/T = (1/4 pi^2) int -(1/2) log(1-exp(-t^2)) dt = c_1/(2 pi).
(3) Gaussian change of measure (Section 7.1): I(m) <= H(psi); compared with (8 pi^2/3) m^3.
(4) Upper bound for p_1 (Section 7.2), evaluated with all error terms kept, and the
    resulting lower bound for I; the two bounds must bracket (8 pi^2/3) x^3.
"""
import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import gammaln, erfc

pi = np.pi

print("(1) determinant")
mp.mp.dps = 80
for q in (1.0, 1.7, 2.5):
    for n in (5, 12, 20):
        A = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                A[i, j] = mp.exp(-mp.mpf((i - j) ** 2) / (2 * mp.mpf(q) ** 2))
        d = mp.log(mp.det(A))
        f = sum((n - k) * mp.log(1 - mp.exp(-mp.mpf(k) / mp.mpf(q) ** 2)) for k in range(1, n))
        assert abs(d - f) < mp.mpf(10) ** (-20)
        assert -f <= n * pi ** 2 * q ** 2 / 6
        print("   q=%.1f n=%2d  -log det/n = %.4f   pi^2 q^2/6 = %.4f" % (q, n, -f / n, pi ** 2 * q * q / 6))

print("(2) variance constant")
s2 = quad(lambda t: -np.log(-np.expm1(-t * t)), 0, 1)[0] + quad(lambda t: -np.log(-np.expm1(-t * t)), 1, 12)[0]
s2 = s2 / (4 * pi ** 2)                          # (1/4pi^2) * 2 * int_0^oo (1/2)(...)
c1 = float(mp.zeta(1.5)) / (4 * np.sqrt(pi))
print("   sigma^2 = %.10f, c_1/(2 pi) = %.10f, c_1 = %.10f" % (s2, c1 / (2 * pi), c1))

print("(3) Gaussian tilts: I(m) <= H; ratio to (8 pi^2/3) m^3 and (H-main)/(m log m)")


def tilt(w, b):
    w1 = np.sqrt(w * w + 2 * b)
    # everything divided by f(w)
    up = np.sqrt(pi / 2) * np.exp(w * w / 2) * erfc(w / np.sqrt(2)) if w < 20 else 1 / w - 1 / w ** 3
    lo = np.sqrt(pi / 2) * np.exp(w * w / 2) * erfc(w1 / np.sqrt(2)) if w1 < 20 else np.exp(-b) * (1 / w1 - 1 / w1 ** 3)
    mass = up + np.exp(-b) * (w + w1) + lo
    mom = 1 + np.exp(-b) * (w * w - w1 * w1) / 2 - np.exp(-b)
    H = quad(lambda l: (w * w - l * l) / 2 + b - 1 + np.exp(-(w * w - l * l) / 2 - b), -w1, w, limit=200)[0] / (2 * pi)
    return mom / mass / (2 * pi), H


for w in (2, 4, 8, 16, 32, 64):
    m, H = min((tilt(w, k * np.log(w)) for k in (2, 3, 4)), key=lambda t: t[1] / t[0] ** 3)
    main = 8 * pi ** 2 / 3 * m ** 3
    print("   omega=%3d m=%8.4f H=%12.4f  H/main=%.4f  (H-main)/(m log(2+m))=%.3f" % (w, m, H, H / main, (H - main) / (m * np.log(2 + m))))

print("(4) p_1(theta) <= B(theta); I(x) >= theta x - B(theta) at theta = 8 pi^2 x^2")


def bound_p1(theta, h):
    beta = theta / (2 * pi * h)
    pb = 1 + beta ** -2; pa = 2 * (1 + beta ** 2)
    eps = 1 / (2 * np.sqrt(2 * pi))
    a = beta / 2 * np.log(pa * beta / (2 * np.e * eps)) + 2 * eps / pa
    b1 = pb * beta
    q = (b1 + np.sqrt(b1 * b1 + 16)) / 4
    S = 1 + q * np.sqrt(2 * pi)
    b = q * (pi ** 2 * q * q / 6 + q ** -2 * np.log(S) + gammaln(q ** -2)) / pb
    return theta * h / (2 * pi) + a + b


for x in (1, 2, 4, 8, 16, 32):
    th = 8 * pi ** 2 * x * x
    B = bound_p1(th, pi * x)
    low = th * x - B
    main = 8 * pi ** 2 / 3 * x ** 3
    print("   x=%3d  lower bound/main = %.4f   (main-low)/(x log(2+x)) = %.3f   p1 bound/asymptotic = %.4f"
          % (x, low / main, (main - low) / (x * np.log(2 + x)), B / (th ** 1.5 / (3 * np.sqrt(2) * pi))))
