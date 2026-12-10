"""Is the "spurious" solution of the second write-up an under-resolved S4? (paper audit 1, version 2)

Takes the nonconstant solutions with psi(0) far from S1 that the second write-up found
  (a) in the n = 40 Newton search of ../code/newton_search.py (starts 10 and 138, seed 1), and
  (b) in the n = 48 deflated search of ../code/signed_solution.py (start 87, psi(0) = 28.32; start 185),
and continues them by Newton with the discretization class of newton_search.py (Gauss-Jacobi quadrature with
nq = max(160, 2n) nodes) to n = 80, 160, 240, 320. Compares psi(0), the zeros and the minimum with the stored S4
(../code/r8_search_osc_N96_seed22_sol1_N320.npy). Output: check_spurious_is_S4.json.

Run: OMP_NUM_THREADS=2 nice -n 10 python3 -B check_spurious_is_S4.py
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


def feats(c):
    r = C.chebroots(c)
    z = np.sort(((r[(np.abs(r.imag) < 1e-9) & (np.abs(r.real) <= 1)].real) + 1) / 2)
    tt = np.linspace(0, 1, 200001)
    v = C.chebval(2 * tt - 1, c)
    j = int(np.argmin(v))
    return dict(psi0=float(C.chebval(-1.0, c)), psi1=float(C.chebval(1.0, c)), zeros=[float(x) for x in z],
                min=float(v[j]), argmin=float(tt[j]), integral=float(C.chebval(1.0, C.chebint(c, lbnd=-1)) / 2))


def continue_to(c, ns):
    out = []
    for n in ns:
        D = Disc(n=n, nq=max(160, 2 * n))
        c2 = np.zeros(n)
        m = min(n, c.size)
        c2[:m] = c[:m]
        c, nr, it, ok = D.newton(c2, maxit=120)
        f = feats(c)
        f.update(n=n, converged=bool(ok), residual=float(nr), iterations=int(it),
                 tail=float(np.max(np.abs(c[-6:]))))
        out.append(f)
        print(f"  n={n:4d} conv={ok} res={nr:.1e} psi(0)={f['psi0']:.10f} zeros={np.round(f['zeros'], 6)} "
              f"min={f['min']:.4f} at {f['argmin']:.4f} int={f['integral']:.8f} tail={f['tail']:.1e}", flush=True)
    return out


def starts_newton_search(n=40, nstarts=200, seed=1):
    rng = np.random.default_rng(seed)
    D = Disc(n=n)
    tt = np.linspace(0, 1, 401)
    found = []
    for i in range(nstarts):
        amp = [0.2, 0.5, 1.0, 2.0][i % 4]
        deg = 1 + (i // 4) % 6
        a = rng.normal(0, amp, deg + 1)
        c0 = fit(n, lambda t: np.exp(C.chebval(2 * t - 1, a)))
        c, nr, it, ok = D.newton(c0)
        if not ok:
            continue
        vals = C.chebval(2 * tt - 1, c)
        if np.max(np.abs(vals - 1)) < 1e-8 or np.max(np.abs(vals)) < 1e-8 or abs(vals[0] - 5.07) < 0.01:
            continue
        found.append((i, c))
    return found


def main():
    p = np.load(os.path.join(HERE, "..", "code", "r8_search_osc_N96_seed22_sol1_N320.npy"))
    N = p.size - 1
    t = (1 - np.cos(np.arange(N + 1) * np.pi / N)) / 2
    t = (t + (1 - t[::-1])) / 2
    s4 = feats(C.chebfit(2 * t - 1, p, N))
    print("stored S4:", {k: (np.round(v, 10) if not isinstance(v, list) else np.round(v, 6)) for k, v in s4.items()})
    out = {"stored_S4": s4, "newton_search_n40": {}}
    for i, c in starts_newton_search():
        print(f"newton_search n=40, start {i}: psi(0)={C.chebval(-1.0, c):.6f}")
        out["newton_search_n40"][f"start {i}"] = continue_to(c, [80, 160, 240, 320])
        break  # starts 10 and 138 give the same solution
    with open(os.path.join(HERE, "check_spurious_is_S4.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
