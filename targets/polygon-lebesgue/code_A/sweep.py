"""Sweep I_lambda(alpha) for several alpha; print I/log^2 and finite differences along convergent denominators."""
import sys
import numpy as np
import mpmath as mp
from ilam import I_lambda

mp.mp.dps = 50
C0 = 2 / np.pi ** 3


def convergents(alpha, nmax):
    a = []
    x = mp.mpf(alpha)
    p0, q0, p1, q1 = 1, 0, int(mp.floor(x)), 1
    x = x - mp.floor(x)
    out = []
    for _ in range(nmax):
        if x == 0:
            break
        x = 1 / x
        ai = int(mp.floor(x))
        x = x - ai
        p0, q0, p1, q1 = p1, q1, ai * p1 + p0, ai * q1 + q0
        a.append(ai)
        out.append((p1, q1))
    return a, out


def run(name, alpha, lam_max, R=8):
    a, cv = convergents(alpha, 80)
    qs = [q for (_, q) in cv if 10 <= q <= lam_max]
    print("#", name, "partial quotients", a[:25])
    print("# q_n            I(q_n-1)     I/log^2      I - C0 log^2   (I-C0log^2)/log")
    rows = []
    for q in qs:
        lam = q - 1
        I = I_lambda(alpha, lam, R)
        L = np.log(lam)
        rows.append((q, I))
        print("%10d  %12.6f  %10.6f  %12.6f  %10.6f" % (q, I, I / L ** 2, I - C0 * L ** 2, (I - C0 * L ** 2) / L))
        sys.stdout.flush()
    return rows


if __name__ == "__main__":
    which = sys.argv[1]
    lam_max = int(float(sys.argv[2]))
    if which == "golden":
        rows = run("golden", (mp.sqrt(5) - 1) / 2, lam_max)
        I = np.array([r[1] for r in rows])
        d2 = I[2:] - 2 * I[1:-1] + I[:-2]
        print("# second differences of I(F_n - 1) in n; prediction 4/pi^3 log^2(phi) =", 4 / np.pi ** 3 * np.log((1 + 5 ** .5) / 2) ** 2)
        print(np.round(d2, 5))
    elif which == "sqrt2":
        run("sqrt2-1", mp.sqrt(2) - 1, lam_max)
    elif which == "e":
        run("e-2", mp.e - 2, lam_max)
    elif which == "pi":
        run("pi-3", mp.pi - 3, lam_max)
