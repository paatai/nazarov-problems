r"""Hostile audit C: exact check of the inequality of Lemma C6 (constructor_C.md, scale growth).

For a section G of the circle, a partition into N intervals of length |J|, a threshold gamma, the white set W (intervals J
with m(G cap J) >= gamma |J|), B = complement, G~ = G cup W, and 0 <= s <= |J|:

    m((G~ + s) \ G~)  <=  (s/|J|) m(W) + 2 m(G cap B).

The proof is per section (then integrated over omega), so a per-section check is complete.  Discrete model: Z/R, sets are
unions of cells, shifts are integers; all quantities are integers after multiplying by R |J|.
Part 1: all 2^16 subsets of Z/16, all N | 16, all thresholds (c = ceil(gamma |J|) in 1..|J|), all s in 0..|J|.
Part 2: random subsets of Z/64 and Z/256 (dense, sparse, blocky, Cantor-like), all thresholds and shifts.
Run: OMP_NUM_THREADS=2 nice -n 10 timeout 600 python3 check_C6_exact.py > check_C6_exact_out.txt
"""
import numpy as np

rng = np.random.default_rng(66)


def check_family(G, label):
    """G: (num_sets, R) boolean.  Returns (checks, violations, equalities)."""
    num, R = G.shape
    checks = viol = eq = 0
    worst = -np.inf
    for N in [d for d in range(1, R + 1) if R % d == 0]:
        J = R // N
        cnt = G.reshape(num, N, J).sum(axis=2)
        for c in range(1, J + 1):
            white = cnt >= c
            W = np.repeat(white, J, axis=1)
            Gt = G | W
            mW = W.sum(axis=1)
            mGB = (G & ~W).sum(axis=1)
            for s in range(0, J + 1):
                lhs = J * (np.roll(Gt, s, axis=1) & ~Gt).sum(axis=1)
                rhs = s * mW + 2 * J * mGB
                checks += num
                viol += int(np.sum(lhs > rhs))
                eq += int(np.sum((lhs == rhs) & (rhs > 0)))
                worst = max(worst, float(np.max(lhs - rhs)))
    print(f"  {label}: {checks} checks, violations {viol}, equality cases (rhs > 0) {eq}, max(lhs - rhs) = {worst:g}")
    return checks, viol


def part1():
    print("Part 1: exhaustive, Z/16")
    R = 16
    idx = np.arange(2 ** R, dtype=np.int64)
    G = ((idx[:, None] >> np.arange(R)[None, :]) & 1).astype(bool)
    return check_family(G, "all 65536 subsets of Z/16")


def random_sets(R, num):
    out = np.zeros((num, R), dtype=bool)
    for i in range(num):
        kind = i % 4
        if kind == 0:
            out[i] = rng.random(R) < rng.uniform(0.05, 0.95)
        elif kind == 1:
            out[i] = rng.random(R) < rng.uniform(0.005, 0.08)
        elif kind == 2:
            b = int(2 ** rng.integers(0, int(np.log2(R)) - 1))
            out[i] = ((np.arange(R) // b) % 2 == 0)
            out[i] = np.roll(out[i], int(rng.integers(0, R)))
            out[i] &= rng.random(R) < rng.uniform(0.5, 1.0)
        else:
            g = np.ones(R, dtype=bool)
            q = 4
            while q <= R:
                eta = rng.uniform(0.1, 0.6)
                g &= ((np.arange(R) * q / R) % 1.0) >= eta
                q *= 4
            out[i] = np.roll(g, int(rng.integers(0, R)))
    return out


if __name__ == "__main__":
    tot = np.array(part1())
    print("Part 2: random sections")
    tot += np.array(check_family(random_sets(64, 4000), "4000 random subsets of Z/64"))
    tot += np.array(check_family(random_sets(256, 600), "600 random subsets of Z/256"))
    print(f"total checks {tot[0]}, total violations {tot[1]}")
