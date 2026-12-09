r"""Check of the inequality in Lemma C6 (constructor_C.md, scale growth):

    Delta_s(E~) <= (s / |J|) * mu(W_gamma) + 2 * mu(E cap B_gamma),   0 <= s <= |J|,

where J runs over the N intervals of the partition, W_gamma = union of omega-white intervals
(m(E_omega cap J) >= gamma |J|), B_gamma = complement, and E~ = E cup W_gamma.
Discretized: T = Z/Mg, Omega = P equally likely sections. Exact integer arithmetic.
Run: nice -n 10 timeout 600 python3 check_scale_growth.py > check_scale_growth_out.txt
"""
import numpy as np

rng = np.random.default_rng(7)
Mg = 2 ** 12


def random_section(kind):
    G = np.zeros(Mg, dtype=bool)
    if kind == "intervals":
        r = int(rng.integers(1, 60))
        for _ in range(r):
            a = int(rng.integers(0, Mg))
            l = int(rng.integers(1, Mg // 8))
            G[np.arange(a, a + l) % Mg] = True
    elif kind == "sparse":
        G[rng.random(Mg) < rng.uniform(0.001, 0.05)] = True
    elif kind == "blocks":
        b = int(2 ** rng.integers(1, 9))
        G[(np.arange(Mg) // b) % 2 == 0] = True
        G = np.roll(G, int(rng.integers(0, Mg)))
    elif kind == "cantor":
        G[:] = True
        q = 4
        for _ in range(4):
            eta = rng.uniform(0.05, 0.5)
            G &= ((np.arange(Mg) * q / Mg) % 1.0) >= eta
            q *= 4
        G = np.roll(G, int(rng.integers(0, Mg)))
    return G


worst = -np.inf
count = 0
tight = 0
for trial in range(3000):
    P = int(rng.integers(1, 6))
    kind = rng.choice(["intervals", "sparse", "blocks", "cantor"])
    E = np.stack([random_section(kind) for _ in range(P)])
    N = int(2 ** rng.integers(1, 10))
    Jlen = Mg // N
    gamma = float(rng.choice([1e-3, 0.01, 0.1, 0.3, 0.5, 0.9, 1.0]))
    dens = E.reshape(P, N, Jlen).sum(axis=2)
    white = dens >= gamma * Jlen
    W = np.repeat(white, Jlen, axis=1)
    Et = E | W
    muW = W.mean()
    muEB = (E & ~W).mean()
    for s in sorted(set([0, 1, Jlen // 4, Jlen // 2, Jlen, int(rng.integers(0, Jlen + 1))])):
        shifted = np.roll(Et, s, axis=1)
        delta = (shifted & ~Et).mean()
        rhs = s / Jlen * muW + 2 * muEB
        worst = max(worst, delta - rhs)
        count += 1
        if rhs > 0 and delta >= 0.9 * rhs:
            tight += 1
print(f"instances (set, partition, gamma, s): {count}")
print(f"max of Delta_s(E~) - RHS: {worst:.3e}  (Lemma C6: <= 0)")
print(f"instances with Delta >= 0.9 RHS (near-equality): {tight}")
