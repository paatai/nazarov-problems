"""Hostile audit: I_lambda(alpha) for bounded-type alpha at large lambda (exact fractional parts).

Prints I (Richardson-extrapolated from oversampling R=4 and R=8: I = I8 + (I8-I4)/3; the Riemann-sum
error is ~c/R^2), I - (2/pi^3) log^2 lam, I/log^2 lam, at lam = q_n - 1.
Usage: python3 golden_large.py [lam_max]
"""
import sys
import time
import numpy as np
from l1tools import big_convergent, convergents, frac_exact, l1_norm

C0 = 2 / np.pi ** 3


def run(name, a, lam_list):
    P, Q = big_convergent(a)
    print("# %s  P/Q with Q=%d" % (name, Q), flush=True)
    print("# %10s %12s %12s %12s %10s %12s %10s %6s" % ("lam", "I_R4", "I_R8", "I_extrap", "I/log^2", "I-C0log^2",
                                                        "(I-C0L2)/L", "sec"), flush=True)
    rows = []
    for lam in lam_list:
        t0 = time.time()
        c = frac_exact(P, Q, 0, lam)
        I4 = l1_norm(c, R=4)
        I8 = l1_norm(c, R=8)
        I = I8 + (I8 - I4) / 3
        L = np.log(lam)
        rows.append((lam, I))
        print("%12d %12.6f %12.6f %12.6f %10.6f %12.6f %10.6f %6.1f" % (lam, I4, I8, I, I / L ** 2, I - C0 * L ** 2,
                                                                      (I - C0 * L ** 2) / L, time.time() - t0),
              flush=True)
    return rows


def fit(rows, lo):
    """Least-squares fit I = a log^2 + b log + c over lam >= lo; and the a obtained when a term
    d*log*loglog is added."""
    lam = np.array([r[0] for r in rows if r[0] >= lo], dtype=float)
    I = np.array([r[1] for r in rows if r[0] >= lo])
    L = np.log(lam)
    A = np.vstack([L ** 2, L, np.ones_like(L)]).T
    co3 = np.linalg.lstsq(A, I, rcond=None)[0]
    A4 = np.vstack([L ** 2, L * np.log(L), L, np.ones_like(L)]).T
    co4 = np.linalg.lstsq(A4, I, rcond=None)[0]
    print("#   fit lam>=%g: a=%.5f b=%.4f c=%.4f | with log*loglog: a=%.5f d=%.4f b=%.4f c=%.4f   (2/pi^3=%.5f)"
          % (lo, co3[0], co3[1], co3[2], co4[0], co4[1], co4[2], co4[3], C0), flush=True)


if __name__ == "__main__":
    lam_max = int(float(sys.argv[1])) if len(sys.argv) > 1 else 70_000_000
    golden = [0] + [1] * 90
    qs = sorted(set(q for (_, q) in convergents(golden) if 1000 <= q <= lam_max + 1))
    rows = run("golden ratio (sqrt5-1)/2, lam = F_n - 1", golden, [q - 1 for q in qs])
    I = np.array([r[1] for r in rows])
    d2 = I[2:] - 2 * I[1:-1] + I[:-2]
    print("# second differences in n (prediction 4/pi^3 log^2 phi = %.5f):" % (4 / np.pi ** 3 * np.log((1 + 5 ** .5) / 2) ** 2))
    print("#  ", np.round(d2, 5).tolist())
    for lo in (1e4, 1e5, 1e6):
        fit(rows, lo)
    sqrt2 = [0] + [2] * 70
    qs2 = sorted(set(q for (_, q) in convergents(sqrt2) if 1000 <= q <= lam_max + 1))
    rows2 = run("sqrt2 - 1, lam = q_n - 1", sqrt2, [q - 1 for q in qs2])
    for lo in (1e4, 1e5):
        fit(rows2, lo)
