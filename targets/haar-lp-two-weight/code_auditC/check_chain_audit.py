"""Independent checks (evidence only) of constructor C's chain on random multiplicative cascades.

For each pair and p: Lemma 1 per interval (global C), the class bound of step 5, Prop. 2.1, Prop. 3.2 per interval,
Prop. 3.4 (global constants), C_MT <= C^{2/(p-2)} kappa, and the normalized Theorem 3 ratio
  C_LT / (C^{2/(p-2)} (1+kappa)^{9/8}).
Usage: python3 check_chain_audit.py [ntrials]
"""
import sys
import numpy as np
from ev import evaluate, build_from_cascade, lemma1_ratio_perJ, prop32_ratio_perJ, prop34_bound

ntr = int(sys.argv[1]) if len(sys.argv) > 1 else 24
rng = np.random.default_rng(2026)
for p in (2.1, 2.5, 3.0, 4.0, 8.0, 20.0):
    pp = p / (p - 1)
    a_lo = 1 / (p - 1) + 0.02
    a_mid = 0.5 * (1 / (p - 1) + 2 / (p - 2))
    a_hi = 2 / (p - 2)
    eps = 0.125
    a_eps = 2 * (1 - 2 * eps) / (p - 2)
    avals = (a_lo, a_mid, a_hi, a_eps)
    W = {"L1lo": 0, "L1mid": 0, "L1hi": 0, "class": 0, "P21": 0, "P32": 0, "P34": 0, "MT": 0, "T3": 0}
    for t in range(ntr):
        n = 8 + t % 3
        c = (0.5, 0.9, 0.98)[t % 3]
        corr = (-0.9, 0.0, 0.9, 0.5)[(t // 3) % 4]
        g = rng.standard_normal((2, 2 ** n - 1)) * (0.5 + 2.5 * rng.random())
        g[1] = corr * g[0] + np.sqrt(1 - corr ** 2) * g[1]
        v, w = build_from_cascade(c * np.tanh(g[0]), c * np.tanh(g[1]), n)
        r = evaluate(v, w, p, avals=avals, want_per_J=True)
        C = r["B1"]
        W["L1lo"] = max(W["L1lo"], lemma1_ratio_perJ(r, p, a_lo, C))
        W["L1mid"] = max(W["L1mid"], lemma1_ratio_perJ(r, p, a_mid, C))
        W["L1hi"] = max(W["L1hi"], lemma1_ratio_perJ(r, p, a_hi, C))
        W["class"] = max(W["class"], r["class_ratio"])
        b21 = (C ** (1 / p) + p * (p - 1) * r["B3"] ** (1 / pp) + 0.25 * r["B5"] ** (1 / pp)) ** pp
        W["P21"] = max(W["P21"], r["MS"] / b21)
        W["P32"] = max(W["P32"], prop32_ratio_perJ(r, p))
        W["P34"] = max(W["P34"], r["MTS"] / prop34_bound(r, p, eps))
        kappa = r["MS"] / C ** (1 / (p - 1))
        W["MT"] = max(W["MT"], r["MT"] / (C ** (2 / (p - 2)) * kappa))
        W["T3"] = max(W["T3"], r["LT"] / (C ** (2 / (p - 2)) * (1 + kappa) ** (9 / 8)))
    print(f"p={p}: " + " ".join(f"{k}={v:.3g}" for k, v in W.items()), flush=True)
