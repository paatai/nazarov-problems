"""Hostile audit A, bandlimited-variance-upper: numerical sanity check of the two ranges of Szego's Theorem 7.32.2 as used in
Lemma 6.4 of constructor_A.md, for (a, b) = (m/2, m/2 - 1), m = 2..5, and of the reflected range (b, a):
    sup_{1/n <= theta <= pi/2} n^{1/2} theta^{a+1/2} |P_n^{(a,b)}(cos theta)|   bounded in n,
    sup_{0 <= theta <= 1/n}   n^{-a} |P_n^{(a,b)}(cos theta)|                   bounded in n.
Evidence only (the book was not opened).  Run: nice -n 10 python3 jacobi_bounds.py > jacobi_bounds_output.txt
"""
import numpy as np
from scipy.special import eval_jacobi


def sups(a, b, n):
    th1 = np.linspace(1.0 / n, np.pi / 2, 20000)
    th0 = np.linspace(0.0, 1.0 / n, 2000)
    s1 = np.max(np.sqrt(n) * th1 ** (a + 0.5) * np.abs(eval_jacobi(n, a, b, np.cos(th1))))
    s0 = np.max(np.abs(eval_jacobi(n, a, b, np.cos(th0)))) / n ** a
    return s1, s0


print("n = 10, 40, 160, 640, 2560")
for m in (2, 3, 4, 5):
    for (a, b) in ((m / 2, m / 2 - 1), (m / 2 - 1, m / 2)):
        r = [sups(a, b, n) for n in (10, 40, 160, 640, 2560)]
        print(f" m={m} (a,b)=({a},{b}):  far range " + " ".join(f"{x[0]:.3f}" for x in r)
              + "   near range " + " ".join(f"{x[1]:.3f}" for x in r))
