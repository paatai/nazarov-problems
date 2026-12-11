"""Numerical evidence for R1, R3(b), R4, R5 (blind reconstruction L). Not part of any proof."""
import sys
import numpy as np
from scipy.integrate import quad
from core import Phi1, psi, equilibrium, gaps, harmonic_eta

rng = np.random.default_rng(12)


def check_R1(b):
    kb = (1 - b) ** (1 / b)
    worst = np.inf
    for W in [1e-3, 0.01, 0.1, 0.3, 0.6, 1.0]:
        for t in np.linspace(0, 1 - W, 7):
            avg = quad(lambda z: Phi1(np.array([z]), b)[0], t, t + W, limit=200)[0] / W
            val = Phi1(np.array([t + kb * W]), b)[0]
            worst = min(worst, val - avg)
    return worst


def check_R3(b, trials=300):
    bad = 0
    minstep = np.inf
    for _ in range(trials):
        n = rng.integers(3, 12)
        q = np.sort(rng.random(n))
        c = np.exp(rng.uniform(-8, 8, n))
        r = rng.integers(0, n)
        eta = harmonic_eta(q, c, b, r)
        seq = [eta[(r + 1 + j) % n] for j in range(n)]  # eta_{r+1},...,eta_{r+n}
        d = -np.diff(seq)
        minstep = min(minstep, d.min())
        if d.min() <= 0:
            bad += 1
    return bad, minstep


def check_R4(b, trials=60):
    worst_nonadj = np.inf
    worst_adj = np.inf
    maxres = 0
    for _ in range(trials):
        n = rng.integers(3, 10)
        c = np.exp(rng.uniform(-4, 4, n))
        q, res = equilibrium(c, b)
        maxres = max(maxres, res)
        r = rng.integers(0, n)
        # rotate so that merged pair is (0,1)
        cr = np.roll(c, -r)
        qr = np.roll(q, -r)
        qr = np.where(np.arange(n) >= n - r, qr + 1, qr) if r > 0 else qr
        g2 = gaps(qr)  # g2[s] = q_{s+1}-q_s; merged pair is (0,1)
        cm = np.concatenate([[cr[0] + cr[1]], cr[2:]])
        qm, resm = equilibrium(cm, b)
        maxres = max(maxres, resm)
        gm = gaps(qm)  # gm[0]= merged->old 2, gm[j] = old (j+1)->(j+2), gm[-1] = old n-1 -> merged
        # old gaps g2[1] (1->2), g2[2..n-2] (non-adjacent), g2[n-1] (n-1 -> 0)
        if n >= 4:
            worst_nonadj = min(worst_nonadj, np.min(gm[1:-1] - g2[2:n - 1]))
        worst_adj = min(worst_adj, gm[0] - g2[1], gm[-1] - g2[n - 1])
    return worst_nonadj, worst_adj, maxres


def check_R5(b, trials=60):
    kb = (1 - b) ** (1 / b)
    worst = np.inf
    maxres = 0
    for _ in range(trials):
        n = rng.integers(1, 10) if False else rng.integers(2, 10)
        c = np.exp(rng.uniform(-6, 6, n))
        q, res = equilibrium(c, b)
        maxres = max(maxres, res)
        g = gaps(q)
        cc = c / c.sum()
        ratio = g / (cc + np.roll(cc, -1))
        worst = min(worst, ratio.min() / kb ** 2)
    return worst, maxres


if __name__ == "__main__":
    for b in [0.1, 0.3, 0.5, 0.8, 0.95]:
        print(f"beta={b}")
        print("  R1 min(Phi1(t+k W)-avg) =", check_R1(b))
        print("  R3 (bad, min step) =", check_R3(b))
        print("  R4 (min nonadj diff, min adj diff, max residual) =", check_R4(b))
        print("  R5b min gap/((c_r+c_r+1)/sum c)/kappa^2 =", check_R5(b))
        sys.stdout.flush()
