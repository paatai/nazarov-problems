# Curated by Paata Ivanisvili
# Bookkeeping check (evidence only) of Step 2 of Theorem A in targets/u-large-bang/constructor_A.md.
# Coefficient model: x_j = (F_k, psi_j). A step adds t_i * gamma_j for the bad groups i, then subtracts
# an error vector e = ((h, psi_j))_j with ||e||_2 <= c_k b_k / 2 chosen adversarially (it hits the
# coefficients with the smallest margin first), then divides by 1 - c_k.
# As in the proof, a sample of the amplitudes is accepted only if the bad-amplitude mass is <= b_k^2 / 2.
# Checked: the failing mass after each step is <= 0.75 b_k^2, and at the end |x_j| >= B_i for all j.
# Run: nice -n 10 python3 simulate_iteration.py
import numpy as np

rng = np.random.default_rng(7)


def run(n, groups, kappa, steps=60):
    tau = 4 * n / kappa
    gamma = rng.uniform(kappa, 1, (groups, n)) * rng.choice([-1, 1], (groups, n))
    B = rng.exponential(1, groups) ** 2
    B /= np.sqrt(np.sum(B ** 2))
    x = np.zeros((groups, n))
    nu = 0.5 * np.log2(4 / 3)
    worst_ratio, accept_rate, trials_total = 0.0, 0, 0
    for k in range(steps):
        bk = 2 ** (-nu * k)
        ck = 0.5 * 2 ** (-nu * k / 2)  # eta = 1
        bad = (np.abs(x) < B[:, None]).any(axis=1)
        assert np.sum(B[bad] ** 2) <= bk ** 2 * (1 + 1e-12)
        if bad.any():
            while True:
                trials_total += 1
                t = np.where(bad, rng.uniform(-1, 1, groups) * tau * B, 0.0)
                y = x + t[:, None] * gamma
                tbad = bad & (np.abs(y) < B[:, None]).any(axis=1)
                if np.sum(B[tbad] ** 2) <= bk ** 2 / 2:
                    accept_rate += 1
                    break
            # adversarial error: break coefficients in order of cost margin^2 per B_i^2
            budget = (ck * bk / 2) ** 2
            margin = np.abs(y) - (1 - ck) * B[:, None]
            cost = np.where(margin > 0, margin ** 2, np.inf)
            order = np.argsort((cost / B[:, None] ** 2).ravel())
            e = np.zeros_like(x)
            for idx in order:
                i, j = divmod(idx, n)
                c = cost[i, j]
                if tbad[i] or not np.isfinite(c):
                    continue
                if c > budget:
                    break
                budget -= c * (1 + 1e-9)
                e[i, j] = np.sign(y[i, j]) * margin[i, j] * (1 + 1e-12)
            x = (y - e) / (1 - ck)
        newbad = (np.abs(x) < B[:, None]).any(axis=1)
        worst_ratio = max(worst_ratio, np.sum(B[newbad] ** 2) / bk ** 2)
    final_ok = bool((np.abs(x) >= B[:, None]).all())
    return worst_ratio, final_ok, accept_rate / max(1, trials_total)


for n, groups, kappa in [(1, 3000, 1.0), (2, 2000, 0.3), (4, 1000, 0.1), (8, 500, 0.05)]:
    r, ok, acc = run(n, groups, kappa)
    print(f"n={n} groups={groups} kappa={kappa}: max failing mass / b_k^2 = {r:.4f} (<= 0.75), final |x_j|>=B_i: {ok}, accepted fraction {acc:.3f}")
