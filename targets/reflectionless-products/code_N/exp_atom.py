"""Test of Proposition N.11 (window L.3, one side) and of the localisation of the merged atom.
Random exterior, N cells with weights in [m,2m]; a block of p consecutive cells made equal (weight m) is merged.
ell = min of the internal and the two outer gaps of the block in q**; zeta_R = y_p + ell - kappa p ell, zeta_L = y_1 - ell + kappa p ell.
Checks: (i) zeta* <= zeta_R  =>  right gap >= kappa p ell;  (ii) zeta* >= zeta_L  =>  left gap >= kappa p ell.
Records how often zeta* lies in [zeta_L, zeta_R] and the smallest gap ratios."""
import numpy as np
from window_eq import Exterior, solve

rng = np.random.default_rng(11)


def random_ext(beta, mass):
    atoms = [(mass * rng.uniform(0.5, 2.0), -rng.uniform(0.002, 0.05)), (mass * rng.uniform(0.5, 2.0), 1 + rng.uniform(0.002, 0.05))]
    for side in (0, 1):
        for _ in range(rng.integers(0, 3)):
            tau = -rng.uniform(0.05, 0.5) if side == 0 else 1 + rng.uniform(0.05, 0.5)
            atoms.append((rng.uniform(0.0, 3.0), tau))
    return Exterior(beta, dL=rng.uniform(0.05, 6), dR=rng.uniform(0.05, 6), atoms=atoms)


out = []
for beta in (0.2, 0.5, 0.8):
    kap = (1 - beta) ** (1 / beta)
    stats = dict(trials=0, skipped=0, viol_i=0, viol_ii=0, central=0, min_ratio_i=np.inf, min_ratio_ii=np.inf, min_ratio_both=np.inf)
    for trial in range(80):
        N = int(rng.integers(20, 160))
        m = 1.0 / N
        w = m * rng.uniform(1, 2, N)
        p = int(rng.integers(2, max(3, N // 2)))
        s = int(rng.integers(1, N - p - 1))
        w[s:s + p] = m
        mass = rng.uniform(0.3, 3)
        w *= mass / w.sum()
        mm = w[s]
        ext = random_ext(beta, mass)
        cf = rng.uniform(-0.3, 0.3)
        try:
            q, res, _ = solve(w, ext, cf=cf, tol=1e-12)
            wm = np.concatenate([w[:s], [w[s:s + p].sum()], w[s + p:]])
            q0 = np.concatenate([q[:s], [np.mean(q[s:s + p])], q[s + p:]])
            qm, resm, _ = solve(wm, ext, cf=cf, q0=q0, tol=1e-12)
        except RuntimeError:
            stats["skipped"] += 1
            continue
        if res > 1e-11 or resm > 1e-11:
            stats["skipped"] += 1
            continue
        stats["trials"] += 1
        y = q[s:s + p]
        ell = min(np.min(np.diff(y)), y[0] - q[s - 1], q[s + p] - y[-1])
        zR, zL = y[-1] + ell - kap * p * ell, y[0] - ell + kap * p * ell
        z = qm[s]
        right, left = qm[s + 1] - z, z - qm[s - 1]
        target = kap * p * ell
        if z <= zR:
            stats["min_ratio_i"] = min(stats["min_ratio_i"], right / target)
            stats["viol_i"] += int(right < target * (1 - 1e-9))
        if z >= zL:
            stats["min_ratio_ii"] = min(stats["min_ratio_ii"], left / target)
            stats["viol_ii"] += int(left < target * (1 - 1e-9))
        if zL <= z <= zR:
            stats["central"] += 1
        stats["min_ratio_both"] = min(stats["min_ratio_both"], min(left, right) / target)
    line = f"beta={beta} (kappa={kap:.4f}): " + ", ".join(f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}" for k, v in stats.items())
    out.append(line)
    print(line, flush=True)

with open("exp_atom.txt", "w") as f:
    f.write("\n".join(out) + "\n")
