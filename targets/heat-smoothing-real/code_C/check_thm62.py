"""Sanity check (evidence only) of Lemma 6.1 and Theorem 6.2(i)-(ii) of constructor_C.md on random real g of degree <= k.
Usage: python3 check_thm62.py n k trials seed
"""
import sys
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
from p4_ratios import setup  # noqa: E402

n, k, T, seed = map(int, sys.argv[1:5])
rng = np.random.default_rng(seed)
W, lam, perms, subsets, N = setup(n, k)
worst = {'lem61_pointwise': np.inf, 'lem61_sum': 0.0, 'i': 0.0, 'ii_low': 0.0, 'ii_up': 0.0}
for t in range(T):
    c = rng.standard_normal(W.shape[1]) * rng.uniform(0.1, 3.0, W.shape[1]) ** rng.integers(0, 3)
    g = W @ c
    for m in (2, 3, 4):
        p = 2 * m
        Es = [(g + g[q]) / 2 for q in perms]; Ds = [(g - g[q]) / 2 for q in perms]
        h = g ** m
        DH = [(h - h[q]) / 2 for q in perms]
        for E, D, dh in zip(Es, Ds, DH):
            mask = np.abs(E) ** (m - 1) * np.abs(D) > 1e-12
            if mask.any():
                worst['lem61_pointwise'] = min(worst['lem61_pointwise'], float(np.min(np.abs(dh[mask]) / (m * np.abs(E[mask]) ** (m - 1) * np.abs(D[mask])))))
        lhs = sum(np.mean(E ** (2 * m - 2) * D ** 2) for E, D in zip(Es, Ds))
        worst['lem61_sum'] = max(worst['lem61_sum'], lhs / ((k / m) * np.mean(g ** p)))
        for tau in (0.2, 0.5, 0.8):
            A = [np.abs(E) < tau * np.abs(D) for E, D in zip(Es, Ds)]
            off = sum(np.mean(np.abs(D) ** p * (~a)) for D, a in zip(Ds, A))
            worst['i'] = max(worst['i'], off / (2 * k / (p * tau ** (p - 2)) * np.mean(g ** p)))
            on = sum(np.mean(np.abs(D) ** p * a) for D, a in zip(Ds, A))
            Nt = sum(a.astype(float) for a in A)
            gN = np.mean(np.abs(g) ** p * Nt)
            if on > 0:
                worst['ii_low'] = max(worst['ii_low'], (1 + tau) ** (-p) * gN / on)
                worst['ii_up'] = max(worst['ii_up'], on / ((1 - tau) ** (-p) * gN))
print(f"n={n} k={k} trials={T}: min |D_i g^m|/(m|E|^(m-1)|D|) = {worst['lem61_pointwise']:.4f} (>=1);  "
      f"max Lemma6.1 sum ratio = {worst['lem61_sum']:.4f} (<=1);  max Thm6.2(i) ratio = {worst['i']:.4f} (<=1);  "
      f"max (ii) lower ratio = {worst['ii_low']:.4f} (<=1);  max (ii) upper ratio = {worst['ii_up']:.4f} (<=1)")
