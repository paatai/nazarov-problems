"""Tests for S1 and S2 (evidence only, not used in the proofs).
S1: staircases by an integral maximal flow in the graph of Section 2.2; all properties in S1 are checked directly.
    Also the largest load of the explicit random walk of Lemma 2.
S2: the algorithm of Section 3 (descents, rounds with a spanning tree, two final paths) for random sets of ports,
    random pairings by outside pieces and random kept sites; the result is checked completely.
Usage: python3 s1s2.py s1 | loads | s2
"""
import sys, itertools, random
from collections import deque
from fractions import Fraction
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow


def sphere(d, m):
    if d == 1:
        return [(m,), (-m,)] if m else [(0,)]
    out = []
    for a in range(-m, m + 1):
        out += [(a,) + r for r in sphere(d - 1, m - abs(a))]
    return out


def norm(x):
    return sum(map(abs, x))


def nbrs(x):
    for j in range(len(x)):
        for s in (1, -1):
            yield x[:j] + (x[j] + s,) + x[j + 1:]


def info(x):
    """index i(x) and (d+1)*gap"""
    d = len(x)
    u = [abs(a) * (d + 1) - (k + 1) for k, a in enumerate(x)]
    i = max(range(d), key=lambda k: u[k])
    return i, u[i] - max(u[k] for k in range(d) if k != i)


def phi(x):
    M = max(map(abs, x))
    i = min(k for k in range(len(x)) if abs(x[k]) == M)
    assert i == info(x)[0]
    return x[:i] + (x[i] - (1 if x[i] > 0 else -1),) + x[i + 1:]


def plus(y):
    i = info(y)[0]
    return y[:i] + (y[i] + (1 if y[i] > 0 else -1),) + y[i + 1:]


_cache = {}


def staircases(d, m):
    if (d, m) in _cache:
        return _cache[d, m]
    L = sphere(d, m)
    g = {x: info(x)[1] for x in L}
    one = d + 1
    E = [x for x in L if g[x] < one]
    R = [x for x in L if g[x] > one]
    num = {x: k for k, x in enumerate(L)}
    n = len(L)
    S, T = 2 * n, 2 * n + 1
    rows, cols = [], []
    for x in L:
        k = num[x]
        if g[x] < one:
            rows.append(S); cols.append(n + k)
        elif g[x] > 3 * one:
            rows.append(k); cols.append(T)
            continue
        else:
            rows.append(k); cols.append(n + k)
        for y in nbrs(x):
            if norm(y) == m - 1:
                w = plus(y)
                if w != x:
                    assert g[w] > one
                    rows.append(n + k); cols.append(num[w])
    A = csr_matrix((np.ones(len(rows), dtype=np.int32), (rows, cols)), shape=(2 * n + 2, 2 * n + 2))
    f = maximum_flow(A, S, T)
    if f.flow_value != len(E):
        _cache[d, m] = None
        return None
    F = f.flow.tocsr()
    nxt = {}
    for x in L:
        k = n + num[x]
        for q in range(F.indptr[k], F.indptr[k + 1]):
            if F.data[q] > 0:
                nxt[x] = L[F.indices[q]]
    res = []
    for x in E:
        st = [x]
        w = x
        while w in nxt:
            w = nxt[w]
            st += [phi(w), w]
        res.append(st)
    _cache[d, m] = res
    return res


def check_s1(d, m):
    st = staircases(d, m)
    if st is None:
        return False
    used = set()
    for p in st:
        assert len(p) >= 5 and len(p) % 2 == 1
        for k, x in enumerate(p):
            assert norm(x) == m - (k % 2)
            assert x not in used
            used.add(x)
        for a, b in zip(p, p[1:]):
            assert sum(abs(s - t) for s, t in zip(a, b)) == 1
    im = set()
    for x in sphere(d, m):
        if x not in used:
            y = phi(x)
            assert y not in used and y not in im
            im.add(y)
    return True


def loads(d, m):
    eps = Fraction(1, 4 * d * d)
    L = sphere(d, m)
    one = d + 1
    g = {x: info(x)[1] for x in L}
    load = {x: 1.0 for x in L if g[x] < one}
    best = 0.0
    todo = sorted([x for x in L if g[x] < 3 * one], key=lambda x: g[x])
    e = float(eps)
    for x in todo:
        lx = load.get(x, 0.0)
        if g[x] > one:
            best = max(best, lx)
        i = info(x)[0]
        den = m - abs(x[i])
        f = 1.0
        if g[x] < one:
            f = 1 - e
            w = plus(phi(x))
            assert w != x and g[w] < 2 * one
            load[w] = load.get(w, 0.0) + lx * e
        for j in range(d):
            if j != i and x[j]:
                y = x[:j] + (x[j] - (1 if x[j] > 0 else -1),) + x[j + 1:]
                w = plus(y)
                assert g[x] + one <= g[w] <= g[x] + 2 * one
                load[w] = load.get(w, 0.0) + lx * f * abs(x[j]) / den
    best = max([best] + [load[x] for x in load if g[x] > 3 * one])
    return best, len([x for x in L if g[x] < one]), len(L)


# ---------------------------------------------------------------- S2
def two_paths(H, src, dst):
    """disjoint paths from src to dst (lists of equal size) in the set H"""
    V = list(H)
    num = {x: k for k, x in enumerate(V)}
    n = len(V)
    S, T = 2 * n, 2 * n + 1
    rows, cols = [], []
    for x in V:
        k = num[x]
        rows.append(k); cols.append(n + k)
        for y in nbrs(x):
            if y in num:
                rows.append(n + k); cols.append(num[y])
    for x in src:
        rows.append(S); cols.append(num[x])
    for x in dst:
        rows.append(n + num[x]); cols.append(T)
    A = csr_matrix((np.ones(len(rows), dtype=np.int32), (rows, cols)), shape=(2 * n + 2, 2 * n + 2))
    f = maximum_flow(A, S, T)
    assert f.flow_value == len(src), "no disjoint final paths"
    F = f.flow.tocsr()
    nxt = {}
    for x in V:
        k = n + num[x]
        for q in range(F.indptr[k], F.indptr[k + 1]):
            if F.data[q] > 0 and F.indices[q] != T:
                nxt[x] = V[F.indices[q]]
    out = []
    for x in src:
        p = [x]
        while p[-1] not in dst:
            p.append(nxt[p[-1]])
        out.append(p)
    return out


def run_s2(d, M, dens, keep, caseb, rng):
    N = M // (8 * d)
    LM = sphere(d, M)
    rng.shuffle(LM)
    K = int(keep * len(LM))
    kept = set(LM[:K])
    np_ = int(dens * (len(LM) - K))
    if (np_ % 2 == 1) != caseb:
        np_ -= 1
    np_ = max(np_, 3 if caseb else 4)
    ports = LM[K:K + np_]
    mode = rng.randrange(3)
    if mode == 0:
        ports.sort()             # neighbours in lexicographic order are paired: many short pieces
    partner = {}
    first = None
    q = list(ports)
    if caseb:
        first = q.pop(rng.randrange(len(q)))
        partner[first] = None
    for a, b in zip(q[::2], q[1::2]):
        partner[a] = b
        partner[b] = a
    outside = dict(partner)
    strands = {p: [p] for p in ports}
    links = []
    linked_sites = set()

    def same(p, r):
        return partner[p] == r

    def join(p, r, mid):
        a, b = partner[p], partner[r]
        assert a != r
        links.append(strands[p] + mid + strands[r][::-1])
        linked_sites.update(links[-1])
        del strands[p], strands[r]
        del partner[p], partner[r]
        if a is not None:
            partner[a] = b
        if b is not None:
            partner[b] = a

    def descent(m):
        st = staircases(d, m)
        assert st is not None, ("S1 fails", d, m)
        end = {s[-1]: p for p, s in strands.items()}
        used = set()
        cnt = 0
        for sc in st:
            xs, ys = sc[0::2], sc[1::2]
            used.update(xs)
            hole = [k for k, x in enumerate(xs) if x not in end]
            if hole:
                j = hole[0]
                for i, x in enumerate(xs):
                    if x in end:
                        strands[end[x]].append(ys[i] if i < j else ys[i - 1])
            else:
                j = 1 if not same(end[xs[0]], end[xs[1]]) else 2
                assert not same(end[xs[j - 1]], end[xs[j]])
                for i, x in enumerate(xs):
                    if i < j - 1:
                        strands[end[x]].append(ys[i])
                    elif i > j:
                        strands[end[x]].append(ys[i - 1])
                join(end[xs[j - 1]], end[xs[j]], [ys[j - 1]])
                cnt += 1
        for x, p in end.items():
            if x not in used:
                strands[p].append(phi(x))
        return cnt

    def treephase(m):
        Y = set(sphere(d, m - 1)) | set(sphere(d, m - 2))
        root = next(iter(sorted(Y)))
        par = {root: None}
        order = [root]
        for x in order:
            nb = [y for y in nbrs(x) if y in Y and y not in par]
            for y in nb:
                par[y] = x
                order.append(y)
        assert len(order) == len(Y)
        mark = {s[M - (m - 1)]: p for p, s in strands.items()}
        # partition of the tree as in Lemma 4: from the leaves upwards
        cnt = {}
        piece = {}
        roots = []
        for x in reversed(order):
            c = cnt.get(x, 0) + (1 if x in mark else 0)
            if c >= 3:
                roots.append(x)
            elif par[x] is not None:
                cnt[par[x]] = cnt.get(par[x], 0) + c
        rs = set(roots)
        for x in order:
            piece[x] = x if x in rs else (piece[par[x]] if par[x] is not None else None)
        members = {}
        for x in order:
            if piece[x] is not None:
                members.setdefault(piece[x], []).append(x)
        made = 0
        for rt in roots:
            mem = members[rt]
            if any(x in linked_sites for x in mem):
                continue
            ms = [x for x in mem if x in mark][:3]
            assert len(ms) == 3 and all(mark[x] in strands for x in ms)
            u, v = (ms[0], ms[1]) if not same(mark[ms[0]], mark[ms[1]]) else (ms[1], ms[2])
            assert not same(mark[u], mark[v])
            # path in the subtree
            mset = set(mem)
            anc = [u]
            while anc[-1] != rt:
                anc.append(par[anc[-1]])
            pos = {x: k for k, x in enumerate(anc)}
            low = [v]
            while low[-1] not in pos:
                low.append(par[low[-1]])
            path = anc[:pos[low[-1]] + 1] + low[:-1][::-1]
            assert all(x in mset for x in path)
            on = {}
            for p, s in strands.items():
                for h in (m - 1, m - 2):
                    on[s[M - h]] = p
            idx = [k for k, x in enumerate(path) if x in on]
            for a, b in zip(idx, idx[1:]):
                p, r = on[path[a]], on[path[b]]
                if p != r and not same(p, r):
                    strands[p] = strands[p][:M - norm(path[a]) + 1]
                    strands[r] = strands[r][:M - norm(path[b]) + 1]
                    join(p, r, path[a + 1:b])
                    made += 1
                    break
            else:
                raise AssertionError
        return made

    m = M
    goal = 1 if caseb else 2
    rounds = 0
    while len(strands) > goal:
        p0 = len(strands)
        lam = descent(m) + descent(m - 1) + descent(m - 2)
        lam2 = treephase(m) if len(strands) >= 3 else 0
        assert lam + lam2 >= 1 and len(strands) == p0 - 2 * (lam + lam2)
        m -= 3
        rounds += 1
    assert m - 5 > d * N and m > 12, "M too small: the levels are used up"
    mm = m - 1
    H = set()
    for h in range(4):
        H |= set(sphere(d, mm - h))
    f = [(N + 1,) + (0,) * (d - 1), (N + 1, 1) + (0,) * (d - 2)]
    for b in (0, 1):
        for a in range(N + 1, mm - 3):
            H.add((a, b) + (0,) * (d - 2))
    ends = [s[-1] for s in strands.values()]
    H |= set(ends)
    fin = two_paths(H, ends, f[:1] if caseb else f)
    # ---------------- complete check
    allsites = {}
    paths = [l for l in links]
    for p, q_ in zip(list(strands), fin):
        paths.append(strands[p] + q_[1:])
    for k, l in enumerate(paths):
        for x in l:
            assert x not in allsites and x not in kept and norm(x) <= M and max(map(abs, x)) > N
            allsites[x] = k
        for a, b in zip(l, l[1:]):
            assert sum(abs(s - t) for s, t in zip(a, b)) == 1
    go = {}
    for l in links:
        go[l[0]] = l[-1]
        go[l[-1]] = l[0]
    term = {p for p in strands}
    assert set(go) | term == set(ports) and not (set(go) & term)
    seen = 0
    if caseb:
        x = first
        seen = 1
        while x in go:
            y = outside[go[x]]
            seen += 2
            x = y
        assert x in term
    else:
        # start at one end of the pair (U_0,U_k): here any pair may play this role
        x = sorted(term)[0]
        seen = 1
        while True:
            y = outside[x]
            seen += 1
            if y in term:
                break
            x = go[y]
            seen += 1
        assert y != sorted(term)[0]
    assert seen == len(ports), (seen, len(ports))
    return len(ports), len(kept), rounds, M - m, len(allsites) + len(kept), 2 * N + 1


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "s1":
        for d, rg in ((2, range(3, 60)), (3, range(3, 41)), (4, range(3, 19)), (5, range(3, 12))):
            bad = [m for m in rg if not check_s1(d, m)]
            print(f"d={d}: S1 checked for m={rg[0]}..{rg[-1]}, flow too small for m in {bad}", flush=True)
            _cache.clear()
    if what == "loads":
        for d, ms in ((2, (10, 50, 200)), (3, (10, 20, 40, 80, 160)), (4, (10, 20, 40)), (5, (10, 20))):
            for m in ms:
                b, e, l = loads(d, m)
                print(f"d={d} m={m}: |E|={e}, |L_m|={l}, largest load outside E = {b:.4f}", flush=True)
    if what == "s2":
        rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
        tot = 0
        for d, M, reps in ((2, 60, 60), (2, 120, 40), (2, 300, 10), (3, 64, 6), (3, 80, 3)):
            mx = [0] * 5
            for t in range(reps):
                dens = rng.choice((1.0, 1.0, 0.9, 0.6, 0.3, 0.05))
                keep = rng.choice((0.0, 0.0, 0.1, 0.4))
                r = run_s2(d, M, dens, keep, rng.random() < 0.4, rng)
                tot += 1
                mx = [max(a, b) for a, b in zip(mx, r[:5])]
            print(f"d={d} M={M}: {reps} runs correct; max ports {mx[0]}, kept {mx[1]}, rounds {mx[2]}, "
                  f"levels used {mx[3]}, |A| {mx[4]}", flush=True)
        print("total", tot)
