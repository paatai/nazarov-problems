"""Continue the two "spurious" solutions of the n = 48 deflated search (paper audit 1, version 2).

Repeats part (2) of ../code/signed_solution.py with its own functions (same seed, same starts, same deflation list)
up to start 185, keeps the converged solutions of starts 87 and 185, and continues each by Newton (refine() of that
script, Gauss-Jacobi quadrature with nq = max(160, 2n)) to n = 96, 160, 240, 320, 400. Prints psi(0), zeros, minimum,
integral and Chebyshev tail. Output: check_deflation_n48.json.

Run: OMP_NUM_THREADS=2 nice -n 10 python3 -B check_deflation_n48.py
"""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code"))
import numpy as np  # noqa: E402
from numpy.polynomial import chebyshev as C  # noqa: E402
from newton_search import Disc, fit  # noqa: E402
from signed_solution import deflated_newton, refine  # noqa: E402
from check_spurious_is_S4 import feats  # noqa: E402


def main():
    D40 = Disc(n=40)
    rng = np.random.default_rng(1)
    a = np.array([0.9053558666731177, 0.4463745723640113])
    c, nr, it, ok = D40.newton(fit(40, lambda t: np.exp(C.chebval(2 * t - 1, a))))
    for n in (40, 80, 160):
        (c, nr, it, ok), _ = refine(c, n)
    n = 48
    D = Disc(n=n)
    known = [np.zeros(n), np.eye(n)[0].copy(), refine(c, n)[0][0]]
    keep = {}
    for i in range(186):
        amp = [0.3, 0.8, 1.5, 3.0][i % 4]
        deg = 1 + (i // 4) % 8
        a = rng.normal(0, amp, deg + 1)
        c0 = fit(n, lambda t: np.exp(C.chebval(2 * t - 1, a)))
        if i % 3 == 2:
            c0 = fit(n, lambda t: C.chebval(2 * t - 1, a))
        c, nr, ok = deflated_newton(D, c0, known)
        if ok:
            print(f"start {i}: psi(0) = {C.chebval(-1.0, c):.6f}", flush=True)
            known.append(c)
            if i in (87, 185):
                keep[i] = c
    out = {}
    for i, c in keep.items():
        print(f"== start {i}", flush=True)
        rec = []
        for m in (96, 160, 240, 320, 400):
            (c, nr, it, ok), _ = refine(c, m)
            f = feats(c)
            f.update(n=m, converged=bool(ok), residual=float(nr), tail=float(np.max(np.abs(c[-6:]))))
            rec.append(f)
            print(f"  n={m:4d} conv={ok} res={nr:.1e} psi(0)={f['psi0']:.10f} zeros={np.round(f['zeros'], 6)} "
                  f"min={f['min']:.4f} at {f['argmin']:.4f} int={f['integral']:.8f} tail={f['tail']:.1e}", flush=True)
        out[f"start {i}"] = rec
    with open(os.path.join(HERE, "check_deflation_n48.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
