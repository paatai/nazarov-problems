"""Constructor K, scratch numerics (evidence only).

Test of the discrete gap inequality (DG): for the unique k-reflectionless 1-periodic discrete
configuration with weights m_0..m_{n-1} (total mass 1) in a given cyclic order (Theorem discreteunique),
is every gap q_{r+1}-q_r >= kappa*(m_r+m_{r+1})/2 with kappa bounded below independently of the weights?
Reuses the kernel routines of code_J/qmin.py (Euler-Maclaurin Phi_1, Hurwitz Phi_1', termwise V).
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_J"))
from qmin import minimise  # noqa: E402


def solve(c, b, tol=1e-11):
    c = np.asarray(c, float) / np.sum(c)
    # start: positions proportional to cumulative "midpoint mass" (a co-Lipschitz start)
    cum = np.cumsum(c) - 0.5 * c
    q0 = cum - cum[0]
    q, gn = minimise(q0.copy(), c, b, tol=tol, maxit=400)
    return q, c, gn


def ratios(q, c):
    g = np.diff(np.append(q, q[0] + 1.0))
    avg = 0.5 * (c + np.roll(c, -1))
    return g / avg


def run_case(name, c, b):
    q, cc, gn = solve(c, b)
    r = ratios(q, cc)
    i = int(np.argmin(r))
    print(f"{name:34s} beta={b} n={len(cc):4d} resid={gn:.1e} min gap/avgw={r.min():.4f} "
          f"(at weights {cc[i]:.2e},{cc[(i+1)%len(cc)]:.2e}) max={r.max():.3g}", flush=True)
    return r.min()


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    for b in [0.3, 0.5, 0.8]:
        run_case("equal n=50", np.ones(50), b)
        for trial in range(4):
            run_case(f"loguniform 1e-3..1 n=60 #{trial}", 10 ** rng.uniform(-3, 0, 60), b)
        for trial in range(3):
            run_case(f"loguniform 1e-6..1 n=60 #{trial}", 10 ** rng.uniform(-6, 0, 60), b)
        # heavy - cluster of light - heavy
        for m in [1e-2, 1e-4]:
            c = [1.0] + [m] * 20 + [1.0] + [m] * 20
            run_case(f"H,20 light({m:g}),H,20 light", c, b)
        # light particle trapped between heavies, repeated
        c = []
        for j in range(10):
            c += [1.0, 1e-4]
        run_case("alternating 1,1e-4 (n=20)", c, b)
        # geometric weights in order (monotone)
        run_case("geometric 2^-j, j<30", 2.0 ** -np.arange(30), b)
        run_case("geometric 2^-j interleaved", np.array([2.0 ** -j for j in range(30)])[np.argsort(rng.random(30))], b)
        # discretised Lebesgue + one heavy atom
        for w in [0.5, 0.05, 0.005]:
            c = [w] + [(1.0 - w) / 200] * 200
            run_case(f"Lebesgue(200) + atom {w:g}", c, b)
