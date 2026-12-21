# Curated by Paata Ivanisvili
"""Numerical check of the explicit cubic symbol of H_A (evidence; the exact symbolic proof is in cubic_symbolic.py).

Plane waves x_j = xi_1 e^{i f1 j} + xi_2 e^{i f2 j} + xi_3 e^{i f3 j}, f1+f2+f3 = 0 or pi (mod 2 pi),
x_{2n} = 2 dp_n, x_{2n+1} = dq_n.  Coefficient of xi_1 xi_2 xi_3 in H_A, per unit n.
Conjecture: = -(c) sum_i a(f_i) prod_{l != i} t(f_l/2), t = cot (sum = 0) or tan (sum = pi) up to sign.
"""
import numpy as np
from check_limit import cos_coeffs
from numpy.polynomial import polynomial as P
import itertools


def H_per(x, s):
    """x of even period 2M: H_A per period (complex x allowed)."""
    M = len(x) // 2
    K = len(s) - 1
    dp = x[0::2] / 2
    dq = x[1::2]
    p = 1 + dp
    # diagonal of T_k(J) on the line by banded periodic arithmetic
    def zero():
        return np.zeros((2 * K + 3, M), dtype=complex)
    off = K + 1

    def mulJ(X):
        Y = zero()
        for d in range(-K - 1, K + 2):
            i = d + off
            Y[i] += dq * X[i]
            if i + 1 < 2 * K + 3:
                Y[i] += p * np.roll(X[i + 1], 1)
            if i - 1 >= 0:
                Y[i] += np.roll(p, -1) * np.roll(X[i - 1], -1)
        return Y
    T0 = zero(); T0[off] = 2
    T1 = zero(); T1[off] = dq; T1[off + 1] = np.roll(p, -1); T1[off - 1] = p
    tau = [0, np.sum(dq)]
    A, B = T0, T1
    for k in range(2, K + 1):
        C = mulJ(B) - A
        tau.append(np.sum(C[off])); A, B = B, C
    val = -s[0] * np.sum(np.log(p))
    for k in range(1, K + 1):
        val -= 0.5 * s[k] / k * tau[k]
    return val


def coeff(fs, s, M, r=0.02, L=6):
    j = np.arange(2 * M)
    w = np.exp(2j * np.pi * np.arange(L) / L)
    d = len(fs)
    tot = 0
    for idx in itertools.product(range(L), repeat=d):
        x = sum(r * w[i] * np.exp(1j * f * j) for i, f in zip(idx, fs))
        tot += H_per(x, s) * np.prod([w[i] ** -1 for i in idx])
    return tot / L ** d / r ** d / M


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    M = 12
    A = np.array([0.3, -0.2, 0.5, 0.7, 0.1])
    s = cos_coeffs(A)
    a = lambda f: P.polyval(2 * np.cos(f), A)
    for (m1, m2, shift) in [(1, 2, 0), (3, 5, 0), (2, 7, 0), (1, 2, 1), (3, 5, 1), (4, 5, 1)]:
        f1 = 2 * np.pi * m1 / (2 * M); f2 = 2 * np.pi * m2 / (2 * M)
        f3 = -(f1 + f2) + np.pi * shift
        val = coeff([f1, f2, f3], s, M)
        t = (lambda u: 1 / np.tan(u / 2)) if shift == 0 else (lambda u: np.tan(u / 2))
        form = a(f1) * t(f2) * t(f3) + a(f2) * t(f1) * t(f3) + a(f3) * t(f1) * t(f2)
        print(shift, m1, m2, val, form, val / form)
    # quadratic symbol check
    f1 = 2 * np.pi * 5 / (2 * M)
    print("quad", coeff([f1, -f1], s, M), 2 * a(f1), "(x-hat pairing: 1/2 a |x|^2 per j, 2 j per n, 2 orderings)")
    # degenerate resonant triples used in (11.1) and Lemma 5.1
    f2 = 2 * np.pi * 5 / (2 * M)
    base = P.polymul([-2 * np.cos(f2), 1.0], [-2 * np.cos(f2), 1.0])
    A0 = P.polymul(base, P.polymul([-2.0, 1.0], [-2.0, 1.0]))      # double zeros at theta and at 2
    A1 = P.polymul(base, P.polymul([2.0, 1.0], [2.0, 1.0]))        # double zeros at theta and at -2
    s0, s1 = cos_coeffs(A0), cos_coeffs(A1)
    print("zeros at 2, theta:   (0,th,-th)", abs(coeff([0, f2, -f2], s0, M)), " (0,th,-th-pi)", abs(coeff([0, f2, -f2 - np.pi], s0, M)),
          " (0,0,pi)", abs(coeff([0, 0, np.pi], s0, M)), " (0,0,0)", abs(coeff([0, 0, 0], s0, M)))
    print("zeros at -2, theta:  (pi,th,-th-pi)", abs(coeff([np.pi, f2, -f2 - np.pi], s1, M)), " (pi,th,-th)", abs(coeff([np.pi, f2, -f2], s1, M)),
          " (pi,pi,0)", abs(coeff([np.pi, np.pi, 0], s1, M)))
    print("for comparison, no zeros:", abs(coeff([0, f2, -f2], s, M)), abs(coeff([0, 0, 0], s, M)))
