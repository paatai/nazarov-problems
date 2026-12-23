# Curated by Paata Ivanisvili
"""Separated simple real frequencies for which the top eigenfunction of A_s is large for every s in [0,1].

Xi = {2 pi j + pi k/m : 1 <= j <= n, 1 <= k <= m}, J = (0, L), L = m + 1/2; N = mn.
Scaled to an interval of length 1 the mutual distances are at least L pi/m > pi.
Printed: m, n, s, separation after scaling, W_- = sum_{i>=1}|c_i|^2 with prod(z - e^{i pi k/m}) = sum c_i z^i,
(largest eigenvalue)/(2 pi n), sup_J d|v|^2/N, max of |v|/n^(1/2) at the points i and i - 1/2 with d >= 1/2.
"""
import numpy as np
import scipy.linalg as sl


def run(m, n, s):
    L = m + 0.5
    dk = np.pi * np.arange(1, m + 1) / m
    xi = (2 * np.pi * np.arange(1, n + 1)[:, None] + dk[None, :]).ravel()
    d = xi[None, :] - xi[:, None]
    G = np.exp(1j * d * L / 2) * L * np.sinc(d * L / (2 * np.pi))      # int_0^L e^{i(xi_l - xi_k)x} dx
    ea, eb = np.ones(len(xi), complex), np.exp(1j * xi * L)
    A = 0.5 * (xi[:, None] + xi[None, :]) * G + s * (np.outer(ea.conj(), ea) + np.outer(eb.conj(), eb))
    lam, V = sl.eigh((A + A.conj().T) / 2, (G + G.conj().T) / 2)
    v = V[:, -1]
    x = np.linspace(0, L, 200 * m + 101)
    F = np.abs(np.exp(1j * np.outer(x, xi)) @ v)
    p = np.concatenate([np.arange(1, m + 1), np.arange(1, m + 1) - 0.5])
    P = np.abs(np.exp(1j * np.outer(p, xi)) @ v)
    c = np.poly(np.exp(1j * dk))
    Wm = np.sum(np.abs(c) ** 2) - 1
    dd = np.minimum(x, L - x)
    sep = np.diff(np.sort(xi)).min() * L
    print(f"m={m} n={n:4d} s={s:.1f} sep={sep:.3f} W-={Wm:8.1f} lam/(2 pi n)={lam[-1]/(2*np.pi*n):.4f} "
          f"sup d|v|^2/N={np.max(dd*F**2)/len(xi):.5f}  echo={P.max()/n**0.5:.4f}")


for m in (3, 5, 7):
    for n in (20, 40, 80):
        for s in (0.0, 0.5, 1.0):
            run(m, n, s)
