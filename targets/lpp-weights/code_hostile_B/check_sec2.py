"""Independent check (hostile audit B) of the deterministic lemmas of constructor_B.md, section 2.

Written from the definitions in constructor_B.md, not from code_B/.  Chords are found by brute force over all pairs
(s,t) (not by the 'last occurrence' trick).  For every path and every partition A u B (A, B non-empty):
  L21  #chords == N - (max g - min g) >= min(a,b); #lower == b + min g; #upper == a - max g; t -> chord injective
  L22  for every m in 2..N+1: #chords of length < m <= floor((m-1)/2) * |turn_pi|
  L24a every member of every family (all 2^{L/2-1} members if L <= LMAX_ENUM, else 64 random ones) is a directed
       path pi_s -> pi_t with L steps, and splicing it into pi gives a directed path 0 -> x
  L24b |F| == 3L/2 - 2 distinct sites, levels and phi-values as claimed, F cap pi empty
  L24c F(s,t) cap F(s',t') empty for all pairs of distinct chords with congruent heights mod 3
  L26  half-chords (A = {i}, every i with g(N) >= 1, every j != i, every w in [0, g(N)-1]): (a), (b), (c)
  LONG #chords of length >= m  >=  min(a,b) - floor((m-1)/2)*|turn|   (used in Theorem 5.1 Step 1(i))
Also records whether 'congruent mod 3' is needed: count of pairs of distinct chords with heights differing by 1 or 2
whose site sets intersect (should be > 0 somewhere, otherwise mod 3 would be overkill; not a claim of the file).
Usage: nice -n 10 python3 check_sec2.py exhaustive|random
"""
import itertools
import random
import sys

LMAX_ENUM = 14


def sites_of(steps, d):
    p = [tuple([0] * d)]
    for u in steps:
        q = list(p[-1])
        q[u] += 1
        p.append(tuple(q))
    return p


def is_directed(seq):
    for a, b in zip(seq, seq[1:]):
        diff = [y - x for x, y in zip(a, b)]
        if sorted(diff) != [0] * (len(diff) - 1) + [1]:
            return False
    return True


def phi(z, A):
    return sum(z[i] if i in A else -z[i] for i in range(len(z)))


def all_chords(g):
    N = len(g) - 1
    out = []
    for s in range(N + 1):
        for t in range(s + 1, N + 1):
            if g[s] != g[t]:
                continue
            inner = g[s + 1:t]
            if not inner:
                continue
            w = g[s]
            if all(v > w for v in inner):
                out.append((s, t, w, "low"))
            elif all(v < w for v in inner):
                out.append((s, t, w, "up"))
    return out


def family(sites, steps, s, t, kind, A, d):
    """Return (sigma, partners dict k -> sigma_k^*) following Definition 2.3."""
    seg = steps[s:t]
    As = [u for u in seg if u in A]
    Bs = [u for u in seg if u not in A]
    L = t - s
    assert len(As) == len(Bs) == L // 2
    first, second = (Bs, As) if kind == "low" else (As, Bs)
    sig = [sites[s]]
    for k in range(1, L + 1):
        u = first[(k + 1) // 2 - 1] if k % 2 == 1 else second[k // 2 - 1]
        q = list(sig[-1])
        q[u] += 1
        sig.append(tuple(q))
    partners = {}
    for k in range(2, L - 1, 2):
        u = first[k // 2]  # beta_{k/2+1} for a lower chord
        q = list(sig[k - 1])
        q[u] += 1
        partners[k] = tuple(q)
        # definition check: sigma_k^* = sigma_{k-1} + sigma_{k+1} - sigma_k
        assert partners[k] == tuple(a + c - b for a, b, c in zip(sig[k - 1], sig[k], sig[k + 1]))
    return sig, partners


def members(sig, partners, rng):
    J = sorted(partners)
    if len(sig) - 1 <= LMAX_ENUM:
        subsets = itertools.product([0, 1], repeat=len(J))
    else:
        subsets = (tuple(rng.randrange(2) for _ in J) for _ in range(64))
    for bits in subsets:
        mem = list(sig)
        for k, b in zip(J, bits):
            if b:
                mem[k] = partners[k]
        yield mem


def turns(steps):
    return sum(1 for k in range(1, len(steps)) if steps[k] != steps[k - 1])


def check_path(steps, d, rng, stats, partitions):
    N = len(steps)
    sites = sites_of(steps, d)
    pis = set(sites)
    nturn = turns(steps)
    for A in partitions:
        g = [0]
        for u in steps:
            g.append(g[-1] + (1 if u in A else -1))
        a = sum(1 for u in steps if u in A)
        b = N - a
        ch = all_chords(g)
        low = [c for c in ch if c[3] == "low"]
        up = [c for c in ch if c[3] == "up"]
        ok = (len(ch) == N - (max(g) - min(g)) and len(ch) >= min(a, b)
              and len(low) == b + min(g) and len(up) == a - max(g) and len({c[1] for c in ch}) == len(ch))
        stats["L21"][0] += 1
        stats["L21"][1] += int(not ok)
        bad22 = False
        badlong = False
        for m in range(2, N + 2):
            nshort = sum(1 for c in ch if c[1] - c[0] < m)
            if nshort > ((m - 1) // 2) * nturn:
                bad22 = True
            if len(ch) - nshort < min(a, b) - ((m - 1) // 2) * nturn:
                badlong = True
        stats["L22"][0] += 1
        stats["L22"][1] += int(bad22)
        stats["LONG"][0] += 1
        stats["LONG"][1] += int(badlong)
        Fs = []
        for (s, t, w, kind) in ch:
            L = t - s
            sig, partners = family(sites, steps, s, t, kind, A, d)
            bad = sig[-1] != sites[t] or not is_directed(sig)
            for mem in members(sig, partners, rng):
                stats["members"] += 1
                spliced = sites[:s] + mem + sites[t + 1:]
                if not (is_directed(mem) and mem[0] == sites[s] and mem[-1] == sites[t] and len(mem) == L + 1
                        and is_directed(spliced) and spliced[0] == sites[0] and spliced[-1] == sites[-1]):
                    bad = True
            F = set(sig[1:L]) | set(partners.values())
            if len(F) != 3 * L // 2 - 2 or (F & pis):
                bad = True
            sg = -1 if kind == "low" else 1
            p0 = phi(sites[0], A)
            lev0 = sum(sites[s])
            for k in range(1, L):
                if sum(sig[k]) != lev0 + k:
                    bad = True
                if phi(sig[k], A) - p0 != (w + sg if k % 2 == 1 else w):
                    bad = True
            for k, z in partners.items():
                if sum(z) != lev0 + k or phi(z, A) - p0 != w + 2 * sg:
                    bad = True
            stats["L24ab"][0] += 1
            stats["L24ab"][1] += int(bad)
            Fs.append((w, F))
        for (w1, F1), (w2, F2) in itertools.combinations(Fs, 2):
            if (w1 - w2) % 3 == 0:
                stats["L24c"][0] += 1
                stats["L24c"][1] += int(bool(F1 & F2))
            elif F1 & F2:
                stats["mod3_needed"] += 1
    # half-chords
    x = sites[-1]
    for i in range(d):
        A = {i}
        g = [0]
        for u in steps:
            g.append(g[-1] + (1 if u in A else -1))
        if g[-1] < 1:
            continue
        for j in range(d):
            if j == i:
                continue
            Hs = []
            svals = []
            bad = False
            for w in range(0, g[-1]):
                s = max(h for h in range(N + 1) if g[h] == w)
                Lw = N - s
                if not all(g[h] > w for h in range(s + 1, N + 1)) or Lw < g[-1] - w:
                    bad = True
                svals.append(s)
                sig = [sites[s]]
                for k in range(1, Lw + 1):
                    q = list(sig[-1])
                    q[j if k % 2 == 1 else i] += 1
                    sig.append(tuple(q))
                partners = {}
                for k in range(2, Lw, 2):
                    q = list(sig[k - 1])
                    q[j] += 1
                    partners[k] = tuple(q)
                for mem in members(sig, partners, rng):
                    stats["members"] += 1
                    spliced = sites[:s] + mem
                    if not (is_directed(mem) and is_directed(spliced) and len(spliced) == N + 1
                            and spliced[0] == sites[0]):
                        bad = True
                H = set(sig[1:]) | set(partners.values())
                if len(H) != Lw + (Lw - 1) // 2 or (H & pis):
                    bad = True
                Hs.append((w, H))
            if len(set(svals)) != len(svals):
                bad = True
            for (w1, H1), (w2, H2) in itertools.combinations(Hs, 2):
                if (w1 - w2) % 3 == 0 and (H1 & H2):
                    bad = True
            stats["L26"][0] += 1
            stats["L26"][1] += int(bad)


def partitions_of(d):
    out = []
    for r in range(1, d):
        for A in itertools.combinations(range(d), r):
            out.append(set(A))
    return out


def new_stats():
    return {"L21": [0, 0], "L22": [0, 0], "LONG": [0, 0], "L24ab": [0, 0], "L24c": [0, 0], "L26": [0, 0],
            "members": 0, "mod3_needed": 0}


def report(tag, st):
    print(tag, " ".join(f"{k}=checked {v[0]}, violations {v[1]};" if isinstance(v, list) else f"{k}={v};"
                        for k, v in st.items()))
    sys.stdout.flush()


def main():
    mode = sys.argv[1]
    rng = random.Random(8125)
    if mode == "exhaustive":
        for d, Nmax in ((2, 12), (3, 7), (4, 5)):
            parts = partitions_of(d)
            for N in range(1, Nmax + 1):
                st = new_stats()
                for steps in itertools.product(range(d), repeat=N):
                    check_path(list(steps), d, rng, st, parts)
                report(f"exhaustive d={d} N={N} paths={d ** N}:", st)
    else:
        for d in (2, 3, 4, 5):
            parts = partitions_of(d)
            for N in (40, 100, 200):
                st = new_stats()
                for _ in range(60):
                    # mixture: long runs (few turns) or i.i.d. steps or biased steps
                    kind = rng.choice(["runs", "iid", "biased"])
                    if kind == "iid":
                        steps = [rng.randrange(d) for _ in range(N)]
                    elif kind == "biased":
                        p0 = rng.uniform(0.5, 0.95)
                        steps = [0 if rng.random() < p0 else rng.randrange(1, d) for _ in range(N)]
                    else:
                        steps = []
                        cur = rng.randrange(d)
                        while len(steps) < N:
                            steps += [cur] * rng.randint(1, max(1, N // rng.choice([2, 4, 8, 16])))
                            cur = rng.choice([v for v in range(d) if v != cur])
                        steps = steps[:N]
                    check_path(steps, d, rng, st, parts if d <= 4 else [set([0]), set([0, 1])])
                report(f"random d={d} N={N} paths=60:", st)


if __name__ == "__main__":
    main()
