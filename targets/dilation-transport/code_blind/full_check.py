"""End-to-end check of T1 on random sets: B = union of grid cells, G (closed core of A_delta) computed exactly
at nodes via prefix-min / suffix-max of D(z) = |B cap (0,z)| - delta z, then mu(A) >= Phi(mu(G))."""
import numpy as np
from common import Phi, random_density, Measure


def core_nodes(bcell, h, d):
    D = np.concatenate([[0.0], np.cumsum(bcell * h - d * h)])
    pre_min = np.minimum.accumulate(D)
    suf_max = np.maximum.accumulate(D[::-1])[::-1]
    return suf_max <= pre_min + 1e-14


def run(seed=1, trials=400, N=3000):
    rng = np.random.default_rng(seed)
    worst = np.inf
    nontriv = 0
    for t in range(trials):
        k = rng.choice([1.0, 0.6, 0.3, 0.0, -0.3, -1.0, -4.0])
        x, p = random_density(k, rng, nx=N * 10 + 1)
        mu = Measure(x, p)
        e = np.linspace(0, 1, N + 1)
        cm = mu.F(e[1:]) - mu.F(e[:-1])
        h = 1.0 / N
        d = rng.uniform(0.05, 0.95)
        b = np.zeros(N, bool)
        mode = rng.integers(0, 3)
        if mode == 0:  # near-extremal end gap + noise
            th = rng.uniform(0.01, 0.5)
            b[: int(th * N)] = True
        if mode == 1:  # right end
            th = rng.uniform(0.01, 0.5)
            b[N - int(th * N):] = True
        for _ in range(rng.integers(0, 12)):
            c = rng.integers(0, N); L = rng.integers(1, max(2, N // rng.integers(5, 200)))
            b[c:c + L] = True
        if rng.random() < 0.3:  # comb of density ~ d' near some point
            c0 = rng.integers(0, N // 2); per = rng.integers(2, 40); duty = rng.uniform(0.1, 0.9)
            for j in range(c0, min(N, c0 + rng.integers(50, N)), per):
                b[j:j + max(1, int(duty * per))] = True
        g = core_nodes(b.astype(float), h, d)
        cellG = (~b) & g[:-1] & g[1:]
        muG = cm[cellG].sum()
        muA = cm[~b].sum()
        if muG <= 1e-9:
            continue
        nontriv += 1
        slack = muA - float(Phi(muG, d, k))
        worst = min(worst, slack)
        if slack < -1e-9:
            print("VIOLATION", k, d, muA, muG, float(Phi(muG, d, k)))
    print(f"nontrivial cases: {nontriv}; min (mu(A) - Phi(mu(A_delta))) = {worst:.3e}")


if __name__ == "__main__":
    run()
