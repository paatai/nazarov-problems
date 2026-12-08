"""Independent checks by paper auditor 1 (evidence only; single-threaded).

1. Appendix A, image measures: max over |z| = 0.8 of |G|, G = M_{3/4}(z^4) M_{8/9}(z^8) M_{15/16}(z^16), M_s(u) = (s-u)/(1-su),
   and the rigorous bound prod_j (s_j + r_j)/(1 + s_j r_j), r_j = 0.8^(2^j), since max_{|u|=r} |M_s(u)| = (s+r)/(1+sr).
2. Lemma 5.2: the lens angle alpha = pi - arccos(delta/2) at the corners of D cap D(zeta_0, delta); for delta <= 1/2,
   alpha + eps < 3 alpha / 2 < pi, so the principal branch of the power is continuous on the sector.
3. Remark 5.5(i): kappa = |d beta / d theta| at theta_+ for the automorphism with a = 1/2, and 2/sqrt(2 kappa).
4. Appendix A, family S_w: c_n = e^{-nw} L_n^{(-1)}(2nw) evaluated from the explicit finite sum
   L_n^{(-1)}(x) = sum_{j=1}^n binom(n-1, j-1) (-x)^j / j!  in exact rational arithmetic (x = 2nw rational), so no
   cancellation error; compared with the values quoted in the paper.
5. Example 7.2(b): direct FFT check of c_n for S_1 at n = 100 (Cauchy integral on |z| = 1 - 1/n).

Run: OMP_NUM_THREADS=1 python3 audit1_checks.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

from fractions import Fraction
from math import comb

import mpmath as mp
import numpy as np


def M(s, u):
    return (s - u) / (1 - s * u)


def check_G():
    th = np.linspace(0.0, 2 * np.pi, 2_000_000, endpoint=False)
    z = 0.8 * np.exp(1j * th)
    G = M(0.75, z ** 4) * M(8 / 9, z ** 8) * M(15 / 16, z ** 16)
    bound = 1.0
    for s, p in [(0.75, 4), (8 / 9, 8), (15 / 16, 16)]:
        r = 0.8 ** p
        bound *= (s + r) / (1 + s * r)
    return [f"(1) max_|z|=0.8 |G| on a 2e6-point grid = {np.abs(G).max():.5f}; rigorous product bound = {bound:.5f} (< 0.8)"]


def check_lens_angle():
    out = []
    for delta in [0.1, 0.25, 0.5]:
        alpha = np.pi - np.arccos(delta / 2)
        out.append(f"(2) delta={delta}: lens angle alpha={alpha:.4f} rad, 3*alpha/2={1.5 * alpha:.4f} (< pi={np.pi:.4f})")
    # numerical cross-check of the corner angle for delta = 1/2: angle between inward normals of the two discs
    delta = 0.5
    zeta0 = 1.0 + 0j
    x = 1 - delta ** 2 / 2          # intersection points of |z| = 1 and |z - 1| = delta have Re z = 1 - delta^2/2
    p = complex(x, np.sqrt(1 - x * x))
    t1 = 1j * p                      # tangent of the unit circle at p
    t2 = 1j * (p - zeta0)            # tangent of the small circle at p
    # interior angle of the lens = pi - angle between the radii
    ang_radii = np.arccos(np.real(np.conj(p - 0) * (p - zeta0)) / (abs(p) * abs(p - zeta0)))
    out.append(f"(2) delta=0.5 cross-check: angle between radii at the corner = {ang_radii:.4f} = arccos(1/4) = "
               f"{np.arccos(0.25):.4f}; lens angle = {np.pi - ang_radii:.4f}; tangents {t1:.3f}, {t2:.3f}")
    return out


def check_kappa():
    a = 0.5
    th = np.arccos(a)
    beta = lambda t: (1 - a * a) / (1 - 2 * a * np.cos(t) + a * a)
    h = 1e-6
    kappa_num = abs(beta(th + h) - beta(th - h)) / (2 * h)
    kappa = 2 * a / np.sqrt(1 - a * a)
    return [f"(3) beta(theta_+)={beta(th):.12f}; kappa formula 2a/sqrt(1-a^2)={kappa:.6f}, numerical={kappa_num:.6f}; "
            f"2/sqrt(2 kappa)={2 / np.sqrt(2 * kappa):.5f}"]


def laguerre_m1_exact(n, x):
    total = Fraction(0)
    fact = 1
    xp = Fraction(1)
    for j in range(1, n + 1):
        fact *= j
        xp *= -x
        total += comb(n - 1, j - 1) * xp / fact
    return total


def check_laguerre():
    mp.mp.dps = 50
    quoted = {
        Fraction(1): "0.077,0.054,0.0092,0.027",
        Fraction(19, 10): "0.127,0.071,0.043,0.019",
        Fraction(2): "0.121,0.096,0.076,0.061",
        Fraction(21, 10): "0.019,0.0031,1.2e-4,2.4e-7",
        Fraction(3): "4.9e-20,...,1.1e-146",
    }
    out = []
    for w, q in quoted.items():
        vals = []
        for n in [100, 200, 400, 800]:
            L = laguerre_m1_exact(n, 2 * n * w)
            c = mp.mpf(L.numerator) / mp.mpf(L.denominator) * mp.e ** (-n * mp.mpf(w.numerator) / w.denominator)
            vals.append(c)
        s = ", ".join(mp.nstr(abs(v), 4) for v in vals)
        extra = ""
        if w == 2:
            extra = "; n^(1/3)|c_n| = " + ", ".join(mp.nstr(abs(v) * mp.mpf(n) ** (mp.mpf(1) / 3), 4)
                                                     for v, n in zip(vals, [100, 200, 400, 800]))
        out.append(f"(4) w={float(w)}: |c_n| (n=100,200,400,800) = {s}   [paper: {q}]{extra}")
    return out


def check_fft_S1(n=100):
    r = 1 - 1 / n
    N = 2 ** int(np.ceil(np.log2(32 * n)))
    z = r * np.exp(2j * np.pi * np.arange(N) / N)
    f = np.exp(-n * (1 + z) / (1 - z))
    c = (np.fft.fft(f) / N)[n] / r ** n
    L = laguerre_m1_exact(n, 2 * n)
    exact = float(mp.mpf(L.numerator) / L.denominator * mp.e ** (-n))
    return [f"(5) S_1, n={n}: FFT c_n = {c.real:+.15f}{c.imag:+.1e}i, exact = {exact:+.15f}, diff = {abs(c - exact):.1e}"]


if __name__ == "__main__":
    lines = check_G() + check_lens_angle() + check_kappa() + check_laguerre() + check_fft_S1()
    print("\n".join(lines))
