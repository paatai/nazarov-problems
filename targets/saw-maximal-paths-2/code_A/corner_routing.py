# Curated by Paata Ivanisvili
"""Exhaustive check of the Corner Lemma (constructor_A.md, Lemma 5.3).

Corner block B = {0,...,5}^2, corner c=(0,0), p=(0,1), a=(0,2), q=(1,0), b=(2,0), d=(1,1).
Boundary order ("ring order"): (0,5),(0,4),...,(0,1),(0,0),(1,0),...,(5,0).
Data of one case:
  * a set P of ports, contained in the ten sites (0,1..5),(1..5,0);
  * a set Ob of forbidden sites, contained in {c,p,a,q,b,d}, disjoint from P, with
        a in Ob => p in Ob,  b in Ob => q in Ob,  d in Ob => p,q in Ob;
  * not all of a,p,q,b are ports;
  * a state in {S0,N0,S1,N1} for every arc between consecutive ports (S: the two ports at the ends of the arc are joined by a
    short link; 1: an outer link passes over the arc).  Allowed changes at a port, in ring order:
        S0->N0, N0->S0, N0->N1, N1->N0, N1->S1, S1->N1.
Task: find pairwise disjoint paths in B minus Ob that realise all links; links that leave the block do so
  at (0,5) (short link) or (1,5) (outer link) on the first side, at (5,0) (short) or (5,1) (outer) on the second side;
  a port site may be used only by its own link, and an exit site only by the link that leaves there.
Every path that is found is verified independently.
"""
import itertools, sys
from collections import Counter

M = 5
RING = [(0, i) for i in range(M, 0, -1)] + [(0, 0)] + [(i, 0) for i in range(1, M + 1)]
POS = {s: k for k, s in enumerate(RING)}
c, p, a, q, b, d = (0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (1, 1)
PORTSITES = [s for s in RING if s != c]
NEXT = {'S0': ['N0'], 'N0': ['S0', 'N1'], 'N1': ['N0', 'S1'], 'S1': ['N1']}
DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]            # counterclockwise order


def inside(s):
    return 0 <= s[0] <= M and 0 <= s[1] <= M


def right_hand_path(s, t, start_dir, free):
    """depth first search that always tries right, straight, left (wall on the right hand); returns a path s..t in free u {s,t}"""
    if s == t:
        return [s]
    seen = {s}
    stack = [(s, start_dir, iter((-1, 0, 1)))]
    path = [s]
    while stack:
        v, dr, it = stack[-1]
        for turn in it:
            nd = (dr + turn) % 4
            w = (v[0] + DIRS[nd][0], v[1] + DIRS[nd][1])
            if w == t:
                return path + [t]
            if w in free and w not in seen:
                seen.add(w)
                stack.append((w, nd, iter((-1, 0, 1))))
                path.append(w)
                break
        else:
            stack.pop()
            path.pop()
    return None


def shorten(path):
    """remove detours: jump to the last later site that is a neighbour (keeps a path with the same ends)"""
    out = [path[0]]
    i = 0
    while i < len(path) - 1:
        j = max(k for k in range(i + 1, len(path)) if abs(path[k][0] - path[i][0]) + abs(path[k][1] - path[i][1]) == 1)
        out.append(path[j])
        i = j
    return out


def links_of(ports, states):
    """list of links (level, s, t, start_dir); states[k] is the state of the arc before ports[k], states[-1] after the last port"""
    short, outer = [], []
    m = len(ports)
    # start directions: a port on the first side is entered from the west (direction east=0), on the second side from the south (north=1);
    # a link that comes from the side zone enters the block going south (3)
    def sd(s):
        return 0 if s[0] == 0 else 1
    for k, st in enumerate(states):
        if st[0] == 'S':
            left = (0, M) if k == 0 else ports[k - 1]
            right = (M, 0) if k == m else ports[k]
            short.append(('S', left, right, 3 if k == 0 else sd(left)))
    k = 0
    while k <= m:
        if states[k][1] == '1':
            j = k
            while j + 1 <= m and states[j + 1][1] == '1':
                j += 1
            left = (1, M) if k == 0 else ports[k - 1]
            right = (M, 1) if j == m else ports[j]
            outer.append(('O', left, right, 3 if k == 0 else sd(left)))
            k = j + 1
        else:
            k += 1
    return short, outer


def solve(P, Ob, states):
    ports = [s for s in RING if s in P]
    short, outer = links_of(ports, states)
    links = short + outer
    terminals = set(P)
    for _, s, t, _ in links:
        terminals |= {s, t}
    used = set()
    allsites = {(i, j) for i in range(M + 1) for j in range(M + 1)}
    result = []
    for _, s, t, sd in links:
        free = allsites - set(Ob) - terminals - used
        path = right_hand_path(s, t, sd, free)
        if path is None:
            return None, links
        path = shorten(path)
        used |= set(path)
        result.append(path)
    return result, links


def verify(P, Ob, links, result):
    seen = Counter()
    ends = set()
    for (kind, s, t, _), path in zip(links, result):
        assert path[0] == s and path[-1] == t
        assert len(set(path)) == len(path)
        for u, v in zip(path, path[1:]):
            assert abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1
        for u in path:
            assert inside(u) and u not in Ob
            seen[u] += 1
            if u in P:
                assert u in (s, t)
        ends |= {s, t}
    assert all(v == 1 for v in seen.values())
    assert set(P) <= ends


def main():
    ob_sets = []
    for uc in (0, 1):
        for f in ((), (p,), (p, a)):
            for g in ((), (q,), (q, b)):
                for ud in ((0, 1) if f and g else (0,)):
                    ob_sets.append(frozenset(((c,) if uc else ()) + f + g + ((d,) if ud else ())))
    total = bad = 0
    badlist = []
    for r in range(len(PORTSITES) + 1):
        for P in itertools.combinations(PORTSITES, r):
            Pset = set(P)
            if {a, p, q, b} <= Pset:
                continue
            seqs = [[s0] for s0 in ('S0', 'N0', 'S1', 'N1')]
            for _ in range(r):
                seqs = [sq + [nx] for sq in seqs for nx in NEXT[sq[-1]]]
            for Ob in ob_sets:
                if Pset & Ob:
                    continue
                for sq in seqs:
                    # an exit site must not be a port that is used by another link
                    total += 1
                    res, links = solve(Pset, Ob, sq)
                    if res is None:
                        bad += 1
                        if len(badlist) < 20:
                            badlist.append((sorted(Pset), sorted(Ob), sq))
                    else:
                        verify(Pset, Ob, links, res)
    print("cases", total, "failures", bad)
    for x in badlist:
        print(x)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
