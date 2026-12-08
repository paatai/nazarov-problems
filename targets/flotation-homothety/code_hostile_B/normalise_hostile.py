"""Empirical check of Lemma B5 (normalisation) of constructor_B.md.

For random origin-symmetric L with h_L = 1 + f_1 (trigonometric polynomial), find a symmetric traceless S = S_z
with hat(h_{e^S L})_{+-2} = 0, put t = 1/hat(h_{e^S L})_0 and f = t h_{e^S L} - 1.
Part 1: ||f_1||_sup = 0.06 (the Step 2 argument only uses the sup norm): check |z| = ||S||_op < 3||f_1||_sup and t^{-1} > 0.78,
        and report ||f||_{C^4}/||f_1||_{C^4}.
Part 2: ||f_1||_{C^9} = 0.06 (sum norm, as in the paper): report ||f||_{C^9}/||f_1||_{C^9}, an empirical lower bound for C_9.
Derivatives are spectral and band-limited to |k| <= KB, because k^9 amplifies rounding noise at high frequencies.
"""
import numpy as np
from scipy.optimize import fsolve

NG = 2048
TH = np.arange(NG) * 2 * np.pi / NG
KF = np.fft.fftfreq(NG, d=1.0 / NG)


def trig_eval(coef, x):
    out = np.zeros_like(x, dtype=float) + coef.get(0, 0.0).real
    for k, c in coef.items():
        if k > 0:
            out += 2 * (c * np.exp(1j * k * x)).real
    return out


def cnorm(vals, M, KB):
    F = np.fft.fft(vals)
    F[np.abs(KF) > KB] = 0.0
    return sum(np.max(np.abs(np.fft.ifft(F * (1j * KF) ** j).real)) for j in range(M + 1))


def h_transformed(coef, z):
    x, y = z.real, z.imag
    S = np.array([[x, y], [y, -x]])
    nu = abs(z)
    E = np.eye(2) if nu == 0 else np.cosh(nu) * np.eye(2) + np.sinh(nu) / nu * S
    v = E @ np.vstack([np.cos(TH), np.sin(TH)])
    return np.hypot(v[0], v[1]) * (1.0 + trig_eval(coef, np.arctan2(v[1], v[0])))


def mode(vals, k):
    return np.fft.fft(vals)[k % NG] / NG


def normalise(cf):
    def eqs(p):
        m2 = mode(h_transformed(cf, p[0] + 1j * p[1]), 2)
        return [m2.real, m2.imag]
    c2 = cf.get(2, 0.0)
    sol = fsolve(eqs, [-2 * c2.real, 2 * c2.imag], xtol=1e-14)
    z = sol[0] + 1j * sol[1]
    h = h_transformed(cf, z)
    t = 1.0 / mode(h, 0).real
    return z, t, t * h - 1.0


rng = np.random.default_rng(20261208)
print("Lemma B5 empirical check (grid %d)" % NG)
print("Part 1: ||f_1||_sup = 0.06")
print("  kmax  min(h+h'')  |z|=||S||  |z|/(3||f1||_sup)  1/t     |f^_0|,|f^_2| after   ||f||_C4/||f1||_C4")
w1 = 0.0
for trial in range(16):
    kmax = [4, 6, 8, 10][trial % 4]
    coef = {k: (rng.normal() if k == 0 else rng.normal() + 1j * rng.normal()) for k in range(0, kmax + 1, 2)}
    coef[2] = coef[2] * 3.0
    base = trig_eval(coef, TH)
    s = 0.06 / np.max(np.abs(base))
    cf = {k: s * c for k, c in coef.items()}
    f1 = trig_eval(cf, TH)
    F1 = np.fft.fft(f1); r1 = 1 + np.fft.ifft(F1 * (1 - KF ** 2)).real
    if r1.min() <= 0:
        print("  (non-convex sample skipped)")
        continue
    z, t, f = normalise(cf)
    ratio = cnorm(f, 4, 120) / cnorm(f1, 4, 120)
    w1 = max(w1, ratio)
    print(f"  {kmax:4d}  {r1.min():9.3f}  {abs(z):9.4f}  {abs(z)/0.18:12.3f}     {1/t:7.4f}   "
          f"{abs(mode(f,0)):.1e}, {abs(mode(f,2)):.1e}      {ratio:8.4f}")
print("  largest ||f||_C4/||f1||_C4 = %.4f" % w1)

print("Part 2: ||f_1||_{C^9} = 0.06 (sum norm); band limit KB = 2 kmax + 12")
print("  kmax  ||f1||_sup   |z|        |f^_0|,|f^_2| after   ||f||_C9/||f1||_C9")
w2 = 0.0
for trial in range(16):
    kmax = [4, 6, 8, 10][trial % 4]
    KB = 2 * kmax + 12
    coef = {k: (rng.normal() if k == 0 else rng.normal() + 1j * rng.normal()) for k in range(0, kmax + 1, 2)}
    if trial >= 8:
        for k in coef:
            if k >= 4:
                coef[k] = coef[k] * 4.0 ** (-(k - 2))
    base = trig_eval(coef, TH)
    s = 0.06 / cnorm(base, 9, KB)
    cf = {k: s * c for k, c in coef.items()}
    f1 = trig_eval(cf, TH)
    z, t, f = normalise(cf)
    ratio = cnorm(f, 9, KB) / cnorm(f1, 9, KB)
    w2 = max(w2, ratio)
    print(f"  {kmax:4d}  {np.max(np.abs(f1)):9.3e}  {abs(z):9.3e}   {abs(mode(f,0)):.1e}, {abs(mode(f,2)):.1e}          {ratio:8.4f}")
print("  largest ||f||_C9/||f1||_C9 = %.4f (an empirical lower bound for C_9)" % w2)
