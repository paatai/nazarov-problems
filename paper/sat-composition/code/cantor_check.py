"""Evidence for S1 when E is a Cantor-like union of many small arcs (both mechanisms at once).  Evidence only.

E = C_D: depth-D Smith-Volterra-Cantor construction inside [-pi/2, pi/2] (2^D closed arcs, m(C_D) -> 1/4).
phi = exp(-cA * H_G), where H_G is the Herglotz integral of the indicator of the gaps G = T \\ C_D. Then |phi| = 1 on C_D,
|phi| = exp(-cA) on G, and on C_D (formula derived in blind_reconstruction.md, Sec. 5)

    beta(t) = (cA/2pi) * sum_gaps [cot((a_g - t)/2) - cot((b_g - t)/2)],   with a_g - t, b_g - t taken in (0, 2pi).

beta -> infinity at every gap endpoint (forward part near the endpoints) and is < 1 on most of C_D for small cA (backward part).
Prediction (S1): lim ||T_n 1||^2 = m(C_D cap {beta > 1}).  Coefficients as in sat_numerics.py (radius 1 - 30/N, aliasing <= e^-29).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from sat_numerics import Q, TWO_PI


def svc_arcs(D):
    arcs = [(-np.pi / 2, np.pi / 2)]
    for k in range(1, D + 1):
        rem = np.pi * 4.0 ** (-k)
        new = []
        for (a, b) in arcs:
            mid = 0.5 * (a + b)
            new += [(a, mid - rem / 2), (mid + rem / 2, b)]
        arcs = new
    return arcs


def gaps_of(arcs):
    gaps = [(arcs[i][1], arcs[i + 1][0]) for i in range(len(arcs) - 1)]
    gaps.append((arcs[-1][1], arcs[0][0] + TWO_PI))          # the big gap through -1
    return gaps


def H_arc(z, a, b):
    """Herglotz integral over the arc from e^{ia} to e^{ib} (counterclockwise), b - a in (0, 2pi)."""
    lo = 0.5 * (b - a)
    D = np.angle((np.exp(1j * b) - z) / (np.exp(1j * a) - z))
    D = np.mod(D - lo, TWO_PI) + lo                            # change of arg, in (lo, lo + pi)
    return D / np.pi - 1j / np.pi * np.log(np.abs((np.exp(1j * b) - z) / (np.exp(1j * a) - z))) - (b - a) / TWO_PI


def beta_on_C(t, gaps, cA):
    s = np.zeros_like(t)
    for (a, b) in gaps:
        x = np.mod(a - t, TWO_PI)
        y = x + (b - a)
        s += 1 / np.tan(x / 2) - 1 / np.tan(y / 2)
    return cA / TWO_PI * s


def main():
    D = 5
    arcs = svc_arcs(D)
    gaps = gaps_of(arcs)
    mC = sum(b - a for a, b in arcs) / TWO_PI
    print(f"depth {D}: {len(arcs)} arcs, m(E) = {mC:.5f}, smallest gap {min(b - a for a, b in gaps):.2e} rad")

    M = 2 ** 22
    t = -np.pi + TWO_PI * (np.arange(M) + 0.5) / M
    inC = np.zeros(M, bool)
    for a, b in arcs:
        inC |= (t > a) & (t < b)
    tc = t[inC]

    N = 2 ** 21
    for cA in [0.02, 0.1, 0.5]:
        bet = beta_on_C(tc, gaps, cA)
        L = np.sum(bet > 1) / M
        print(f"\ncA = {cA}: beta on E has min {bet.min():.3f}; m(E cap {{beta<1}}) = {np.sum(bet < 1) / M:.5f};"
              f" predicted lim ||T_n 1||^2 = m(E cap {{beta>1}}) = {L:.5f}")

        def logphi(z, cA=cA):
            out = np.zeros_like(z)
            for (a, b) in gaps:
                out = out + H_arc(z, a, b)
            return -cA * out

        for n in [256, 1024, 4096, 16384, 65536]:
            norm2 = mC + (1 - mC) * np.exp(-2 * cA * n)
            q = Q(logphi, n, N, norm2)
            print(f"  n={n:6d}  ||T_n 1||^2 = {q:.5f}   (off-E mass {(1 - mC) * np.exp(-2 * cA * n):.1e})")


if __name__ == "__main__":
    main()
