"""Scale-free check of Lemma 5.3 of the paper: |phi'(b)| >= c1 (m+K) |b^m B_b| on I, and constant sign of phi'.

psi(b) = b^m B_b, psi'(b) = m b^{m-1} B_b + b^m dB_b/db, with
B_b = (1-b) sum eps'_j b^j, dB_b/db = -sum eps'_j b^j + (1-b) sum j eps'_j b^{j-1}.
We report min over grid and sequences of |psi'(b)| / (c1 (m+K) |psi(b)|) (Lemma 5.3 claims >= 1)
and the number of sign changes of psi'. Numerical evidence only.
"""
import numpy as np
from numpy.polynomial import polynomial as P

rng = np.random.default_rng(7)
NDIG = 120


def random_digits(n):
    u = rng.random(n)
    return np.where(u < 0.25, -1, np.where(u < 0.5, 1, 0)).astype(float)


def check(b1, b2, ntrial=20000, ngrid=4001):
    c1 = 1 - 2 * b2
    m = int(np.ceil(4 / c1))
    bg = np.linspace(b1, b2, ngrid)
    worst = np.inf
    signchg = 0
    for t in range(ntrial):
        e = random_digits(NDIG)
        mode = t % 4
        K = int(rng.integers(0, 8))
        if mode == 1:
            e[:K] = 0; e[K] = 1; e[K + 1:] = -1
        elif mode == 2:
            e[:K] = 0; e[K] = -1; e[K + 1:] = 1
        elif mode == 3:
            e[:K] = 0; e[K] = 1; e[K + 1:] = 0; e[K + 1] = -1
        if not e.any():
            continue
        K = int(np.argmax(e != 0))
        # factor out b^K for scale-freeness: B_b = b^K h_b
        ee = e[K:]
        poly = P.polyval(bg, ee)
        dpoly = P.polyval(bg, P.polyder(ee))
        h = (1 - bg) * poly
        dh = -poly + (1 - bg) * dpoly
        # psi = b^{m+K} h ; psi' = b^{m+K-1} [(m+K) h + b dh]
        bracket = (m + K) * h + bg * dh
        ratio = np.abs(bracket) / bg / (c1 * (m + K) * np.abs(h))  # |psi'|/(c1(m+K)|psi|)
        worst = min(worst, ratio.min())
        s = np.sign(bracket)
        if not (np.all(s > 0) or np.all(s < 0)):
            signchg += 1
    print(f"I=[{b1},{b2}] m={m} c1={c1:.3f}: min |psi'|/(c1(m+K)|psi|) = {worst:.4f} (claim >= 1); "
          f"sequences with sign change of psi' = {signchg}")


if __name__ == "__main__":
    check(0.1, 0.2)
    check(0.3, 0.4)
    check(0.02, 0.25)
    check(0.45, 0.49)
    check(0.001, 0.499, ntrial=5000)
