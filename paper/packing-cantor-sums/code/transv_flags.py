"""Diagnosis of the "nonmonotone" flags of transv_check.py (numerical evidence only).

Replays the random stream of transv_check.py (same seed, same order of draws) and,
for the configuration a=0.2, I=[0.02,0.25], examines every digit pair flagged as
nonmonotone: it counts the flagged pairs whose grid increments of phi are all of
one sign or exactly zero, and reports the largest increment of the opposite sign,
in units of max|phi| times the machine epsilon.
"""
import numpy as np
import transv_check as T


def diagnose(a, b1, b2, ntrial=4000, ngrid=200001):
    c1 = 1 - 2 * b2
    m = int(np.ceil(4 / c1))
    bgrid = np.linspace(b1, b2, ngrid)
    eps_mach = np.finfo(float).eps
    flagged = only_zero = 0
    worst = 0.0
    for t in range(ntrial):
        epsp = T.random_digits(T.NDIG)
        if t % 3 == 0:
            K = T.rng.integers(0, 6)
            epsp[:K] = 0
            epsp[K] = 1
            epsp[K + 1:] = -1
        b0 = T.rng.uniform(b1, b2)
        target = -b0 ** m * T.B_val(b0, epsp)
        eps = np.zeros(T.NDIG)
        rem = target
        for j in range(T.NDIG):
            h = (1 - a) * a ** j
            if rem > h / 2:
                eps[j] = 1
                rem -= h
            elif rem < -h / 2:
                eps[j] = -1
                rem += h
        phi, A = T.phi_grid(a, bgrid, m, eps, epsp)
        if A == 0:
            continue
        d = np.diff(phi)
        if np.all(d > 0) or np.all(d < 0):
            continue
        flagged += 1
        sign = 1.0 if (d > 0).sum() >= (d < 0).sum() else -1.0
        wrong = d[sign * d < 0]
        if wrong.size == 0:
            only_zero += 1
        else:
            worst = max(worst, np.abs(wrong).max() / (np.abs(phi).max() * eps_mach))
    print(f"flagged={flagged}; flagged with only zero increments={only_zero}; "
          f"max |wrong-sign increment| / (max|phi| * machine eps) = {worst:.3f}")


if __name__ == "__main__":
    T.run(0.1, 0.1, 0.2)
    T.run(0.05, 0.3, 0.4)
    diagnose(0.2, 0.02, 0.25)
