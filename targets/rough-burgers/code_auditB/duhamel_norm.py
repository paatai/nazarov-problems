"""Remark 5.3(a) check: L^2(0,T) norm of the mode-k critical Duhamel operator.

Mode k of f -> int_0^t d_x e^{-(t-s)Lambda} f(s) ds is the causal convolution with
2*pi*i*k*exp(-2*pi*|k|*tau); rescaling tau' = 2*pi*|k|*tau makes it the convolution with
exp(-tau) on L^2(0, L), L = 2*pi*|k|*T.  We compute the norm of its Galerkin compression onto
piecewise constants (a lower bound for the true norm, converging as h -> 0) and compare with the
upper bound ||e^{-tau}||_{L^1(0,L)} = 1 - e^{-L}.  Also the explicit test function f = 1 on (0,L).
"""
import numpy as np


def galerkin_matrix(L, n):
    h = L / n
    i = np.arange(n)
    d = i[:, None] - i[None, :]
    off = np.exp(-np.maximum(d, 0) * h) * (1 - np.exp(-h)) * (np.exp(h) - 1) / h
    M = np.where(d > 0, off, 0.0)
    M[i, i] = 1 - (1 - np.exp(-h)) / h
    return M


def main():
    print(f"{'L=2pi|k|T':>10} {'n':>6} {'Galerkin norm':>14} {'1-e^-L':>10} {'test fn ratio':>14}")
    for L in [0.1, 1.0, 10.0, 100.0, 1000.0]:
        for n in [400, 1600]:
            M = galerkin_matrix(L, n)
            s = np.linalg.norm(M, 2)
            # f = 1: (K f)(t) = 1 - e^{-t}; ratio ||Kf|| / ||f||, exact
            ratio = np.sqrt((L - 2 * (1 - np.exp(-L)) + (1 - np.exp(-2 * L)) / 2) / L)
            print(f"{L:10.1f} {n:6d} {s:14.10f} {1 - np.exp(-L):10.6f} {ratio:14.10f}")


if __name__ == "__main__":
    main()
