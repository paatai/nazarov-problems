"""Numerical look at item (ii) of Conjecture conj:L: the return part
    D^ret_u(a) := D_u(a,a) - D^tr_u,   D^tr_u = e^{H(a)} q^{(a')}_u(a,a),  a' = (r_1 + a)/2,
against e^{-Delta_a}, e^{-delta_a}, where Delta_a = H(0) - H(a) and delta_a = H(a') - H(a).

Chain as in code_B/rim_kernel.py (exact cell masses and resistances) on a uniform grid of spacing h containing a and a';
the killed chain is the restriction to the nodes > a' (the conductance to the node a' becomes a killing rate).
Absolute accuracy of D is about N*1e-16/(a*h); values below 1e-11 are not resolved.

Usage: nice -n 10 python3 check_ii.py
"""
import sys
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, "../code_B")
from rim_kernel import Hrel, build_chain  # noqa: E402

R1 = 2 ** -0.5


def kernel_diag(A, M, i, us):
    lam, phi = np.linalg.eigh(A)
    w = phi[i, :] ** 2
    return np.array([np.sum(np.exp(u * lam) * w) for u in us]) / M[i]


def run(g, a, us, h=0.005, rmax=6.0):
    ap = 0.5 * (R1 + a)
    r = np.arange(0.05, rmax, h)
    r = np.array(sorted(set(np.round(np.concatenate([r, [R1, 1.0, a, ap]]), 12))))
    r = r[np.concatenate(([True], np.diff(r) > 1e-4))]
    M, K = build_chain(g, r, rmax)
    sM = np.sqrt(M)
    A = K / sM[:, None] / sM[None, :]
    i = int(np.argmin(np.abs(r - a)))
    j = int(np.argmin(np.abs(r - ap)))
    keep = np.arange(j + 1, len(r))
    Qfull = kernel_diag(A, M, i, us)
    Qkill = kernel_diag(A[np.ix_(keep, keep)], M[keep], i - (j + 1), us)
    eH = np.exp(Hrel(np.array([r[i]]), g)[0])
    Dfull, Dtr = eH * Qfull, eH * Qkill
    Delta = -Hrel(np.array([r[i]]), g)[0]
    delta = Hrel(np.array([r[j]]), g)[0] - Hrel(np.array([r[i]]), g)[0]
    return Dfull, Dtr, Delta, delta


if __name__ == "__main__":
    us = np.logspace(-4, 1, 51)
    for g in (100.0, 400.0):
        print(f"gamma = {g:g}")
        print("     a    Delta_a   delta_a   S=sup_u Dret/(1+u^-1/2)   u_at_sup   log(S)/Delta  log(S)/delta"
              "   sup_u Dfull/(1+u^-1/2)")
        for a in (0.8, 0.9, 1.0, 1.25, 1.5, 2.0, 3.0, 4.0):
            Dfull, Dtr, Delta, delta = run(g, a, us)
            ret = Dfull - Dtr
            nrm = 1 + us ** -0.5
            k = int(np.argmax(ret / nrm))
            S = ret[k] / nrm[k]
            print(f"  {a:5.2f}  {Delta:8.3f}  {delta:8.3f}   {S:12.4e}            {us[k]:8.2e}   "
                  f"{np.log(S) / Delta:9.4f}   {np.log(S) / delta:9.4f}      {np.max(Dfull / nrm):9.4f}")
