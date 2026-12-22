# Curated by Paata Ivanisvili
# Numerical checks (evidence only, not proof) for the blind reconstruction A:
#   1. Lemma 1:  xi*theta^k + p_{-k-1} is an integer for all k (xi = 1/P'(theta)).
#   2. Claim P2: the closed formulas for Lambda(P) against an independent computation of ||1/P||
#      (Fourier coefficients of 1/P on the unit circle by FFT, no use of the roots).
#   3. Claim P3: Lambda_1+Lambda_2 < 1 and d_a+d_b > 1 for all listed pairs, D = 2..60.
#   4. The inequality Lambda(P) >= 1/(theta-1) for theta >= 2 (consistency of P1 with P5).
# Run: nice -n 10 python3 check_lambda.py
import random
import numpy as np
from mpmath import mp, mpf, polyroots, sqrt, log, floor

mp.dps = 120


def lam_fft(c, N=1 << 15):
    """||1/P|| from samples on the circle; c = coefficients, leading one first."""
    z = np.exp(2j * np.pi * np.arange(N) / N)
    f = 1.0 / np.polyval(np.array(c, dtype=float), z)
    return float(np.sum(np.abs(np.fft.fft(f) / N)))


def roots(c):
    r = polyroots([mpf(x) for x in c], maxsteps=2000, extraprec=600)
    big = [x for x in r if abs(x) > 1]
    assert len(big) == 1 and abs(big[0].imag) < mpf(10) ** (-80) and big[0].real > 1
    th = big[0].real
    small = [x for x in r if abs(x) < 1]
    assert len(small) == len(c) - 2
    return th, small


def dP(c, x):
    n = len(c) - 1
    return sum(mpf(a) * (n - i) * x ** (n - i - 1) for i, a in enumerate(c[:-1]))


def check_lemma1(c, K=40):
    th, small = roots(c)
    xi = 1 / dP(c, th)
    assert xi > 0
    D = len(c) - 1
    # integers t_k from the recursion P(S)t = 0, t_0=...=t_{D-2}=0, t_{D-1}=1
    t = [0] * (D - 1) + [1]
    while len(t) <= K:
        t.append(-sum(c[i] * t[-i] for i in range(1, D + 1)))
    err = mpf(0)
    for k in range(K + 1):
        p = sum(r ** k / dP(c, r) for r in small) if small else mpf(0)
        err = max(err, abs(xi * th ** k + p - t[k]))
    return float(err)


def quad(A, B):
    De = (mpf(A) ** 2 + 4 * B) ** mpf("0.5")
    return float(A / (De * (De - B - 1)))


print("1. Lemma 1, max error of xi*theta^k + p_{-k-1} - t_k, k <= 40")
for c in ([1, -3], [1, -3, -1], [1, -4, -1], [1, -3, 1], [1, -2, -1], [1, -5, 0, 1], [1, -4, 0, 0, 1],
          [1, -5, 0, 0, 0, -1], [1, -3, -2, -1], [1, -7, 2, -1, 1]):
    print("   ", c, "%.1e" % check_lemma1(c))

print("2. Lambda: FFT value against the formulas")
for c in ([1, -3], [1, -4], [1, -7], [1, -3, 1], [1, -5, 2], [1, -6, 5, -1]):
    th, small = roots(c)
    pos = all(abs(r.imag) < 1e-50 and r.real > 0 for r in small)
    print("    (i)  ", c, "conjugates positive:", pos, lam_fft(c), 1 / abs(sum(c)))
for A in range(1, 8):
    for B in range(1, A + 1):
        a, b = lam_fft([1, -A, -B]), quad(A, B)
        assert abs(a - b) < 1e-9, (A, B, a, b)
print("    (ii)  all 1 <= B <= A <= 7: agreement to 1e-9")
random.seed(1)
worst = 0
for _ in range(400):
    D = random.randint(2, 7)
    a = [random.randint(-2, 2) for _ in range(D - 1)]          # a_{D-2},...,a_0
    if a[-1] == 0:
        a[-1] = random.choice([-1, 1])
    s = sum(map(abs, a))
    A = s + random.randint(2, 5)
    c = [1, -A] + a
    L = lam_fft(c)
    th = max(np.roots(c).real)
    assert L <= 1 / (A - 1 - s) + 1e-9 and abs(th - A) <= s / th + 1e-9
    assert L >= 1 / (th - 1) - 1e-9
    if min(a) >= 0:
        assert abs(L - 1 / (A - 1 - s)) < 1e-9
    worst = max(worst, L * (A - 1 - s))
print("    (iii) 400 random polynomials: bound, equality case and |theta-A| <= s/theta hold; max ratio %.6f" % worst)

print("3. Claim P3")


def pair(c1, c2, name):
    t1, _ = roots(c1)
    t2, _ = roots(c2)
    L = lam_fft(c1) + lam_fft(c2)
    d = log(2) / log(t1) + log(2) / log(t2)
    assert L < 1 and d > 1 and t1 > 2 and t2 > 2
    return L, float(d)


for name, c1, A, a0 in (("(i)  3, x^D-5x^(D-1)+1", [1, -3], 5, 1), ("(i)  3, x^D-5x^(D-1)-1", [1, -3], 5, -1),
                        ("(ii) 4, x^D-4x^(D-1)+1", [1, -4], 4, 1),
                        ("(iii) (3+sqrt13)/2, x^D-5x^(D-1)+1", [1, -3, -1], 5, 1)):
    V = [pair(c1, [1, -A] + [0] * (D - 2) + [a0], name) for D in list(range(2, 13)) + [20, 40, 60]]
    print("    %-40s max Lambda-sum %.6f, min dimension sum %.6f" % (name, max(v[0] for v in V), min(v[1] for v in V)))
print("    (iii) (3+sqrt13)/2, 2+sqrt5", pair([1, -3, -1], [1, -4, -1], ""))

print("4. P5 example: (1/a-2)(1/b-2) =", float((sqrt(2) - 1) * (sqrt(5) - 1) / 2),
      " Lambda-sum =", lam_fft([1, -2, -1]) + lam_fft([1, -3, 1]))
