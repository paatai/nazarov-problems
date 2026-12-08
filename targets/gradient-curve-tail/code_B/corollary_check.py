"""Constructor B, N064: numerical check of the last step of Corollary 5.3' (constructor_B.md section 7).

B(L) = (6 + 1/pi) sqrt(g) L^(3/2) + 1.28 g L log L + 5.1 L + 3 sqrt(L) + 2 log L + 2, g = 2 sqrt(log L), is the
bound for -log P(l_0 >= lambda(L)); lambda(L) >= (L - pi sqrt(L)/g - 4 g - 1)/2. With L = 2R + 2 sqrt(R) we check
lambda(L) > R and B(L) <= 26 R^(3/2) (log R)^(1/4) on a grid of R >= 5e11 (all in log-space).
"""
import numpy as np


def logB(L):
    lL = np.log(L)
    g = 2 * np.sqrt(lL)
    terms = np.array([np.log(6 + 1 / np.pi) + 0.5 * np.log(g) + 1.5 * lL, np.log(1.28 * g * lL) + lL,
                      np.log(5.1) + lL, np.log(3) + 0.5 * lL, np.log(2 * lL + 2)])
    return np.logaddexp.reduce(terms)


worst, ok = 0.0, True
for e in np.linspace(np.log10(5e11), 300, 3000):
    R = 10.0 ** e
    L = 2 * R + 2 * np.sqrt(R)
    g = 2 * np.sqrt(np.log(L))
    lam_minus_R = (2 * np.sqrt(R) - np.pi * np.sqrt(L) / g - 4 * g - 1) / 2
    ok &= lam_minus_R > 0
    ratio = np.exp(logB(L) - 1.5 * np.log(R) - 0.25 * np.log(np.log(R)))
    worst = max(worst, ratio)
print(f"lambda(2R+2sqrt R) > R on the grid R in [5e11, 1e300]: {ok}")
print(f"max over the grid of B(2R+2sqrt R) / (R^1.5 (log R)^0.25) = {worst:.4f}  (claimed <= 26)")
for R in [5e11, 1e13, 1e20, 1e50, 1e100, 1e300]:
    L = 2 * R + 2 * np.sqrt(R)
    print(f"  R = {R:.0e}: ratio = {np.exp(logB(L) - 1.5 * np.log(R) - 0.25 * np.log(np.log(R))):.4f}")
print(f"limit 4 (6 + 1/pi) = {4 * (6 + 1 / np.pi):.4f}")
