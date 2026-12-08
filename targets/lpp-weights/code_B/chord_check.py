"""Exhaustive/random check of the deterministic chord lemmas of constructor_B.md (sections 2 and 5).

For a directed path pi in Z^d and a partition A u B of the directions, g(h) = #A-steps - #B-steps among
the first h steps.  Checked on random paths (few turns and arbitrary), d = 2, 3, 4:
  (C1) #chords = N - range(g) >= min(#A, #B); chord -> right end t is injective;
  (C2) #chords of length < m  <=  floor((m-1)/2) * #turns;
  (C3) every zigzag sigma(s,t) is a directed path pi_s -> pi_t, its sites and partner sites avoid pi,
       g-values are as claimed, and every member of the family (any subset of switches) is a directed path;
  (C4) for each residue r mod 3, the site sets F(s,t) of chords with height = r mod 3 are pairwise disjoint;
  (H)  half-chords (point-to-anywhere, A = {i}): count >= g(N) - m + 1 with length >= m, families avoid pi
       and are pairwise disjoint within a residue class.
Output: summary line per test family (numerical sanity check of deterministic statements, not a proof).
"""
import random
import sys


def unit(d, i):
    v = [0] * d
    v[i] = 1
    return tuple(v)


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def random_path(d, N, mode, rng):
    """Return list of step directions (ints in [0,d))."""
    if mode == "free":
        return [rng.randrange(d) for _ in range(N)]
    # few turns: runs with geometric-like lengths
    steps = []
    cur = rng.randrange(d)
    while len(steps) < N:
        L = 1 + int(rng.expovariate(1.0 / rng.choice([3, 8, 20])))
        steps.extend([cur] * L)
        nxt = rng.randrange(d - 1)
        cur = nxt if nxt < cur else nxt + 1
    return steps[:N]


def path_sites(d, steps):
    p = [tuple([0] * d)]
    for s in steps:
        p.append(add(p[-1], unit(d, s)))
    return p


def turns(steps):
    return sum(1 for k in range(1, len(steps)) if steps[k] != steps[k - 1])


def gfun(steps, A):
    g = [0]
    for s in steps:
        g.append(g[-1] + (1 if s in A else -1))
    return g


def chords(g):
    """All lower and upper chords (s,t,w,kind)."""
    N = len(g) - 1
    out = []
    last = {}  # last time each value was seen
    for h in range(N + 1):
        w = g[h]
        if h >= 1 and w in last:
            s = last[w]
            if t_ok(g, s, h):
                kind = "low" if g[h - 1] == w + 1 else "up"
                out.append((s, h, w, kind))
        last[w] = h
    return out


def t_ok(g, s, t):
    if t - s < 2:
        return False
    w = g[s]
    inner = g[s + 1:t]
    return all(v > w for v in inner) or all(v < w for v in inner)


def zigzag(d, sites, steps, s, t, kind, A):
    """Zigzag sigma for chord (s,t): returns (sigma sites, list of (k, partner))."""
    Asteps = [x for x in steps[s:t] if x in A]
    Bsteps = [x for x in steps[s:t] if x not in A]
    assert len(Asteps) == len(Bsteps)
    seq = []
    first, second = (Bsteps, Asteps) if kind == "low" else (Asteps, Bsteps)
    for u, v in zip(first, second):
        seq += [u, v]
    sig = [sites[s]]
    for x in seq:
        sig.append(add(sig[-1], unit(d, x)))
    L = t - s
    partners = []
    for k in range(2, L - 1, 2):
        partners.append((k, add(sig[k - 1], sub(sig[k + 1], sig[k]))))
    return sig, partners


def half_zigzag(d, sites, s, N, i, j):
    sig = [sites[s]]
    L = N - s
    for k in range(L):
        sig.append(add(sig[-1], unit(d, j if k % 2 == 0 else i)))
    partners = []
    for k in range(2, L, 2):
        partners.append((k, add(sig[k - 1], sub(sig[k + 1], sig[k]))))
    return sig, partners


def gval(z, A, d):
    return sum(z[i] if i in A else -z[i] for i in range(d))


def is_directed(seq, d):
    for a, b in zip(seq, seq[1:]):
        df = sub(b, a)
        if sorted(df) != [0] * (d - 1) + [1]:
            return False
    return True


def check_one(d, N, mode, m, rng, stats):
    steps = random_path(d, N, mode, rng)
    sites = path_sites(d, steps)
    x = sites[-1]
    i0 = max(range(d), key=lambda i: x[i])
    A = {i0}
    g = gfun(steps, A)
    a = sum(1 for s in steps if s in A)
    b = N - a
    ch = chords(g)
    # (C1)
    rng_g = max(g) - min(g)
    stats["C1"] += int(len(ch) == N - rng_g and len(ch) >= min(a, b))
    stats["C1inj"] += int(len({c[1] for c in ch}) == len(ch))
    # (C2)
    nshort = sum(1 for c in ch if c[1] - c[0] < m)
    stats["C2"] += int(nshort <= ((m - 1) // 2) * turns(steps))
    # (C3), (C4)
    pis = set(sites)
    ok3 = True
    fams = {0: [], 1: [], 2: []}
    for (s, t, w, kind) in ch:
        sig, partners = zigzag(d, sites, steps, s, t, kind, A)
        if sig[-1] != sites[t] or not is_directed(sig, d):
            ok3 = False
        F = set(sig[1:-1]) | {p for _, p in partners}
        if F & pis:
            ok3 = False
        sgn = -1 if kind == "low" else 1
        for k in range(1, t - s):
            exp = w + sgn if k % 2 == 1 else w
            if gval(sig[k], A, d) != exp:
                ok3 = False
        for _, p in partners:
            if gval(p, A, d) != w + 2 * sgn:
                ok3 = False
        # random member of the family is a directed path
        mem = list(sig)
        for k, p in partners:
            if rng.random() < 0.5:
                mem[k] = p
        if not is_directed(mem, d) or mem[0] != sites[s] or mem[-1] != sites[t]:
            ok3 = False
        fams[w % 3].append(F)
    stats["C3"] += int(ok3)
    ok4 = True
    for r in range(3):
        seen = set()
        for F in fams[r]:
            if seen & F:
                ok4 = False
            seen |= F
    stats["C4"] += int(ok4)
    # (H) half-chords with A = {i} for the dominant final direction
    i = i0
    gN = g[-1]
    okH = True
    if gN - m >= 0:
        lastpos = {}
        for h in range(N + 1):
            lastpos[g[h]] = h
        j = (i + 1) % d
        famsH = {0: [], 1: [], 2: []}
        cnt = 0
        for w in range(0, gN - m + 1):
            s = lastpos[w]
            if not all(v > w for v in g[s + 1:]):
                okH = False
            if N - s < m:
                okH = False
            cnt += 1
            sig, partners = half_zigzag(d, sites, s, N, i, j)
            if not is_directed(sig, d):
                okH = False
            F = set(sig[1:]) | {p for _, p in partners}
            if F & pis:
                okH = False
            famsH[w % 3].append(F)
        for r in range(3):
            seen = set()
            for F in famsH[r]:
                if seen & F:
                    okH = False
                seen |= F
        stats["Hn"] += 1
    stats["H"] += int(okH)
    stats["n"] += 1


def main():
    rng = random.Random(20261208)
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    for d in (2, 3, 4):
        for mode in ("few", "free"):
            for N in (20, 60, 150):
                stats = {k: 0 for k in ("n", "C1", "C1inj", "C2", "C3", "C4", "H", "Hn")}
                for _ in range(trials):
                    check_one(d, N, mode, rng.choice([2, 4, 6, 10]), rng, stats)
                print(f"d={d} mode={mode:4s} N={N:3d} trials={stats['n']} "
                      f"C1={stats['C1']} C1inj={stats['C1inj']} C2={stats['C2']} C3={stats['C3']} "
                      f"C4={stats['C4']} H={stats['H']} (half-chord cases with g(N)>=m: {stats['Hn']})")


if __name__ == "__main__":
    main()
