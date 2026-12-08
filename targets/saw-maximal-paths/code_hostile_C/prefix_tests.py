"""Hostile audit C. Brute-force tests of Lemma 3.2 (prefix preservation), Proposition 3.5 (log2|S| >= mean Flex),
(1.1) (N_n >= |S|) and Lemma 4.1 (deep part of the prefix) on random small regions with holes.
Region I = a box a x b (Gamma = its outer *-boundary, |Gamma| = 2(a+b)+4), holes = closed sites of I, source random open
site. All open SAWs from the source inside I are enumerated. Tilings T_K anchored at the origin, K = 2, 3, applied to
several translates of the region. Usage: python3 prefix_tests.py trials seed"""
import sys, random, math

def saws(open_sites, src):
    out = []; path = [src]; vis = {src}
    def rec(v):
        out.append(tuple(path))
        x, y = v
        for w in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if w in open_sites and w not in vis:
                vis.add(w); path.append(w); rec(w); path.pop(); vis.discard(w)
    rec(src)
    return out

def E(p, upto=None):
    q = p if upto is None else p[:upto + 1]
    return frozenset(frozenset((q[t], q[t + 1])) for t in range(len(q) - 1))

def EB(edges, B):
    return all(all(v in B for v in e) for e in edges)

def run(trials, seed):
    rng = random.Random(seed); stats = dict(cases=0, moves=0, l32_fail=0, p35_fail=0, n11_fail=0, l41_fail=0, flexpos=0)
    for _ in range(trials):
        a, b = rng.randint(3, 5), rng.randint(3, 4)
        box = [(x, y) for x in range(a) for y in range(b)]
        h = rng.randint(0, 2); holes = set(rng.sample(box, h)); src = rng.choice([v for v in box if v not in holes])
        off = (rng.randint(-3, 3), rng.randint(-3, 3))
        sh = lambda v: (v[0] + off[0], v[1] + off[1])
        open_sites = {sh(v) for v in box if v not in holes}; src = sh(src); I = {sh(v) for v in box}
        allp = saws(open_sites, src); L = max(len(p) - 1 for p in allp)
        if L < 2: continue
        longest = [p for p in allp if len(p) - 1 == L]
        for n in range(max(1, L - 3), L + 1):
            stats["cases"] += 1
            Nn = sum(1 for p in allp if len(p) - 1 == n)
            pref = {}
            for p in longest: pref.setdefault(E(p, n), []).append(p)
            S = list(pref)
            if Nn < len(S): stats["n11_fail"] += 1
            # Lemma 4.1: A = U \ {0} (here the source plays the role of 0); Gamma = outer *-boundary of the box
            for p in longest[:5]:
                U = set(p[:n]); A = U - {src}
                for K0 in (1, 2):
                    D = [v for v in A if all((v[0] + i, v[1] + j) in A for i in range(-K0, K0 + 1) for j in range(-K0, K0 + 1))]
                    bound = n - (2 * K0 + 1) ** 2 * (len(I) - n + 2 * (a + b) + 4 + 1)
                    if len(D) < bound: stats["l41_fail"] += 1
            for K in (2, 3):
                tiles = {}
                for v in I:
                    tiles.setdefault((v[0] // K, v[1] // K), set()).add(v)
                flex = {}
                for x in S:
                    cnt = 0
                    for W in tiles.values():
                        if len(W) < K * K: continue
                        found = False
                        for p in pref[x]:
                            if p[0] in W or p[-1] in W or not W <= set(p): continue
                            if max(t for t, v in enumerate(p) if v in W) >= n: continue
                            Ep = E(p)
                            for q in longest:
                                D = Ep ^ E(q)
                                if D and EB(D, W):
                                    stats["moves"] += 1
                                    sig = min(t for t, v in enumerate(p) if v in W); tau = max(t for t, v in enumerate(p) if v in W)
                                    ok = set(q) == set(p) and q[-1] == p[-1] and all(q[t] == p[t] for t in range(len(p)) if t <= sig or t >= tau)
                                    ok = ok and (E(q, n) ^ E(p, n)) == D
                                    if not ok: stats["l32_fail"] += 1
                                    found = True
                        if found: cnt += 1
                    flex[x] = cnt
                avg = sum(flex.values()) / len(S)
                if avg > 0: stats["flexpos"] += 1
                if math.log2(len(S)) + 1e-12 < avg: stats["p35_fail"] += 1
    return stats

if __name__ == "__main__":
    print(run(int(sys.argv[1]), int(sys.argv[2])))
