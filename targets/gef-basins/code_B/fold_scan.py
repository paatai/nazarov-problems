"""Scan for folds of U restricted to the diagonal for g(z) = z (z^4 - R^4) exp(c z^4) (exploration only)."""
import sys
import numpy as np

def Ud(r, R, c):
    # U on the diagonal z = r e^{i pi/4}:  z^4 = -r^4
    return np.log(r) + np.log(r**4 + R**4) - r**2 / 2 - c * r**4

def dUd(r, R, c):
    return 1/r + 4*r**3/(r**4 + R**4) - r - 4*c*r**3

if __name__ == "__main__":
    r = np.linspace(0.01, 4, 4000)
    for R in np.linspace(1.0, 3.0, 21):
        for c in np.linspace(-0.05, 0.3, 36):
            d = dUd(r, R, c)
            sc = np.nonzero(np.diff(np.sign(d)))[0]
            if len(sc) >= 3:
                print("R=%.2f c=%.3f sign changes at r=" % (R, c), np.round(r[sc], 3))
