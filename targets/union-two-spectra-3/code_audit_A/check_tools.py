# Curated by Paata Ivanisvili
# Small tools shared by the test programs of hostile audit A of N132.
import numpy as np
from collections import Counter
_rng = np.random.default_rng(5)

def R(S):
    c = Counter(a - b for a in S for b in S if a != b)
    return max(c.values()) if c else 0

def random_set(size, L, Rmax):
    """random subset of [-L,L) with R <= Rmax; stops after 4000 trials, so it may be smaller than size"""
    S = []
    for _ in range(4000):
        if len(S) == size: break
        x = int(_rng.integers(-L, L))
        if x not in S and R(S + [x]) <= Rmax: S.append(x)
    return S

def chi_hat(E, n, ks):
    """Fourier coefficients of the union of the cells [j/n,(j+1)/n) with E_j = 1"""
    e = np.fft.fft(E) / n
    cell = np.where(ks == 0, 1.0, (1 - np.exp(-2j * np.pi * ks / n)) / np.where(ks == 0, 1, 2j * np.pi * ks / n))
    return e[ks % n] * cell
