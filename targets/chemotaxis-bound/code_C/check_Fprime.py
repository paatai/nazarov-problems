"""Numerical check of Theorem 4.1 (universal on-diagonal bound):
    e^{H(x)} q_u(x,x) <= 8/x^2 + 4/(x sqrt(u))   for all x > 0, u > 0, gamma > 0.

Discretization as in code_B/rim_kernel.py (finite volumes, exact cell masses and resistances), but on a uniform grid
of spacing h on [0.05, rmax] so that points deep in the annulus and outside the unit disk are resolved.
Kernel w.r.t. mt(dr) = r e^{H(r)-H(0)} dr is Q_u = M^{-1/2} exp(uA) M^{-1/2}; then e^{H(x)} q_u(x,x) = e^{H(x)-H(0)} Q_u(x,x).
Only absolute accuracy matters for an upper-bound check: the computed value has absolute error ~ 1e-16/(x h).

Usage: nice -n 10 python check_Fprime.py
"""
import sys
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, "../code_B")
from rim_kernel import Hrel, build_chain  # noqa: E402

R1 = 2 ** -0.5


def run(g, xs, us, h=0.0025, rmax=2.0):
    rr = np.linspace(R1, rmax, 20001)
    hr = Hrel(rr, g)
    if np.any(hr < -600):
        rmax = rr[np.argmax(hr < -600)]
    r = np.arange(0.05, rmax, h)
    r = np.array(sorted(set(np.round(np.concatenate([r, [R1, 1.0], xs]), 12))))
    M, K = build_chain(g, r, rmax)
    sM = np.sqrt(M)
    A = K / sM[:, None] / sM[None, :]
    lam, phi = np.linalg.eigh(A)
    out = []
    for x in xs:
        i = int(np.argmin(np.abs(r - x)))
        w = phi[i, :] ** 2
        for u in us:
            Q = np.sum(np.exp(u * lam) * w) / M[i]
            val = np.exp(Hrel(np.array([r[i]]), g)[0]) * Q
            bnd = 8 / r[i] ** 2 + 4 / (r[i] * np.sqrt(u))
            out.append((x, u, val, bnd, val / bnd, np.sqrt(u) * val * r[i] * np.sqrt(4 * np.pi)))
    return len(r), out


if __name__ == "__main__":
    us = [1e-3, 1e-2, 1e-1, 1.0, 10.0]
    cases = [(100.0, [0.6, R1, 0.75, 0.8, 0.9, 1.0, 1.2, 1.5]),
             (1000.0, [R1, 0.72, 0.75, 0.8, 0.85, 0.9, 1.0]),
             (1e4, [R1, R1 + 0.01, R1 + 0.02, R1 + 0.03, 0.75, 0.8])]
    worst = 0.0
    for g, xs in cases:
        N, out = run(g, xs, us)
        print(f"gamma={g:g}  N={N}")
        print("      x        u        e^H q          bound      ratio   sqrt(4 pi u) x e^H q")
        for x, u, val, bnd, rat, sc in out:
            print(f"  {x:7.4f}  {u:7.0e}  {val:12.5e}  {bnd:10.4g}  {rat:8.5f}  {sc:8.4f}")
            worst = max(worst, rat)
    print(f"max ratio (value/bound) over all cases: {worst:.5f}")
