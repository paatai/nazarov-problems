"""(a) L.9_win stress test: random weights (several decades), random exterior (Lebesgue densities + exterior atoms close
to the window, strong enough that no particle touches the walls), random uniform force; merge a random adjacent pair;
record the smallest relative change of the other gaps (accepted only if both residuals < 1e-11), with details.
(b) Base gap law for weights in [m,2m]: min gap / m on [0.2,0.8] as N grows."""
import numpy as np
from window_eq import Exterior, solve

rng = np.random.default_rng(7)


def random_ext(beta, mass):
    atoms = [(mass * rng.uniform(0.5, 2.0), -rng.uniform(0.002, 0.05)), (mass * rng.uniform(0.5, 2.0), 1 + rng.uniform(0.002, 0.05))]
    for side in (0, 1):
        for _ in range(rng.integers(0, 3)):
            e = rng.uniform(0.0, 1.0)
            tau = -rng.uniform(0.05, 0.5) if side == 0 else 1 + rng.uniform(0.05, 0.5)
            atoms.append((e, tau))
    return Exterior(beta, dL=rng.uniform(0.05, 4), dR=rng.uniform(0.05, 4), atoms=atoms)


out = []
for beta in (0.2, 0.5, 0.8, 0.95):
    worst, info, count, skipped = np.inf, None, 0, 0
    for trial in range(60):
        n = int(rng.integers(5, 90))
        w = np.exp(rng.uniform(np.log(1e-4), 0, n))
        mass = rng.uniform(0.3, 3)
        w *= mass / w.sum()
        ext = random_ext(beta, mass)
        cf = rng.uniform(-0.3, 0.3)
        try:
            q, res, _ = solve(w, ext, cf=cf, tol=1e-12)
            r = int(rng.integers(0, n - 1))
            wm = np.concatenate([w[:r], [w[r] + w[r + 1]], w[r + 2:]])
            qm, resm, _ = solve(wm, ext, cf=cf, q0=np.concatenate([q[:r], [(w[r]*q[r]+w[r+1]*q[r+1])/(w[r]+w[r+1])], q[r + 2:]]), tol=1e-12)
        except RuntimeError:
            skipped += 1
            continue
        if res > 1e-11 or resm > 1e-11:
            skipped += 1
            continue
        g, gm = np.diff(q), np.diff(qm)
        idx_b = list(range(0, max(r - 1, 0))) + list(range(r + 2, n - 1))
        idx_a = list(range(0, max(r - 1, 0))) + list(range(r + 1, n - 2))
        if not idx_b:
            continue
        rel = (gm[idx_a] - g[idx_b]) / g[idx_b]
        count += 1
        j = int(np.argmin(rel))
        if rel[j] < worst:
            worst = rel[j]
            info = (n, r, idx_b[j], g[idx_b[j]], gm[idx_a[j]] - g[idx_b[j]])
    out.append(f"beta={beta}: {count} merges ({skipped} skipped), min relative change of other gaps = {worst:+.3e}; "
               f"(n, merged r, gap index, gap, abs change) = {info}")
    print(out[-1], flush=True)

for beta in (0.3, 0.5, 0.8):
    ext = Exterior(beta, dL=0.5, dR=2.0, atoms=[(1.0, -0.01), (1.0, 1.01), (0.3, -0.2)])
    line = []
    for N in (50, 100, 200, 400, 800):
        m = 1.0 / N
        w = m * rng.uniform(1, 2, N)
        w *= 1.0 / w.sum()
        q, res, _ = solve(w, ext, cf=0.1)
        g = np.diff(q)
        sel = (q[:-1] > 0.2) & (q[1:] < 0.8)
        line.append(f"N={N}: min gap*N={np.min(g[sel] * N):.4f} (res {res:.0e})")
    out.append(f"base beta={beta}: " + "; ".join(line))
    print(out[-1], flush=True)

with open("exp_L9win.txt", "w") as f:
    f.write("\n".join(out) + "\n")
