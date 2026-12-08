"""Numerical check of the conjectured limit formula (evidence only).

  lim_n ||S^{*n} C_phi S^n 1||^2 = lim_n sum_{k>=n} |hat{phi^n}(k)|^2 = m(E cap {beta > 1}).

S_n is computed as  int_T |phi|^{2n} dm - sum_{k<n} |hat{phi^n}(k)|^2, where the low coefficients are
computed on the circle |z| = r < 1 (c_k r^k = mean_t phi(r e^{it})^n e^{-ikt}); since every Fourier
coefficient of phi^n has modulus <= 1, the aliasing error of c_k r^k is <= r^M/(1-r^M).
Single-threaded (numpy pocketfft).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np


def low_coeffs(phi, n, M=2**17, L=30.0):
    r = 1.0 - L / M
    t = 2 * np.pi * np.arange(M) / M
    z = r * np.exp(1j * t)
    w = phi(z)
    # phi^n via log to avoid repeated multiplication cost; phi has no zeros issue: use power directly
    v = w ** n
    c = np.fft.fft(v) / M
    k = np.arange(n)
    return c[:n] * r ** (-k.astype(float))


def automorphism(a):
    return lambda z: (a - z) / (1 - np.conj(a) * z)


def run_automorphism():
    out = []
    for a in [0.2, 0.5, 0.8]:
        phi = automorphism(a)
        pred = np.arccos(abs(a)) / np.pi
        for n in [50, 200, 800, 3200]:
            M = 2**18 if n <= 800 else 2**20
            c = low_coeffs(phi, n, M=M)
            S = 1.0 - np.sum(np.abs(c) ** 2)
            out.append((a, n, S, pred, S - pred))
    return out


def blaschke2(a1, a2):
    f1, f2 = automorphism(a1), automorphism(a2)
    return lambda z: f1(z) * f2(z)


def run_blaschke():
    # degree-2 Blaschke product; beta = |B'| on T; predicted limit m{|B'| > 1}
    out = []
    for (a1, a2) in [(0.5, -0.5), (0.7, 0.6), (0.9, 0.3j)]:
        phi = blaschke2(a1, a2)
        tt = 2 * np.pi * (np.arange(2**20) + 0.5) / 2**20
        zz = np.exp(1j * tt)
        dB = sum((1 - abs(a) ** 2) / np.abs(zz - a) ** 2 for a in (a1, a2))
        pred = np.mean(dB > 1)
        for n in [100, 400, 1600]:
            M = 2**19 if n <= 400 else 2**21
            c = low_coeffs(phi, n, M=M)
            S = 1.0 - np.sum(np.abs(c) ** 2)
            out.append(((a1, a2), n, S, pred, S - pred))
    return out


if __name__ == "__main__":
    print("Automorphisms phi_a(z) = (a - z)/(1 - a z): predicted limit arccos|a|/pi")
    for row in run_automorphism():
        print("a=%.2f n=%5d  S_n=%.6f  pred=%.6f  diff=%+.2e" % row)
    print("Degree-2 Blaschke products: predicted limit m{|B'|>1}")
    for row in run_blaschke():
        print("zeros=%s n=%5d  S_n=%.6f  pred=%.6f  diff=%+.2e" % (str(row[0]), row[1], row[2], row[3], row[4]))
