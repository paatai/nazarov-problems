# Curated by Paata Ivanisvili
"""EVIDENCE ONLY.  Theorem 3: direct values of 3^p (R(p) - lambda(p)), R from bessel_remez.py (no structure theorem), lambda from the Laguerre matrix.
Continuation in p (the alternation points of the previous exponent are the starting values).
Usage: python3 test_T3.py N p1 p2 ...  (increasing exponents; steps of at most 2.5 are used in between)"""
import sys
from flint import arb
from bessel_remez import Approx, lam

N = int(sys.argv[1])
xs, last = None, None
for a in sys.argv[2:]:
    target = arb(a).mid()
    steps = [target]
    if last is not None:
        k = int(float(target - last) / 2.5 + 0.999)
        steps = [(last + (target - last) * i / k).mid() for i in range(1, k + 1)]
    for p in steps:
        A = Approx(p, N)
        if xs is None:
            R = A.run()
        else:                                    # secant prediction is not needed for steps <= 2.5
            R = A.run(xs=list(xs), tol=1e-30)
        xs = A.xs
    last = target
    p = target
    lo, hi = A.spread(2 * N)
    l1, l2 = lam(p, 50), lam(p, 70)
    g = (R - l2) * arb(3) ** p
    print(f"p={a} N={N}: R={R.str(32, radius=False)} lambda={l2.str(32, radius=False)} (N50-N70: {float(l1-l2):.1e}) spread[{lo:.1e},{hi:.1e}] "
          f"3^p(R-lambda)={g.str(12, radius=False)}  p*(3/16-that)={float(p*(arb(3)/16-g)):.5f}", flush=True)
