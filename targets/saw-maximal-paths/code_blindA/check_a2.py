"""Evidence for A2: conflict-graph degree <= 2d, |K_z| <= 2d-1, consecutive free turns never jointly switchable,
and greedy B' (|B'| >= |B|/(2d+1)) gives legal simultaneous switches.
Exhaustive over SAW_n for small n (d=2,3), plus random long SAWs."""
import itertools, random, sys

def units(d):
    out = []
    for i in range(d):
        for s in (1, -1):
            v = [0] * d; v[i] = s; out.append(tuple(v))
    return out

def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))

def saws(n, d):
    U = units(d)
    path = [tuple([0] * d)]
    occ = {path[0]}
    def rec():
        if len(path) == n + 1:
            yield list(path); return
        for u in U:
            nx = add(path[-1], u)
            if nx not in occ:
                path.append(nx); occ.add(nx)
                yield from rec()
                occ.discard(nx); path.pop()
    yield from rec()

def free_turns(p):
    s = set(p); n = len(p) - 1; out = {}
    for k in range(1, n):
        if sub(p[k + 1], p[k]) != sub(p[k], p[k - 1]):
            ys = add(sub(p[k - 1], p[k]), p[k + 1])
            if ys not in s:
                out[k] = ys
    return out

def is_saw(q):
    if len(set(q)) != len(q): return False
    return all(sum(abs(x) for x in sub(q[i + 1], q[i])) == 1 for i in range(len(q) - 1))

def switched(p, T, ft):
    q = list(p)
    for k in T: q[k] = ft[k]
    return q

def conflict_graph(ft):
    ks = sorted(ft)
    adj = {k: set() for k in ks}
    for a, b in itertools.combinations(ks, 2):
        if abs(a - b) == 1 or ft[a] == ft[b]:
            adj[a].add(b); adj[b].add(a)
    return adj

def greedy(adj):
    rem = set(adj); out = []
    for k in sorted(adj):
        if k in rem:
            out.append(k); rem -= adj[k] | {k}
    return out

def check_path(p, d, stats, all_subsets_limit=10, rnd=None):
    ft = free_turns(p)
    adj = conflict_graph(ft)
    md = max((len(v) for v in adj.values()), default=0)
    stats['maxdeg'] = max(stats['maxdeg'], md)
    # K_z sizes
    from collections import Counter
    c = Counter(ft.values())
    stats['maxKz'] = max(stats['maxKz'], max(c.values(), default=0))
    # consecutive free turns jointly switchable?
    for k in ft:
        if k + 1 in ft and is_saw(switched(p, [k, k + 1], ft)):
            stats['consec_ok'] += 1
    Bp = greedy(adj)
    if len(Bp) * (2 * d + 1) < len(ft):
        stats['greedy_fail'] += 1
    if len(Bp) <= all_subsets_limit:
        subsets = (T for r in range(len(Bp) + 1) for T in itertools.combinations(Bp, r))
    else:
        subsets = (rnd.sample(Bp, rnd.randint(0, len(Bp))) for _ in range(300))
    for T in subsets:
        if not is_saw(switched(p, T, ft)):
            stats['switch_fail'] += 1
            break

def random_saw(n, d, rnd):
    U = units(d)
    while True:
        p = [tuple([0] * d)]; occ = {p[0]}
        ok = True
        for _ in range(n):
            opts = [add(p[-1], u) for u in U if add(p[-1], u) not in occ]
            if not opts: ok = False; break
            nx = rnd.choice(opts); p.append(nx); occ.add(nx)
        if ok: return p

if __name__ == "__main__":
    rnd = random.Random(1)
    for d, n in [(2, 11), (3, 7)]:
        stats = dict(maxdeg=0, maxKz=0, consec_ok=0, greedy_fail=0, switch_fail=0, count=0)
        for p in saws(n, d):
            stats['count'] += 1
            check_path(p, d, stats, rnd=rnd)
        print(f"exhaustive d={d} n={n}:", stats, " (bounds: maxdeg<=2d=%d, maxKz<=2d-1=%d)" % (2 * d, 2 * d - 1))
    for d, n, N in [(2, 300, 300), (3, 300, 200), (4, 200, 100)]:
        stats = dict(maxdeg=0, maxKz=0, consec_ok=0, greedy_fail=0, switch_fail=0, count=0)
        for _ in range(N):
            p = random_saw(n, d, rnd)
            stats['count'] += 1
            check_path(p, d, stats, rnd=rnd)
        print(f"random d={d} n={n}:", stats)
