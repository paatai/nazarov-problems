"""Numerical check of Theorem O.6 (one-sided gap law via the semi-discrete comparison).
Random exterior; rest cells with weights in [m,2m]; a block of weight W split into K equal fine pieces (proxy for the
continuum block of Lemma O.5); then the block is merged into one particle.
f_micro = max over consecutive block pieces of (W/K)/gap   (>= sup density of the block, up to discretisation),
f_macro = max over piece pairs with index distance >= K/10 of mass/length (a macroscopic density).
Theorem O.6 predicts max(left gap, right gap) of the merged particle >= kappa_beta * W / C for any bound C on the block density;
we report the smallest ratios max(gaps) / (kappa W / f) for f = f_micro and f = f_macro, and how often both gaps exceed it."""
import sys
import os
import numpy as np

sys.path.insert(0, "/workspace/targets/reflectionless-products/code_N")
from window_eq import Exterior, solve  # noqa: E402

rng = np.random.default_rng(15)


def random_ext(beta, mass):
    atoms = [(mass * rng.uniform(0.5, 2.0), -rng.uniform(0.002, 0.05)), (mass * rng.uniform(0.5, 2.0), 1 + rng.uniform(0.002, 0.05))]
    for side in (0, 1):
        for _ in range(rng.integers(0, 3)):
            tau = -rng.uniform(0.05, 0.5) if side == 0 else 1 + rng.uniform(0.05, 0.5)
            atoms.append((rng.uniform(0.0, 3.0), tau))
    return Exterior(beta, dL=rng.uniform(0.05, 6), dR=rng.uniform(0.05, 6), atoms=atoms)


out = []
K = 120
for beta in (0.2, 0.5, 0.8):
    kap = (1 - beta) ** (1 / beta)
    st = dict(trials=0, skipped=0, min_ratio_micro=np.inf, min_ratio_macro=np.inf, both_sides_micro=0)
    for trial in range(8):
        Nr = int(rng.integers(20, 80))
        m = 1.0 / Nr
        w_rest = m * rng.uniform(1, 2, Nr)
        W = m * rng.uniform(2, 20)
        s = int(rng.integers(2, Nr - 2))
        mass = rng.uniform(0.3, 3)
        scale = mass / (w_rest.sum() + W)
        w_rest *= scale
        W *= scale
        ext = random_ext(beta, mass)
        cf = rng.uniform(-0.3, 0.3)
        wf = np.concatenate([w_rest[:s], np.full(K, W / K), w_rest[s:]])
        wm = np.concatenate([w_rest[:s], [W], w_rest[s:]])
        try:
            qf, resf, _ = solve(wf, ext, cf=cf, tol=1e-11)
            q0 = np.concatenate([qf[:s], [np.mean(qf[s:s + K])], qf[s + K:]])
            qm, resm, _ = solve(wm, ext, cf=cf, q0=q0, tol=1e-11)
        except RuntimeError:
            st["skipped"] += 1
            continue
        if resf > 1e-10 or resm > 1e-10:
            st["skipped"] += 1
            continue
        st["trials"] += 1
        y = qf[s:s + K]
        f_micro = np.max((W / K) / np.diff(y))
        d = K // 10
        f_macro = max(((j - i) * W / K) / (y[j] - y[i]) for i in range(K) for j in range(i + d, K))
        print(f"   beta={beta} f_micro={f_micro:.6g} f_macro={f_macro:.6g} W={W:.4g}", flush=True)
        z = qm[s]
        right, left = qm[s + 1] - z, z - qm[s - 1]
        big = max(left, right)
        st["min_ratio_micro"] = min(st["min_ratio_micro"], big / (kap * W / f_micro))
        st["min_ratio_macro"] = min(st["min_ratio_macro"], big / (kap * W / f_macro))
        st["both_sides_micro"] += int(min(left, right) >= kap * W / f_micro)
    line = f"beta={beta} (kappa={kap:.4f}), K={K}: " + ", ".join(
        f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}" for k, v in st.items())
    out.append(line)
    print(line, flush=True)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "repro_semidisc.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
