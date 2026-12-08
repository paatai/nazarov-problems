"""Deterministic sanity checks for the detour systems of blind_reconstruction_B.md (Sections 3-4).

For random directed paths with few turns (H1) or ending near an axis (H2) this script builds the
detour systems explicitly and checks:
  H1: Lemma 5 (count of long complete excursions), (D1) disjointness of detour supports and
      disjointness from pi, validity of every zigzag (unit steps, endpoints, partner steps),
      laminarity and the growth condition (c) with g = 8 for the chosen family;
  H2: Lemma 6 (|K| bound), (D1), validity, chain growth g = 4.
Evidence only; the proofs are in the markdown file.
"""
import sys
import numpy as np

rng = np.random.default_rng(20261208)


def unit(d, i):
    v = [0] * d
    v[i] = 1
    return tuple(v)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def is_unit_step(a, b):
    diff = sub(b, a)
    return sorted(diff) == [0] * (len(diff) - 1) + [1]


def path_from_steps(d, steps):
    p = [tuple([0] * d)]
    for s in steps:
        p.append(add(p[-1], unit(d, s)))
    return p


def random_few_turn_steps(d, n, rng):
    """Steps with a multi-scale run structure: run lengths from a heavy-tailed law, occasionally
    tiny zigzags between long runs, and occasionally runs restricted to two directions."""
    steps = []
    prev = -1
    mode = rng.integers(3)
    while len(steps) < n:
        if mode == 0:
            ell = int(min(n, 1 + rng.pareto(1.2) * rng.integers(1, 30)))
        elif mode == 1:
            ell = int(rng.choice([1, 1, 2, rng.integers(20, 200)]))
        else:
            ell = int(rng.integers(1, 60))
        choices = [i for i in range(d) if i != prev]
        if mode == 1 and d >= 3 and rng.random() < 0.7:
            choices = [i for i in (0, 1) if i != prev] or choices
        nxt = int(rng.choice(choices))
        steps += [nxt] * ell
        prev = nxt
    return steps[:n]


def turns_count(steps):
    return sum(1 for k in range(1, len(steps)) if steps[k] != steps[k - 1])


def walk(path, i0):
    return [2 * z[i0] - sum(z) for z in path]


def complete_excursions(t):
    """All complete excursions at heights in 4Z: list of (k1, k2, h, kind)."""
    n = len(t) - 1
    visits = {}
    for k, v in enumerate(t):
        if v % 4 == 0:
            visits.setdefault(v, []).append(k)
    exc = []
    for h, ks in visits.items():
        for a, b in zip(ks[:-1], ks[1:]):
            kind = 'up' if t[a + 1] > h else 'low'
            exc.append((a, b, h, kind))
    return exc


def zigzag_H1(path, steps, i0, k1, k2, h, kind, d):
    e0 = unit(d, i0)
    bsteps = [unit(d, steps[k]) for k in range(k1, k2) if steps[k] != i0]
    s = (k2 - k1) // 2
    assert len(bsteps) == s
    z = [path[k1]]
    for j in range(1, s + 1):
        if kind == 'up':
            z.append(add(z[-1], bsteps[j - 1]))
            z.append(add(z[-1], e0))
        else:
            z.append(add(z[-1], e0))
            z.append(add(z[-1], bsteps[j - 1]))
    assert z[-1] == path[k2], "zigzag does not end at pi_{k2}"
    partners = []
    for j in range(1, s):
        nxt_step = bsteps[j] if kind == 'up' else e0
        y = add(z[2 * j - 1], nxt_step)
        assert y == add(sub(add(z[2 * j - 1], z[2 * j + 1]), z[2 * j]), (0,) * d)
        assert is_unit_step(z[2 * j - 1], y) and is_unit_step(y, z[2 * j + 1])
        partners.append(y)
    for a, b in zip(z[:-1], z[1:]):
        assert is_unit_step(a, b)
    for j, y in enumerate(partners, start=1):
        assert y != z[2 * j]
    inner = z[1:-1]
    return inner, partners


def check_H1_path(d, steps, L0, stats):
    n = len(steps)
    path = path_from_steps(d, steps)
    x = path[-1]
    i0 = int(np.argmax(x))
    beta_x = 1 - x[i0] / n
    if beta_x <= 0:
        return
    betap = min(beta_x, 1.0 / d)
    t = walk(path, i0)
    Tw = sum(1 for k in range(1, n) if (t[k + 1] - t[k]) != (t[k] - t[k - 1]))
    assert Tw <= turns_count(steps)
    exc = complete_excursions(t)
    long_ = [e for e in exc if e[1] - e[0] - 1 >= L0]
    bound = betap * n / 4 - Tw * (L0 / 8 + 2) - 2
    stats['lemma5_min_slack'] = min(stats.get('lemma5_min_slack', 1e18), len(long_) - bound)
    assert len(long_) >= bound - 1e-9, (len(long_), bound)
    for kind in ('up', 'low'):
        fam = [e for e in long_ if e[3] == kind]
        pi_set = set(path)
        used = set()
        for (k1, k2, h, kd) in fam:
            inner, partners = zigzag_H1(path, steps, i0, k1, k2, h, kd, d)
            S = set(inner) | set(partners)
            assert len(S) == len(inner) + len(partners)
            assert not (S & pi_set), "detour meets pi"
            assert not (S & used), "detour supports overlap"
            used |= S
        ivs = [(e[0] + 1, e[1] - 1) for e in fam]
        for a in range(len(ivs)):
            for b in range(a + 1, len(ivs)):
                (p1, q1), (p2, q2) = ivs[a], ivs[b]
                disjoint = q1 < p2 or q2 < p1
                nested = (p1 <= p2 and q2 <= q1) or (p2 <= p1 and q1 <= q2)
                assert disjoint or nested, "not laminar"
        for a, (p, q) in enumerate(ivs):
            inside = [(p2, q2) for b, (p2, q2) in enumerate(ivs) if b != a and p <= p2 and q2 <= q and (p2, q2) != (p, q)]
            children = [c for c in inside if not any(o != c and o[0] <= c[0] and c[1] <= o[1] for o in inside)]
            tot = sum(q2 - p2 + 1 for (p2, q2) in children)
            if children:
                stats['growth_min_slack'] = min(stats.get('growth_min_slack', 1e18), (q - p + 1) - tot - 8)
                assert tot <= (q - p + 1) - 8, "growth condition (c) fails"
        stats['families'] = stats.get('families', 0) + 1
        stats['detours'] = stats.get('detours', 0) + len(fam)
    stats['paths'] = stats.get('paths', 0) + 1
    stats['max_m_over_n'] = max(stats.get('max_m_over_n', 0), len(long_) / n)
    ratio = len(long_) / (betap * n)
    stats['min_long_over_betap_n'] = min(stats.get('min_long_over_betap_n', 1e18), ratio) if Tw < betap * n / (L0 + 16) else stats.get('min_long_over_betap_n', 1e18)


def check_H2_path(d, n, beta, L0, stats):
    i0 = int(rng.integers(d))
    nsteps = n - 1
    nb = int(rng.integers(0, max(1, int(np.ceil(beta * nsteps)))))
    steps = [i0] * nsteps
    pos = rng.choice(nsteps, size=nb, replace=False) if nb > 0 else []
    others = [i for i in range(d) if i != i0]
    mode = rng.integers(2)
    if mode == 1 and nb > 0:
        start = int(rng.integers(0, nsteps - nb + 1))
        pos = list(range(start, start + nb))
    for p in pos:
        steps[p] = int(rng.choice(others))
    path = path_from_steps(d, steps)
    x = path[-1]
    assert x[i0] > (1 - beta) * nsteps
    t = walk(path, i0)
    K = []
    for k in range(0, n - 1 - L0 + 1):
        if t[k] % 4 == 0 and all(t[j] > t[k] for j in range(k + 1, n)):
            K.append(k)
    bound = t[n - 1] / 4 - L0 / 4 - 1
    assert len(K) >= bound - 1e-9, (len(K), bound)
    assert len(K) >= (1 - 2 * beta) * (n - 1) / 4 - L0 / 4 - 1 - 1e-9
    for a, b in zip(K[:-1], K[1:]):
        assert b - a >= 4
    bdir = unit(d, others[0])
    e0 = unit(d, i0)
    pi_set = set(path)
    used = set()
    for k in K:
        N = n - 1 - k
        z = [path[k]]
        for q in range(1, N + 1):
            z.append(add(z[-1], bdir if q % 2 == 1 else e0))
        partners = []
        for q in range(2, N, 2):
            y = add(z[q - 1], bdir)
            assert is_unit_step(z[q - 1], y) and is_unit_step(y, z[q + 1])
            assert y != z[q]
            partners.append(y)
        r = len(partners)
        assert (N - 2) / 2 <= r <= N / 2
        S = set(z[1:]) | set(partners)
        assert len(S) == N + r
        assert not (S & pi_set)
        assert not (S & used)
        used |= S
    stats['h2_paths'] = stats.get('h2_paths', 0) + 1
    stats['h2_min_K_over_n'] = min(stats.get('h2_min_K_over_n', 1e18), len(K) / n)


def main():
    stats = {}
    for trial in range(int(sys.argv[1]) if len(sys.argv) > 1 else 400):
        d = int(rng.choice([2, 2, 3, 4]))
        n = int(rng.choice([200, 400, 800]))
        L0 = int(rng.choice([8, 16, 40]))
        steps = random_few_turn_steps(d, n, rng)
        check_H1_path(d, steps, L0, stats)
    for trial in range(200):
        d = int(rng.choice([2, 3, 4]))
        n = int(rng.choice([200, 500, 1000]))
        L0 = int(rng.choice([8, 16, 40]))
        check_H2_path(d, n, 1 / 8, L0, stats)
    for k, v in sorted(stats.items()):
        print(f"{k}: {v}")
    print("ALL CHECKS PASSED")


if __name__ == '__main__':
    main()
