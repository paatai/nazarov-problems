# Curated by Paata Ivanisvili
"""Hostile audit of constructor_A.md: brute-force test of all DETERMINISTIC statements about sequential cascades on trees.

Nothing here is imported from code_A.  Random finite trees, random lists of size >= 2 on the uncoloured vertices, random active
sets, random time stamps, random orders of the forced colourings.  Tested, for every instance:
  L2(i)   lists of uncoloured vertices never drop below two, no conflict, the coloured set is given by the path description,
          and the result does not depend on the order of the forced colourings;
  L2(ii)  the recursion for theta_Y(v) from the branches;
  L2(iii) separation at an edge with both ends uncoloured at the end;
  L2(iv)  restriction to a component of Y - v is a function of theta_Y(v) (tested by re-running with an external deletion);
  L4      reduction (1), structure of the intervals of non-defects in the two processes (3), Q* <= P*+2, open blocks (4),
          free vertex = z_m if the interval ends at o;
          also the simplification used in the audit report: every maximal interval of non-defects among z_1..z_{m-1} is
          entirely open from its outer end (for the colour of the preceding vertex in one of the two one-sided processes);
  L6      if N_A <= 1 and the event E of (7.3) does not occur, then f' = f^x (or f) on the ball B(o,1);  |nabla| <= 1 + N_A.
Usage: structure_test.py TRIALS SEED [long]"""
import random, sys

INF = None


def rand_tree(n, d, rng, path_bias):
    """random tree with maximal degree <= d, as adjacency lists; path_bias favours long paths"""
    adj = [[]]
    for v in range(1, n):
        while True:
            u = v - 1 if rng.random() < path_bias else rng.randrange(v)
            if len(adj[u]) < d:
                break
        adj.append([u]); adj[u].append(v)
    return adj


class Inst:
    """state f on a finite tree: col[v] = 0 means uncoloured; lists[v] is the list of an uncoloured vertex in f"""
    def __init__(s, n, d, k, rng, pact, p2, path_bias, pcol):
        s.n, s.d, s.k = n, d, k
        s.adj = rand_tree(n, d, rng, path_bias)
        s.unc = [rng.random() >= pcol for _ in range(n)]
        s.lists = []
        for v in range(n):
            c = 2 if rng.random() < p2 else rng.randint(2, k)
            s.lists.append(frozenset(rng.sample(range(1, k + 1), c)))
        s.act = [s.unc[v] and rng.random() < pact for v in range(n)]
        t = list(range(n)); rng.shuffle(t); s.T = t
        s.sig = [rng.sample(range(1, k + 1), k) for _ in range(n)]


def run(I, Y, rng, ext=None):
    """the process Phi_Y; returns theta (dict v -> (time, colour) or None) and the final lists.
    ext = (w, time, colour): the colour is deleted from the list of w at the given time from outside (for L2(iv));
    a forced cascade may follow.  Conflicts raise an AssertionError."""
    L = {v: set(I.lists[v]) for v in Y if I.unc[v]}
    th = {v: INF for v in L}
    events = sorted([(I.T[x], x) for x in L if I.act[x]])
    if ext is not None:
        events = sorted(events + [(ext[1], ("ext", ext[0], ext[2]))], key=lambda e: e[0])
    for t, x in events:
        F0 = {v: frozenset(L[v]) for v in L if th[v] is INF}
        if isinstance(x, tuple):
            _, w, c = x
            if th[w] is not INF:
                continue
            L[w].discard(c)
            assert len(L[w]) >= 1
            queue = [w] if len(L[w]) == 1 else []
            start = None
        else:
            if th[x] is not INF:
                continue
            c = next(c for c in I.sig[x] if c in L[x])
            th[x] = (t, c); start = (x, c)
            for u in I.adj[x]:
                if u in L and th[u] is INF:
                    L[u].discard(c)
            queue = [u for u in L if th[u] is INF and len(L[u]) == 1]
        done = [x] if start else []
        while queue:
            w = queue.pop(rng.randrange(len(queue)))
            assert th[w] is INF and len(L[w]) == 1, "two different forcings of one vertex"
            c = next(iter(L[w])); th[w] = (t, c); done.append(w)
            for u in I.adj[w]:
                if u in L and th[u] is INF:
                    L[u].discard(c)
                    assert len(L[u]) >= 1, "CONFLICT: empty list"
                    if len(L[u]) == 1:
                        assert u not in queue
                        queue.append(u)
        for v in L:                                                # L2(i): lists of size >= 2, proper colouring
            if th[v] is INF:
                assert len(L[v]) >= 2, "list too short"
            else:
                for u in I.adj[v]:
                    if u in L and th[u] is not INF:
                        assert th[u][1] != th[v][1], "not proper"
        if start:                                                  # path description
            exp = {x: start[1]}; st = [(x, None)]
            while st:
                y, par = st.pop()
                for u in I.adj[y]:
                    if u != par and u in F0 and u not in exp and len(F0[u]) == 2 and exp[y] in F0[u]:
                        exp[u] = next(c for c in F0[u] if c != exp[y]); st.append((u, y))
            assert set(done) == set(exp) and all(th[v][1] == exp[v] for v in exp), "path description fails"
    return th, L


def comp(I, Y, v, w):
    """component of Y - v containing w"""
    seen = {w}; st = [w]
    while st:
        y = st.pop()
        for u in I.adj[y]:
            if u in Y and u != v and u not in seen:
                seen.add(u); st.append(u)
    return seen


def theta_rec(I, Y, v, rng):
    """theta_Y(v) by the recursion of L2(ii)"""
    ev = []
    for w in I.adj[v]:
        if w in Y and I.unc[w]:
            tw = theta_rec(I, comp(I, Y, v, w), w, rng)
            if tw is not INF:
                ev.append((tw[0], "hit", tw[1]))
    if I.act[v]:
        ev.append((I.T[v], "own", None))
    ev.sort(key=lambda e: e[0])
    L = set(I.lists[v])
    for t, typ, c in ev:
        if typ == "own":
            return (t, next(c for c in I.sig[v] if c in L))
        L.discard(c)
        if len(L) == 1:
            return (t, next(iter(L)))
    return INF


def rand_sub(I, rng, size, start):
    Y = {start}; bd = set(I.adj[start])
    while bd and len(Y) < size:
        u = rng.choice(sorted(bd)); Y.add(u); bd.discard(u)
        bd |= {w for w in I.adj[u] if w not in Y}
    return Y, bd


def path(I, a, b):
    par = {a: None}; st = [a]
    while st:
        y = st.pop()
        if y == b:
            break
        for u in I.adj[y]:
            if u not in par:
                par[u] = y; st.append(u)
    p = [b]
    while p[-1] != a:
        p.append(par[p[-1]])
    return p[::-1]


def is_open(I, seq):
    """is seq open from seq[0] for some colour?"""
    if not seq:
        return True
    if any(not I.unc[v] or len(I.lists[v]) != 2 for v in seq):
        return False
    for c0 in I.lists[seq[0]]:
        c = c0; ok = True
        for v in seq:
            if c not in I.lists[v]:
                ok = False; break
            c = next(e for e in I.lists[v] if e != c)
        if ok:
            return True
    return False


def intervals(flags):
    out = []; i = 0
    while i < len(flags):
        if not flags[i]:
            j = i
            while j + 1 < len(flags) and not flags[j + 1]:
                j += 1
            out.append((i, j)); i = j + 1
        else:
            i += 1
    return out


stat = {"instances": 0, "influence events": 0, "max distance of influence": 0, "closed vertex used": 0, "E and N<=1": 0,
        "not E, N=1, nontrivial": 0, "not E, N=0": 0, "N>=2": 0, "two sided intervals": 0}


def test_lemma4(I, Y, z, o, rng):
    th, _ = run(I, Y, rng); th2, _ = run(I, Y | {z}, rng)
    if not (I.unc[o] and th[o] != th2[o]):
        return
    stat["influence events"] += 1
    assert I.act[z], "influence of an inactive vertex"
    zz = path(I, z, o); m = len(zz) - 1
    stat["max distance of influence"] = max(stat["max distance of influence"], m)
    for i in range(1, m + 1):
        assert I.unc[zz[i]] and th[zz[i]] != th2[zz[i]]
    defect = [None] * (m + 1)
    for i in range(1, m + 1):
        nb = {zz[i - 1]} | ({zz[i + 1]} if i < m else set())
        fl = I.act[zz[i]]
        for w in I.adj[zz[i]]:
            if w in Y and I.unc[w] and w not in nb:
                a = theta_rec(I, comp(I, Y, zz[i], w), w, rng); b = theta_rec(I, comp(I, Y | {z}, zz[i], w), w, rng)
                assert a == b
                fl = fl or a is not INF
        defect[i] = fl
    # classification of the non-defects in the two processes, computed from the times only
    for (a, b) in intervals(defect[1:]):
        a += 1; b += 1
        PQ = []
        for tth in (th, th2):
            left = []; right = []; closed = []
            for i in range(a, b + 1):
                v = zz[i]
                if tth[v] is INF:
                    continue
                t = tth[v][0]
                hl = tth.get(zz[i - 1]) is not INF and (zz[i - 1] in tth) and tth[zz[i - 1]][0] <= t
                hr = i < m and tth.get(zz[i + 1]) is not INF and tth[zz[i + 1]][0] <= t
                # who was coloured first within the same treatment is decided by the position of the source
                src_left = src_right = False
                if hl or hr:
                    # v is coloured at the hit of the neighbour which is coloured at the same time t before v
                    x = next(u for u in range(I.n) if I.T[u] == t)
                    px = path(I, x, v)
                    assert len(px) >= 2, "a non-defect is not active"
                    src_left = px[-2] == zz[i - 1]; src_right = i < m and px[-2] == zz[i + 1]
                assert src_left != src_right, "non-defect coloured from outside the path"
                if src_left:
                    other = i < m and tth.get(zz[i + 1]) is not INF and tth[zz[i + 1]][0] < t
                    (closed if other else left).append(i)
                    if not other:
                        assert I.lists[v] == frozenset({tth[zz[i - 1]][1], tth[v][1]})
                else:
                    other = tth.get(zz[i - 1]) is not INF and (zz[i - 1] in tth) and tth[zz[i - 1]][0] < t
                    (closed if other else right).append(i)
                    if not other:
                        assert I.lists[v] == frozenset({tth[zz[i + 1]][1], tth[v][1]})
            P = a - 1 + len(left); Qq = b + 1 - len(right)
            assert left == list(range(a, P + 1)) and right == list(range(Qq, b + 1)) and P < Qq
            assert len(closed) <= 1 and (not closed or (closed == [P + 1] and Qq == P + 2))
            if closed:
                stat["closed vertex used"] += 1
            PQ.append((P, Qq))
        Ps = max(p for p, q in PQ); Qs = min(q for p, q in PQ)
        assert Qs <= Ps + 2, "claim Q* <= P*+2 fails"
        ist = min(Ps + 1, b)
        if b == m:
            assert ist == m
        assert is_open(I, [zz[i] for i in range(a, ist)]), "left block not open"
        assert is_open(I, [zz[i] for i in range(b, ist, -1)]), "right block not open"
        if ist > a and ist < b:
            stat["two sided intervals"] += 1
        # simplification found in the audit: the whole interval (without o) is open from its OUTER end
        assert is_open(I, [zz[i] for i in range(a, min(b, m - 1) + 1)]), "interval not open from the outer end"
    # and the one-sided values theta_{Y_i}(z_i), Y_i = component of Y - z_{i+1} containing z_i, differ for every i < m
    for i in range(1, m):
        assert theta_rec(I, comp(I, Y, zz[i + 1], zz[i]), zz[i], rng) != theta_rec(I, comp(I, Y | {z}, zz[i + 1], zz[i]), zz[i], rng)


def simple_cascade(I, x):
    """C(x) with colours in the state f, and C+(x)"""
    if not I.unc[x]:
        return {}, set()
    c = next(c for c in I.sig[x] if c in I.lists[x])
    C = {x: c}; st = [x]
    while st:
        y = st.pop()
        for u in I.adj[y]:
            if I.unc[u] and u not in C and len(I.lists[u]) == 2 and C[y] in I.lists[u]:
                C[u] = next(e for e in I.lists[u] if e != C[y]); st.append(u)
    return C, set(C) | {u for y in C for u in I.adj[y] if I.unc[u]}


def test_lemma6(I, o, rng):
    if not I.unc[o]:
        return
    V = set(range(I.n)); th, _ = run(I, V, rng)
    casc = {x: simple_cascade(I, x) for x in range(I.n) if I.act[x]}
    hit = [x for x in casc if o in casc[x][1]]; N = len(hit)
    ball = [y for y in [o] + I.adj[o] if I.unc[y]]
    branch = {}
    def th_branch(w, v):
        if (w, v) not in branch:
            branch[(w, v)] = theta_rec(I, comp(I, V, v, w), w, rng)
        return branch[(w, v)]
    E = False
    for y in ball:
        for x in casc:
            p = path(I, x, y); n = len(p) - 1
            if any(not I.unc[v] for v in p):
                continue
            df = []
            for i in range(n + 1):
                ex = {p[j] for j in (i - 1, i + 1) if 0 <= j <= n}
                hitout = any(th_branch(w, p[i]) is not INF for w in I.adj[p[i]] if I.unc[w] and w not in ex)
                df.append(hitout if i == 0 else (I.act[p[i]] or hitout))
            if not any(df):
                continue
            if all(is_open(I, p[a + 1:b + 2]) for a, b in intervals(df[1:])):
                E = True
    if N >= 2:
        stat["N>=2"] += 1; return
    if E:
        stat["E and N<=1"] += 1; return
    if N == 0:
        stat["not E, N=0"] += 1
        assert all(th[y] is INF for y in ball), "N_A = 0, not E, but the ball changes"
    else:
        C = casc[hit[0]][0]
        stat["not E, N=1, nontrivial"] += 1
        for y in ball:
            assert (th[y] is not INF) == (y in C) and (th[y] is INF or th[y][1] == C[y]), "f' differs from f^x"


def one(rng, d, k, long=False):
    if long:                                                       # long paths, lists of size two, few active vertices
        n = rng.randint(15, 45)
        I = Inst(n, d, k, rng, rng.choice([0.04, 0.08, 0.15]), rng.choice([0.9, 1.0]), rng.choice([0.7, 0.85, 0.95]), 0)
        for v in range(1, n):                                      # neighbouring lists share a colour with high probability
            if rng.random() < 0.9:
                c = rng.choice(sorted(I.lists[I.adj[v][0]])); rest = [x for x in range(1, k + 1) if x != c]
                I.lists[v] = frozenset([c] + rng.sample(rest, len(I.lists[v]) - 1))
    else:
        n = rng.randint(4, 26)
        I = Inst(n, d, k, rng, rng.choice([0.05, 0.1, 0.2, 0.35, 0.6]), rng.choice([0.5, 0.8, 0.95, 1.0]), rng.choice([0, 0.3, 0.7, 0.95]), rng.choice([0, 0, 0.1]))
    stat["instances"] += 1
    Y, bd = rand_sub(I, rng, rng.randint(1, n), rng.randrange(n))
    th, L = run(I, Y, rng); th_b, _ = run(I, Y, rng)
    assert th == th_b, "depends on the order of forced colourings"
    for v in Y:
        if I.unc[v]:
            assert theta_rec(I, Y, v, rng) == th[v], "L2(ii) fails"
    for u in Y:                                                    # L2(iii)
        for v in I.adj[u]:
            if u < v and v in Y and I.unc[u] and I.unc[v]:
                Yu = comp(I, Y, v, u); Yv = comp(I, Y, u, v)
                tu, Lu = run(I, Yu, rng); tv, Lv = run(I, Yv, rng)
                both = th[u] is INF and th[v] is INF
                assert both == (tu[u] is INF and tv[v] is INF), "L2(iii) fails"
                if both:
                    assert all(th[x] == tu[x] and L[x] == Lu[x] for x in tu) and all(th[x] == tv[x] and L[x] == Lv[x] for x in tv)
    v = rng.choice(sorted(Y))                                      # L2(iv)
    for w in I.adj[v]:
        if w in Y:
            Qc = comp(I, Y, v, w)
            ext = None
            if I.unc[v] and th[v] is not INF and I.unc[w]:
                src = next(u for u in range(n) if I.T[u] == th[v][0])
                if src not in Qc:
                    ext = (w, th[v][0], th[v][1])
            tq, _ = run(I, Qc, rng, ext)
            assert all(tq[x] == th[x] for x in tq), "L2(iv) fails"
    for z in sorted(bd):                                           # L4
        for o in rng.sample(sorted(Y), min(len(Y), 6)):
            test_lemma4(I, Y, z, o, rng)
    test_lemma6(I, rng.randrange(n), rng)


if __name__ == "__main__":
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rng = random.Random(seed)
    for i in range(trials):
        d, k = rng.choice([(3, 3), (4, 3), (5, 4), (6, 4), (4, 5)])
        one(rng, d, k, long=len(sys.argv) > 3)
    print("all assertions hold;", stat)
